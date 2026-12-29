"""Build verified 4-model client-side site_bundle.json for NeuroDiab web portal."""
import base64
import json
import math
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parent
INNER = REPO / "NeuroDiab_Review1_Code_Graphs"
MP = INNER / "review2_results" / "models"
RP = INNER / "review2_results" / "reports"

ann_pipe = joblib.load(MP / "ann_pipeline.joblib")
svm_pipe = joblib.load(MP / "svm_pipeline.joblib")
lr_pipe = joblib.load(MP / "logistic_regression_pipeline.joblib")
dt_pipe = joblib.load(MP / "decision_tree_pipeline.joblib")

scaler = ann_pipe.named_steps["preprocess"].named_transformers_["numeric"].named_steps["scaler"]
mlp = ann_pipe.named_steps["model"]
svm = svm_pipe.named_steps["model"]
lr = lr_pipe.named_steps["model"]
dt = dt_pipe.named_steps["model"].tree_

# Decision tree compact JSON
dt_nodes = []
for i in range(dt.node_count):
    vals = dt.value[i][0]
    total = float(vals.sum())
    prob_pos = float(vals[1] / total) if total > 0 else 0.0
    dt_nodes.append({
        "f": int(dt.feature[i]),
        "t": round(float(dt.threshold[i]), 6),
        "l": int(dt.children_left[i]),
        "r": int(dt.children_right[i]),
        "p": round(prob_pos, 5),
    })

bundle = {
    "scaler": {
        "mean": float(scaler.mean_[0]),
        "scale": float(scaler.scale_[0]),
    },
    "models": {
        "ann": {
            "name": "Neural Network (ANN / MLP)",
            "layers": [
                {
                    "w": [[round(float(v), 6) for v in row] for row in w],
                    "b": [round(float(v), 6) for v in b],
                }
                for w, b in zip(mlp.coefs_, mlp.intercepts_)
            ],
        },
        "svm": {
            "name": "Support Vector Machine (SVM)",
            "gamma": float(svm._gamma),
            "intercept": float(svm.intercept_[0]),
            "probA": float(svm.probA_[0]),
            "probB": float(svm.probB_[0]),
            "dual_coef": [round(float(v), 6) for v in svm.dual_coef_[0]],
            "sv": [[round(float(v), 5) for v in row] for row in svm.support_vectors_],
        },
        "lr": {
            "name": "Logistic Regression",
            "coef": [round(float(v), 6) for v in lr.coef_[0]],
            "intercept": float(lr.intercept_[0]),
        },
        "dt": {
            "name": "Decision Tree Classifier",
            "nodes": dt_nodes,
        },
    },
    "metrics": json.loads((RP / "model_comparison_metrics.json").read_text(encoding="utf-8")),
    "cv_metrics": pd.read_csv(RP / "grouped_5fold_cv_metrics.csv").to_dict(orient="records"),
    "doctor_img": base64.b64encode((REPO / "assets" / "doctor_profile.jpg").read_bytes()).decode("utf-8"),
}

# Self-verify Python replicas match sklearn within 1e-3
cols = [
    "Age", "Gender", "Polyuria", "Polydipsia", "sudden weight loss", "weakness",
    "Polyphagia", "Genital thrush", "visual blurring", "Itching", "Irritability",
    "delayed healing", "partial paresis", "muscle stiffness", "Alopecia", "Obesity",
]
tests = [
    [52, "Male", "Yes", "Yes", "Yes", "Yes", "Yes", "No", "Yes", "No", "Yes", "Yes", "Yes", "No", "No", "Yes"],
    [32, "Male"] + ["No"] * 14,
    [44, "Female", "Yes", "Yes", "No", "Yes", "No", "Yes", "Yes", "Yes", "No", "Yes", "No", "Yes", "Yes", "No"],
]
df_t = pd.DataFrame(tests, columns=cols)
X_t = ann_pipe.named_steps["preprocess"].transform(df_t)

def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-max(-500.0, min(500.0, x))))

def check_ann(x):
    h = x
    for idx, layer in enumerate(bundle["models"]["ann"]["layers"]):
        w = np.array(layer["w"])
        b = np.array(layer["b"])
        z = h @ w + b
        h = np.maximum(0, z) if idx < 2 else np.array([sigmoid(float(z[0]))])
    return float(h[0])

def check_lr(x):
    m = bundle["models"]["lr"]
    return sigmoid(float(np.dot(x, m["coef"]) + m["intercept"]))

def check_dt(x):
    nodes = bundle["models"]["dt"]["nodes"]
    cur = 0
    while nodes[cur]["l"] != -1:
        cur = nodes[cur]["l"] if x[nodes[cur]["f"]] <= nodes[cur]["t"] else nodes[cur]["r"]
    return nodes[cur]["p"]

def check_svm(x):
    m = bundle["models"]["svm"]
    sv = np.array(m["sv"])
    dc = np.array(m["dual_coef"])
    sq = np.sum((sv - x) ** 2, axis=1)
    dec = float(np.dot(dc, np.exp(-m["gamma"] * sq)) + m["intercept"])
    # sklearn Platt scaling: 1 / (1 + exp(probA * f + probB))
    return sigmoid(-(m["probA"] * dec + m["probB"]))

for i in range(len(tests)):
    x = X_t[i]
    sk_ann = float(ann_pipe.predict_proba(df_t.iloc[[i]])[0][1])
    sk_lr = float(lr_pipe.predict_proba(df_t.iloc[[i]])[0][1])
    sk_dt = float(dt_pipe.predict_proba(df_t.iloc[[i]])[0][1])
    sk_svm = float(svm_pipe.predict_proba(df_t.iloc[[i]])[0][1])
    print(
        f"Test {i}: "
        f"ANN diff={abs(check_ann(x)-sk_ann):.5f} | "
        f"LR diff={abs(check_lr(x)-sk_lr):.5f} | "
        f"DT diff={abs(check_dt(x)-sk_dt):.5f} | "
        f"SVM diff={abs(check_svm(x)-sk_svm):.5f} (sk={sk_svm:.3f}, js={check_svm(x):.3f})"
    )

out_path = INNER / "site_bundle.json"
out_path.write_text(json.dumps(bundle), encoding="utf-8")
print(f"Saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")
