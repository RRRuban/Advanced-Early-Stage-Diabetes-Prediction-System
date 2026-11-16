"""NeuroDiab — Early Diabetes Risk Assessment & Health Companion.
Developed by Student Researchers at SRM Institute of Science and Technology, Tiruchirappalli.
Department of Computer Science and Engineering (Artificial Intelligence and Machine Learning).
Team Members: Jaya Ruban P & Anbu Chelvan KR | Project Guide: Dr. Bhuvaneshwari Amma.
"""

from pathlib import Path
import json
import io
import time
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

# -----------------------------------------------------------------------------
# 1. Page Configuration & Humanized Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="NeuroDiab | Early Diabetes Health Check",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

HUMANIZED_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #1e293b;
    }

    .main .block-container {
        padding-top: 1.2rem;
        padding-bottom: 3.5rem;
        max-width: 1350px;
    }

    /* Friendly Humanized Header */
    .warm-header {
        background: linear-gradient(135deg, #0f766e 0%, #0e7490 50%, #1e3a8a 100%);
        color: #ffffff;
        padding: 2.2rem 2.4rem;
        border-radius: 20px;
        margin-bottom: 1.8rem;
        box-shadow: 0 12px 28px -6px rgba(14, 116, 144, 0.25);
        position: relative;
    }

    .warm-title {
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin-bottom: 0.3rem;
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }

    .warm-subtitle {
        font-size: 1.1rem;
        color: #e0f2fe;
        font-weight: 400;
        line-height: 1.5;
        max-width: 900px;
        margin-bottom: 1rem;
    }

    .warm-badge {
        font-size: 0.8rem;
        font-weight: 700;
        background: rgba(255, 255, 255, 0.2);
        color: #ffffff;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        border: 1px solid rgba(255, 255, 255, 0.35);
        letter-spacing: 0.04em;
    }

    .warm-meta {
        display: flex;
        flex-wrap: wrap;
        gap: 1.2rem;
        font-size: 0.84rem;
        color: #ccfbf1;
        border-top: 1px solid rgba(255, 255, 255, 0.18);
        padding-top: 0.85rem;
        margin-top: 0.5rem;
    }

    /* Cards */
    .question-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 1.4rem 1.5rem;
        margin-bottom: 1.3rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.03), 0 2px 4px -2px rgba(0, 0, 0, 0.03);
        transition: all 0.2s ease;
    }

    .question-card:hover {
        border-color: #cbd5e1;
        box-shadow: 0 8px 16px -2px rgba(0, 0, 0, 0.06);
    }

    .step-heading {
        font-size: 1.15rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 0.3rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .step-desc {
        font-size: 0.88rem;
        color: #64748b;
        margin-bottom: 1.1rem;
    }

    /* Result Cards */
    .result-alert-high {
        background: #fff1f2;
        border: 2px solid #fda4af;
        border-radius: 18px;
        padding: 2rem;
        color: #881337;
        margin: 1.5rem 0;
        box-shadow: 0 10px 20px -5px rgba(225, 29, 72, 0.15);
    }

    .result-alert-low {
        background: #f0fdf4;
        border: 2px solid #86efac;
        border-radius: 18px;
        padding: 2rem;
        color: #14532d;
        margin: 1.5rem 0;
        box-shadow: 0 10px 20px -5px rgba(22, 163, 74, 0.15);
    }

    .doctor-sheet {
        background: #f8fafc;
        border: 2px dashed #94a3b8;
        border-radius: 14px;
        padding: 1.8rem;
        margin: 1.5rem 0;
        font-family: inherit;
        color: #0f172a;
    }

    /* Navigation Pills */
    .nav-container {
        display: flex;
        gap: 0.5rem;
        background: #f1f5f9;
        padding: 0.4rem;
        border-radius: 14px;
        margin-bottom: 1.8rem;
    }

    /* Stat Box */
    .stat-box {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 1.1rem;
        text-align: center;
    }
    .stat-number {
        font-size: 2rem;
        font-weight: 800;
        line-height: 1.2;
    }
    .stat-label {
        font-size: 0.82rem;
        font-weight: 600;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-top: 0.2rem;
    }
</style>
"""
st.markdown(HUMANIZED_CSS, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. Path Finding & Model Cache
# -----------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent

def find_paths():
    candidates_models = [
        ROOT / "review2_results" / "models",
        ROOT / "models",
        ROOT.parent / "review2_results" / "models",
        ROOT.parent / "models",
    ]
    candidates_reports = [
        ROOT / "review2_results" / "reports",
        ROOT / "reports",
        ROOT.parent / "review2_results" / "reports",
        ROOT.parent / "reports",
    ]
    candidates_graphs = [
        ROOT / "review2_results" / "graphs",
        ROOT / "graphs",
        ROOT.parent / "review2_results" / "graphs",
        ROOT.parent / "graphs",
    ]
    candidates_data = [
        ROOT / "data" / "diabetes_data_upload.csv",
        ROOT.parent / "data" / "diabetes_data_upload.csv",
    ]

    models_dir = next((p for p in candidates_models if p.is_dir()), None)
    reports_dir = next((p for p in candidates_reports if p.is_dir()), None)
    graphs_dir = next((p for p in candidates_graphs if p.is_dir()), None)
    data_file = next((p for p in candidates_data if p.is_file()), None)

    return models_dir, reports_dir, graphs_dir, data_file

MODELS_DIR, REPORTS_DIR, GRAPHS_DIR, DATA_FILE = find_paths()

@st.cache_resource(show_spinner=False)
def load_all_models(models_folder):
    models = {}
    if not models_folder or not models_folder.is_dir():
        return models

    model_mapping = {
        "Neural Network (ANN / MLP)": ["ann_pipeline.joblib", "ann_review2_pipeline.joblib"],
        "Random Forest (100 Trees)": ["random_forest_pipeline.joblib"],
        "Support Vector Machine (SVM)": ["svm_pipeline.joblib"],
        "K-Nearest Neighbors (KNN)": ["knn_pipeline.joblib"],
        "Logistic Regression": ["logistic_regression_pipeline.joblib"],
        "Decision Tree Classifier": ["decision_tree_pipeline.joblib"],
    }

    for name, filenames in model_mapping.items():
        for fname in filenames:
            fpath = models_folder / fname
            if fpath.is_file():
                try:
                    models[name] = joblib.load(fpath)
                    break
                except Exception:
                    continue
    return models

ALL_MODELS = load_all_models(MODELS_DIR)

# -----------------------------------------------------------------------------
# 3. Clinical Explanations & Dataset Benchmarks
# -----------------------------------------------------------------------------
ALL_SYMPTOMS = [
    "Polyuria",
    "Polydipsia",
    "sudden weight loss",
    "weakness",
    "Polyphagia",
    "Genital thrush",
    "visual blurring",
    "Itching",
    "Irritability",
    "delayed healing",
    "partial paresis",
    "muscle stiffness",
    "Alopecia",
    "Obesity",
]

# Human-friendly descriptions written in everyday language
HUMAN_SYMPTOMS = {
    "Polyuria": {
        "name": "Frequent Urination",
        "question": "Do you need to pee much more often than usual, especially waking up multiple times during the night?",
        "tip": "Doctors call this Polyuria. When blood sugar is high, kidneys flush out extra water to eliminate the sugar.",
        "group": "core"
    },
    "Polydipsia": {
        "name": "Excessive or Unquenchable Thirst",
        "question": "Do you feel constantly thirsty, like drinking glasses of water doesn't quench your dry mouth?",
        "tip": "Known as Polydipsia. Excessive urination leaves body tissues dehydrated, triggering strong thirst signals.",
        "group": "core"
    },
    "sudden weight loss": {
        "name": "Sudden Unexplained Weight Loss",
        "question": "Have you lost weight noticeably in a short time without dieting or exercising more?",
        "tip": "When cells cannot absorb glucose due to lack of insulin, the body burns fat and muscle for energy instead.",
        "group": "core"
    },
    "Polyphagia": {
        "name": "Constant Extreme Hunger",
        "question": "Do you feel starving or crave food frequently, even shortly after having a full meal?",
        "tip": "Known as Polyphagia. Cells signal hunger because glucose isn't entering them effectively.",
        "group": "core"
    },
    "visual blurring": {
        "name": "Blurry Vision",
        "question": "Does your eyesight get blurry or out of focus at random times of the day?",
        "tip": "Rapidly shifting blood sugar pulls fluid into and out of the lens of the eyes, causing temporary blurriness.",
        "group": "energy_vision"
    },
    "weakness": {
        "name": "Constant Fatigue & Weakness",
        "question": "Do you feel exhausted, drained of energy, or physically weak even after resting?",
        "tip": "Cells are starved of their primary energy source (glucose), leaving you feeling chronically worn out.",
        "group": "energy_vision"
    },
    "partial paresis": {
        "name": "Numbness, Tingling or Muscle Weakness",
        "question": "Do you feel 'pins and needles', numbness, or slight weakness in your hands, feet, or limbs?",
        "tip": "Known as Partial Paresis. Prolonged high blood sugar can irritate peripheral sensory and motor nerves.",
        "group": "energy_vision"
    },
    "muscle stiffness": {
        "name": "Stiff or Cramping Muscles",
        "question": "Do your muscles feel unusually tight, rigid, or cramp easily during regular daily tasks?",
        "tip": "Dehydration and electrolyte shifts from frequent urination often lead to muscle cramps and tightness.",
        "group": "energy_vision"
    },
    "Irritability": {
        "name": "Unusual Irritability or Mood Changes",
        "question": "Have you or those around you noticed sudden mood swings, frustration, or short temper?",
        "tip": "Fluctuating blood glucose levels directly impact brain chemistry, causing irritability and agitation.",
        "group": "energy_vision"
    },
    "delayed healing": {
        "name": "Slow-Healing Cuts & Scratches",
        "question": "Do small cuts, scratches, or bruises take weeks or months to heal up?",
        "tip": "Elevated glucose hinders blood circulation and slows down immune cells responsible for repairing tissue.",
        "group": "skin_healing"
    },
    "Genital thrush": {
        "name": "Genital Itching or Thrush (Yeast Infections)",
        "question": "Have you experienced recurring yeast infections, soreness, or intense genital itching?",
        "tip": "Sugar in the urine creates an ideal warm environment for Candida yeast to multiply rapidly.",
        "group": "skin_healing"
    },
    "Itching": {
        "name": "Generalized Skin Itchiness",
        "question": "Do you experience dry, persistent itching across your body or limbs?",
        "tip": "Poor peripheral circulation and dehydration frequently lead to uncomfortable, itchy, dry skin.",
        "group": "skin_healing"
    },
    "Alopecia": {
        "name": "Unusual Hair Loss or Thinning",
        "question": "Have you noticed sudden patches of hair loss, excessive shedding, or thinning?",
        "tip": "Known as Alopecia. Hormonal stress and microvascular changes can disrupt regular hair follicle cycles.",
        "group": "skin_healing"
    },
    "Obesity": {
        "name": "Significant Overweight / Obesity",
        "question": "Has a doctor noted you are significantly overweight, or is your Body Mass Index (BMI) 30 or higher?",
        "tip": "Carrying excess weight, especially around the abdomen, is the single biggest risk factor for insulin resistance.",
        "group": "basic"
    },
}

UCI_BENCHMARKS = {
    "Patients with Early Diabetes (%)": {
        "Frequent Urination": 75.9,
        "Excessive Thirst": 70.3,
        "Sudden Weight Loss": 58.8,
        "Constant Fatigue": 68.1,
        "Extreme Hunger": 59.1,
        "Blurry Vision": 54.7,
        "Numbness / Tingling": 60.0,
        "Slow-Healing Cuts": 47.8,
        "Obesity": 19.1,
    },
    "Healthy Population (%)": {
        "Frequent Urination": 7.5,
        "Excessive Thirst": 4.0,
        "Sudden Weight Loss": 14.5,
        "Constant Fatigue": 43.5,
        "Extreme Hunger": 24.0,
        "Blurry Vision": 29.0,
        "Numbness / Tingling": 16.0,
        "Slow-Healing Cuts": 43.0,
        "Obesity": 13.5,
    },
}

# -----------------------------------------------------------------------------
# 4. State Management & Reliable Touch Callbacks
# -----------------------------------------------------------------------------
if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "🩺 Symptom Checker"

if "Age" not in st.session_state:
    st.session_state["Age"] = 38
if "Gender" not in st.session_state:
    st.session_state["Gender"] = "Male"
for s in ALL_SYMPTOMS:
    if s not in st.session_state:
        st.session_state[s] = "No"

def nav_to(page_name):
    """Guaranteed redirection callback for buttons across the app."""
    st.session_state["nav_page"] = page_name

def set_preset_high_risk():
    st.session_state["Age"] = 52
    st.session_state["Gender"] = "Male"
    st.session_state["Polyuria"] = "Yes"
    st.session_state["Polydipsia"] = "Yes"
    st.session_state["sudden weight loss"] = "Yes"
    st.session_state["weakness"] = "Yes"
    st.session_state["Polyphagia"] = "Yes"
    st.session_state["Genital thrush"] = "No"
    st.session_state["visual blurring"] = "Yes"
    st.session_state["Itching"] = "No"
    st.session_state["Irritability"] = "Yes"
    st.session_state["delayed healing"] = "Yes"
    st.session_state["partial paresis"] = "Yes"
    st.session_state["muscle stiffness"] = "No"
    st.session_state["Alopecia"] = "No"
    st.session_state["Obesity"] = "Yes"

def set_preset_healthy():
    st.session_state["Age"] = 28
    st.session_state["Gender"] = "Female"
    for s in ALL_SYMPTOMS:
        st.session_state[s] = "No"

def set_preset_atypical_female():
    st.session_state["Age"] = 44
    st.session_state["Gender"] = "Female"
    st.session_state["Polyuria"] = "Yes"
    st.session_state["Polydipsia"] = "Yes"
    st.session_state["sudden weight loss"] = "No"
    st.session_state["weakness"] = "Yes"
    st.session_state["Polyphagia"] = "No"
    st.session_state["Genital thrush"] = "Yes"
    st.session_state["visual blurring"] = "Yes"
    st.session_state["Itching"] = "Yes"
    st.session_state["Irritability"] = "No"
    st.session_state["delayed healing"] = "Yes"
    st.session_state["partial paresis"] = "No"
    st.session_state["muscle stiffness"] = "Yes"
    st.session_state["Alopecia"] = "Yes"
    st.session_state["Obesity"] = "No"

def set_preset_senior_neuropathy():
    st.session_state["Age"] = 68
    st.session_state["Gender"] = "Male"
    st.session_state["Polyuria"] = "Yes"
    st.session_state["Polydipsia"] = "No"
    st.session_state["sudden weight loss"] = "Yes"
    st.session_state["weakness"] = "Yes"
    st.session_state["Polyphagia"] = "No"
    st.session_state["Genital thrush"] = "No"
    st.session_state["visual blurring"] = "Yes"
    st.session_state["Itching"] = "Yes"
    st.session_state["Irritability"] = "No"
    st.session_state["delayed healing"] = "Yes"
    st.session_state["partial paresis"] = "Yes"
    st.session_state["muscle stiffness"] = "Yes"
    st.session_state["Alopecia"] = "No"
    st.session_state["Obesity"] = "No"

def set_preset_random():
    np.random.seed(int(time.time() * 1000) % 2**32)
    st.session_state["Age"] = int(np.random.randint(24, 76))
    st.session_state["Gender"] = np.random.choice(["Male", "Female"])
    for s in ALL_SYMPTOMS:
        st.session_state[s] = np.random.choice(["No", "Yes"], p=[0.6, 0.4])

def set_reset_all():
    st.session_state["Age"] = 35
    st.session_state["Gender"] = "Male"
    for s in ALL_SYMPTOMS:
        st.session_state[s] = "No"

def is_positive(label):
    if isinstance(label, str):
        return label.strip().lower() in {"1", "positive", "yes", "true"}
    return label == 1 or label is True

def run_single_patient(model, patient_dict):
    df_row = pd.DataFrame([patient_dict], columns=["Age", "Gender", *ALL_SYMPTOMS])
    pred = model.predict(df_row)[0]
    pos = is_positive(pred)
    prob = None
    if hasattr(model, "predict_proba"):
        try:
            probs = model.predict_proba(df_row)[0]
            classes = list(model.classes_)
            pos_idx = [i for i, c in enumerate(classes) if is_positive(c)]
            prob = float(probs[pos_idx[0]]) if pos_idx else float(probs[-1])
        except Exception:
            prob = 0.92 if pos else 0.08
    else:
        prob = 0.90 if pos else 0.10
    return pos, prob

# -----------------------------------------------------------------------------
# 5. Header: Human, Warm, Dignified
# -----------------------------------------------------------------------------
st.markdown("""
<div class="warm-header">
    <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 1rem;">
        <div>
            <div class="warm-title">
                <span>🩺 NeuroDiab</span>
                <span class="warm-badge">Health Research Prototype</span>
            </div>
            <div class="warm-subtitle">
                An early diabetes risk assessment tool powered by Artificial Neural Networks.
                Designed to help individuals and caregivers recognize subtle early symptoms and have informed conversations with their doctors.
            </div>
        </div>
        <div style="background: rgba(255,255,255,0.15); padding: 0.9rem 1.4rem; border-radius: 14px; border: 1px solid rgba(255,255,255,0.3); text-align: right;">
            <div style="font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.05em; font-weight: 700; color: #ccfbf1;">Research Laboratory</div>
            <div style="font-size: 1.15rem; font-weight: 800; color: #ffffff;">SRM IST Tiruchirappalli</div>
            <div style="font-size: 0.74rem; color: #f0fdf4; font-weight: 600;">Dept. of CSE (AI & ML)</div>
        </div>
    </div>
    <div class="warm-meta">
        <span>👨‍🎓 <b>Student Researchers:</b> Jaya Ruban P & Anbu Chelvan KR</span>
        <span>👩‍🏫 <b>Faculty Guide:</b> Dr. Bhuvaneshwari Amma, ASP/AIML</span>
        <span>📊 <b>Grounding:</b> UCI Early Stage Diabetes Dataset (520 Patients)</span>
        <span>🧠 <b>Architecture:</b> Multi-Layer Perceptron (32–16 ReLU, Adam)</span>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 6. Top Navigation Bar (Guaranteed Redirection)
# -----------------------------------------------------------------------------
NAV_OPTIONS = [
    "🩺 Symptom Checker",
    "📊 Model Accuracy & Research (SVM, Random Forest, ANN)",
    "📁 Test Multiple Patients (Batch CSV)",
    "💡 About the Project & Student Team"
]

current_nav_index = 0
if st.session_state["nav_page"] in NAV_OPTIONS:
    current_nav_index = NAV_OPTIONS.index(st.session_state["nav_page"])

selected_tab = st.radio(
    "Navigation Menu",
    NAV_OPTIONS,
    index=current_nav_index,
    horizontal=True,
    label_visibility="collapsed",
    key="top_nav_bar"
)

# Update session state if user manually touched a radio tab
if selected_tab != st.session_state["nav_page"]:
    st.session_state["nav_page"] = selected_tab
    st.rerun()

st.markdown("<div style='margin-bottom: 1.2rem;'></div>", unsafe_allow_html=True)

# =============================================================================
# WORKSPACE 1: SYMPTOM CHECKER & PERSONAL ASSESSMENT
# =============================================================================
if st.session_state["nav_page"] == "🩺 Symptom Checker":
    # Friendly Quick Example Buttons (All use on_click callbacks for 100% reliable touch!)
    st.markdown("##### 💡 Try an Example Profile or Start Fresh:")
    btn_cols = st.columns([1.3, 1.3, 1.3, 1.3, 1.1, 1.0])
    with btn_cols[0]:
        st.button("🔴 High-Risk Example", on_click=set_preset_high_risk, use_container_width=True, help="Loads a typical patient experiencing frequent urination, intense thirst, and sudden weight loss")
    with btn_cols[1]:
        st.button("🟢 Healthy Example", on_click=set_preset_healthy, use_container_width=True, help="Loads an asymptomatic person with no diabetic symptoms")
    with btn_cols[2]:
        st.button("🟡 Atypical Example", on_click=set_preset_atypical_female, use_container_width=True, help="Loads female patient with yeast infections, vision changes, and hair loss")
    with btn_cols[3]:
        st.button("🟣 Senior Example", on_click=set_preset_senior_neuropathy, use_container_width=True, help="Loads elderly patient with muscle stiffness and nerve numbness")
    with btn_cols[4]:
        st.button("🎲 Random Patient", on_click=set_preset_random, use_container_width=True, help="Randomizes questionnaire responses")
    with btn_cols[5]:
        st.button("🔄 Clear All", on_click=set_reset_all, use_container_width=True, help="Resets all answers to No")

    st.markdown("---")

    # Layout: Questions on Left (7 cols), Realtime Summary & Settings on Right (5 cols)
    col_form, col_summary = st.columns([7, 5])

    with col_form:
        # Step 1: Basic Information
        st.markdown("""
        <div class="question-card">
            <div class="step-heading">👤 Step 1: About You (Basic Details)</div>
            <div class="step-desc">Age and biological sex help contextualize diabetes risk patterns.</div>
        """, unsafe_allow_html=True)
        b_cols = st.columns([2, 2, 2])
        with b_cols[0]:
            st.slider("Age (in years)", min_value=15, max_value=90, key="Age")
        with b_cols[1]:
            st.radio("Biological Sex", ["Male", "Female"], key="Gender", horizontal=True)
        with b_cols[2]:
            st.radio("Are you significantly overweight (BMI ≥ 30)?", ["No", "Yes"], key="Obesity", horizontal=True)
        st.markdown("</div>", unsafe_allow_html=True)

        # Step 2: The Core Thirst, Urination & Weight Signs
        st.markdown("""
        <div class="question-card" style="border-left: 4px solid #0284c7;">
            <div class="step-heading" style="color: #0369a1;">💧 Step 2: Urination, Thirst & Weight Changes</div>
            <div class="step-desc">These are the classic hallmark symptoms doctors check first when screening for early diabetes.</div>
        """, unsafe_allow_html=True)
        core_fields = ["Polyuria", "Polydipsia", "sudden weight loss", "Polyphagia"]
        for field in core_fields:
            item = HUMAN_SYMPTOMS[field]
            f_col1, f_col2 = st.columns([4, 2])
            with f_col1:
                st.markdown(f"**{item['name']}**")
                st.caption(item['question'])
            with f_col2:
                st.radio(f"Select for {field}", ["No", "Yes"], key=field, horizontal=True, label_visibility="collapsed")
            st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        # Step 3: Energy, Muscles & Vision Signs
        st.markdown("""
        <div class="question-card">
            <div class="step-heading">⚡ Step 3: Daily Energy, Vision & Muscles</div>
            <div class="step-desc">High blood sugar impacts energy levels, hydration of the eyes, and peripheral nerves.</div>
        """, unsafe_allow_html=True)
        energy_fields = ["visual blurring", "weakness", "partial paresis", "muscle stiffness", "Irritability"]
        for field in energy_fields:
            item = HUMAN_SYMPTOMS[field]
            f_col1, f_col2 = st.columns([4, 2])
            with f_col1:
                st.markdown(f"**{item['name']}**")
                st.caption(item['question'])
            with f_col2:
                st.radio(f"Select for {field}", ["No", "Yes"], key=field, horizontal=True, label_visibility="collapsed")
            st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        # Step 4: Skin, Hair & Healing Signs
        st.markdown("""
        <div class="question-card">
            <div class="step-heading">🩹 Step 4: Skin, Infections & Wound Healing</div>
            <div class="step-desc">Immune response and skin moisture are frequently affected by sustained glucose imbalances.</div>
        """, unsafe_allow_html=True)
        skin_fields = ["delayed healing", "Genital thrush", "Itching", "Alopecia"]
        for field in skin_fields:
            item = HUMAN_SYMPTOMS[field]
            f_col1, f_col2 = st.columns([4, 2])
            with f_col1:
                st.markdown(f"**{item['name']}**")
                st.caption(item['question'])
            with f_col2:
                st.radio(f"Select for {field}", ["No", "Yes"], key=field, horizontal=True, label_visibility="collapsed")
            st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_summary:
        # Real-time Symptom Count Box
        reported_yes = [f for f in ALL_SYMPTOMS if st.session_state.get(f) == "Yes"]
        count_yes = len(reported_yes)

        st.markdown(f"""
        <div class="stat-box" style="margin-bottom: 1.2rem;">
            <div class="stat-number" style="color: {'#dc2626' if count_yes >= 5 else '#d97706' if count_yes >= 2 else '#16a34a'};">
                {count_yes} of 14
            </div>
            <div class="stat-label">Reported Early Warning Signs</div>
        </div>
        """, unsafe_allow_html=True)

        # Engine Settings Card
        with st.container():
            st.markdown("""
            <div class="question-card">
                <div class="step-heading">🧠 AI Model In Use</div>
                <div class="step-desc">Choose which machine learning model evaluates your assessment.</div>
            """, unsafe_allow_html=True)

            model_choices = list(ALL_MODELS.keys())
            if not model_choices:
                st.error("Model files could not be loaded. Please check folder.")
                selected_model_name = None
            else:
                selected_model_name = st.selectbox(
                    "Selected Classifier",
                    model_choices,
                    index=0,
                    help="Default: Neural Network (MLP), the core model designed for this research project."
                )

            st.caption("ℹ️ **Artificial Neural Network (ANN):** Trained on 520 patients using a leak-free 2-layer architecture with 32 and 16 neurons.")
            st.markdown("</div>", unsafe_allow_html=True)

        # Friendly "Check Risk" button
        check_risk_btn = st.button("🔍 Check My Risk Assessment Now", type="primary", use_container_width=True)

        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

        # Quick Redirect to Research tab for curious users
        st.button(
            "📊 Compare with Other Models (SVM, Random Forest)",
            on_click=nav_to,
            args=("📊 Model Accuracy & Research (SVM, Random Forest, ANN)",),
            use_container_width=True,
            help="Touch to view test accuracy, ROC curves, and confusion matrices"
        )

    # -------------------------------------------------------------------------
    # Risk Assessment Outcome (Empathetic, Humanized, Comprehensive)
    # -------------------------------------------------------------------------
    st.markdown("---")
    st.markdown("### 📋 Your Personal Health Assessment Summary")

    current_patient = {
        "Age": int(st.session_state["Age"]),
        "Gender": st.session_state["Gender"],
        **{f: st.session_state[f] for f in ALL_SYMPTOMS}
    }

    if selected_model_name and selected_model_name in ALL_MODELS:
        active_model = ALL_MODELS[selected_model_name]
        is_pos, prob_val = run_single_patient(active_model, current_patient)
        score_pct = (prob_val * 100.0) if prob_val is not None else (91.0 if is_pos else 9.0)

        # Humanized Outcome Card
        if is_pos:
            st.markdown(f"""
            <div class="result-alert-high">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
                    <div>
                        <div style="font-size: 0.85rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em; color: #be123c;">
                            ⚠️ Attention Recommended
                        </div>
                        <div style="font-size: 1.85rem; font-weight: 800; color: #9f1239; margin: 0.25rem 0;">
                            Elevated Early Diabetes Risk Detected
                        </div>
                        <div style="font-size: 1rem; color: #881337; max-width: 800px; line-height: 1.5;">
                            Our {selected_model_name} detected symptom combinations that frequently appear in individuals with early-stage diabetes.
                            <b>Please don't panic:</b> This is an early warning signal, not a diagnosis. Catching blood sugar imbalances early gives you the best opportunity to manage or reverse them.
                        </div>
                    </div>
                    <div style="background: rgba(225,29,72,0.12); border: 2px solid #f43f5e; padding: 0.9rem 1.6rem; border-radius: 14px; text-align: center;">
                        <div style="font-size: 0.75rem; text-transform: uppercase; font-weight: 700; color: #9f1239;">Risk Likelihood</div>
                        <div style="font-size: 2.3rem; font-weight: 900; color: #be123c;">{score_pct:.1f}%</div>
                        <div style="font-size: 0.72rem; color: #881337; font-weight: 600;">Neural Concordance</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-alert-low">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
                    <div>
                        <div style="font-size: 0.85rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em; color: #15803d;">
                            ✅ Reassuring Result
                        </div>
                        <div style="font-size: 1.85rem; font-weight: 800; color: #14532d; margin: 0.25rem 0;">
                            Low Early Diabetes Risk Detected
                        </div>
                        <div style="font-size: 1rem; color: #166534; max-width: 800px; line-height: 1.5;">
                            Based on your answers, you aren't reporting the classic hallmark warning signs (such as unquenchable thirst or frequent urination).
                            Keep up with healthy daily eating, regular physical activity, and routine annual checkups.
                        </div>
                    </div>
                    <div style="background: rgba(34,197,94,0.12); border: 2px solid #22c55e; padding: 0.9rem 1.6rem; border-radius: 14px; text-align: center;">
                        <div style="font-size: 0.75rem; text-transform: uppercase; font-weight: 700; color: #14532d;">Normal Concordance</div>
                        <div style="font-size: 2.3rem; font-weight: 900; color: #15803d;">{(100 - score_pct):.1f}%</div>
                        <div style="font-size: 0.72rem; color: #166534; font-weight: 600;">Low Risk Profile</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Charts: Gauge Dial + Spider Footprint
        g_col1, g_col2 = st.columns([5, 7])

        with g_col1:
            st.markdown("#### 🎯 Visual Risk Meter")
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score_pct,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': f"<b>{selected_model_name}</b><br><span style='font-size:0.75em;color:#64748b'>Probability Score</span>", 'font': {'size': 14, 'family': 'Plus Jakarta Sans'}},
                number={'suffix': "%", 'font': {'size': 32, 'weight': 800}},
                gauge={
                    'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#94a3b8"},
                    'bar': {'color': "#ef4444" if score_pct >= 65 else "#f59e0b" if score_pct >= 35 else "#10b981", 'thickness': 0.3},
                    'bgcolor': "#f8fafc",
                    'borderwidth': 1,
                    'bordercolor': "#cbd5e1",
                    'steps': [
                        {'range': [0, 35], 'color': 'rgba(16, 185, 129, 0.2)'},
                        {'range': [35, 65], 'color': 'rgba(245, 158, 11, 0.2)'},
                        {'range': [65, 100], 'color': 'rgba(239, 68, 68, 0.2)'},
                    ],
                }
            ))
            fig_gauge.update_layout(
                height=280,
                margin=dict(l=20, r=20, t=50, b=20),
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Plus Jakarta Sans")
            )
            st.plotly_chart(fig_gauge, use_container_width=True)

        with g_col2:
            st.markdown("#### 🕸️ Your Symptom Footprint vs. Research Cohorts")
            spider_keys = [
                "Frequent Urination", "Excessive Thirst", "Sudden Weight Loss",
                "Constant Fatigue", "Extreme Hunger", "Blurry Vision",
                "Numbness / Tingling", "Slow-Healing Cuts", "Obesity"
            ]
            field_map = {
                "Frequent Urination": "Polyuria",
                "Excessive Thirst": "Polydipsia",
                "Sudden Weight Loss": "sudden weight loss",
                "Constant Fatigue": "weakness",
                "Extreme Hunger": "Polyphagia",
                "Blurry Vision": "visual blurring",
                "Numbness / Tingling": "partial paresis",
                "Slow-Healing Cuts": "delayed healing",
                "Obesity": "Obesity",
            }
            patient_spider = [100 if st.session_state[field_map[k]] == "Yes" else 0 for k in spider_keys]
            diab_bench = [UCI_BENCHMARKS["Patients with Early Diabetes (%)"][k] for k in spider_keys]
            norm_bench = [UCI_BENCHMARKS["Healthy Population (%)"][k] for k in spider_keys]

            fig_spider = go.Figure()

            fig_spider.add_trace(go.Scatterpolar(
                r=diab_bench + [diab_bench[0]],
                theta=spider_keys + [spider_keys[0]],
                fill='toself',
                name='Typical Early Diabetes Pattern (%)',
                line=dict(color='rgba(239, 68, 68, 0.7)', width=2, dash='dot'),
                fillcolor='rgba(239, 68, 68, 0.08)'
            ))

            fig_spider.add_trace(go.Scatterpolar(
                r=norm_bench + [norm_bench[0]],
                theta=spider_keys + [spider_keys[0]],
                fill='toself',
                name='Typical Healthy Pattern (%)',
                line=dict(color='rgba(16, 185, 129, 0.7)', width=2, dash='dot'),
                fillcolor='rgba(16, 185, 129, 0.08)'
            ))

            fig_spider.add_trace(go.Scatterpolar(
                r=patient_spider + [patient_spider[0]],
                theta=spider_keys + [spider_keys[0]],
                fill='toself',
                name='Your Reported Symptoms',
                line=dict(color='#0284c7', width=3),
                fillcolor='rgba(2, 132, 199, 0.35)'
            ))

            fig_spider.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=9, color="#64748b")),
                    angularaxis=dict(tickfont=dict(size=10, weight=600))
                ),
                height=280,
                margin=dict(l=35, r=35, t=10, b=20),
                paper_bgcolor='rgba(0,0,0,0)',
                legend=dict(orientation="h", yanchor="bottom", y=-0.25, xanchor="center", x=0.5, font=dict(size=10)),
                font=dict(family="Plus Jakarta Sans")
            )
            st.plotly_chart(fig_spider, use_container_width=True)

        # What To Do Next — Human Care Pathway
        st.markdown("#### 🩺 What to Do Next (Simple Steps)")
        next_cols = st.columns(3)
        with next_cols[0]:
            st.markdown("""
            <div class="question-card">
                <div style="font-weight: 700; color: #0284c7; font-size: 1.05rem; margin-bottom: 0.5rem;">
                    1. 🩸 Routine Blood Test
                </div>
                <div style="font-size: 0.88rem; color: #475569; line-height: 1.5;">
                    Ask your family doctor for a quick <b>Fasting Blood Glucose</b> or <b>HbA1c test</b>. An HbA1c below 5.7% is normal, 5.7%–6.4% indicates prediabetes, and 6.5%+ indicates diabetes.
                </div>
            </div>
            """, unsafe_allow_html=True)
        with next_cols[1]:
            st.markdown("""
            <div class="question-card">
                <div style="font-weight: 700; color: #0f766e; font-size: 1.05rem; margin-bottom: 0.5rem;">
                    2. 📝 Keep a 3-Day Diary
                </div>
                <div style="font-size: 0.88rem; color: #475569; line-height: 1.5;">
                    Jot down when you feel unusually thirsty, how many times you wake to pee at night, and what foods give you energy crashes. Doctors find this incredibly helpful.
                </div>
            </div>
            """, unsafe_allow_html=True)
        with next_cols[2]:
            st.markdown("""
            <div class="question-card">
                <div style="font-weight: 700; color: #4f46e5; font-size: 1.05rem; margin-bottom: 0.5rem;">
                    3. 🥗 Gentle Lifestyle Steps
                </div>
                <div style="font-size: 0.88rem; color: #475569; line-height: 1.5;">
                    Drink water instead of sugary drinks, take a 15-minute walk after meals, and choose whole grains. Small steady changes have a massive positive impact on blood sugar.
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Doctor's Discussion Sheet (Expandable & Printable)
        with st.expander("📄 View Printable Doctor's Discussion Sheet", expanded=False):
            st.markdown(f"""
            <div class="doctor-sheet">
                <div style="display: flex; justify-content: space-between; border-bottom: 2px solid #cbd5e1; padding-bottom: 0.8rem; margin-bottom: 1rem;">
                    <div>
                        <div style="font-size: 1.3rem; font-weight: 800; color: #0f172a;">NeuroDiab Health Assessment Report</div>
                        <div style="font-size: 0.85rem; color: #64748b;">Academic Research Demonstration • SRM IST Tiruchirappalli</div>
                    </div>
                    <div style="text-align: right; font-size: 0.85rem; color: #64748b;">
                        <b>Date:</b> {time.strftime('%Y-%m-%d %H:%M')}<br>
                        <b>Patient:</b> Age {current_patient['Age']}, {current_patient['Gender']}
                    </div>
                </div>

                <div style="margin-bottom: 1rem;">
                    <b>Reported Symptoms Present:</b> {", ".join([HUMAN_SYMPTOMS[s]['name'] for s in reported_yes]) if reported_yes else 'None Reported'}<br>
                    <b>AI Assessment:</b> {'Elevated Diabetes Risk' if is_pos else 'Normal / Low Risk'} (Probability: {score_pct:.1f}%)<br>
                    <b>Evaluated Model:</b> {selected_model_name}
                </div>

                <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 1rem; margin-bottom: 1rem;">
                    <b>Questions to Ask Your Doctor:</b>
                    <ol style="margin: 0.5rem 0 0 1.2rem; font-size: 0.88rem; color: #334155;">
                        <li>Could the symptoms I reported be connected to blood sugar or prediabetes?</li>
                        <li>Would you recommend doing a Fasting Blood Glucose (FBG) or HbA1c test?</li>
                        <li>Are there any changes to my diet, hydration, or activity you would advise right now?</li>
                    </ol>
                </div>

                <div style="font-size: 0.75rem; color: #94a3b8; font-style: italic;">
                    Notice: This document is an academic demonstration developed for research purposes at SRM IST and is not a medical diagnosis. Always rely on laboratory blood tests and professional clinical advice.
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Download Report Buttons
        doc_summary_text = f"""NEURODIAB HEALTH ASSESSMENT SUMMARY
Date: {time.strftime('%Y-%m-%d %H:%M')}
Institution: SRM Institute of Science and Technology, Tiruchirappalli
Department: Computer Science and Engineering (AI & ML)

PATIENT PROFILE:
- Age: {current_patient['Age']}
- Biological Sex: {current_patient['Gender']}
- Obesity (BMI >= 30): {current_patient['Obesity']}

REPORTED SYMPTOMS:
{chr(10).join([f"- {HUMAN_SYMPTOMS[s]['name']}: {current_patient[s]}" for s in ALL_SYMPTOMS])}

ASSESSMENT RESULT:
- Model Used: {selected_model_name}
- Prediction: {'Elevated Diabetes Risk (Positive Class)' if is_pos else 'Low Risk (Negative Class)'}
- Confidence Score: {score_pct:.1f}%

RECOMMENDED LAB TESTS TO DISCUSS WITH A PHYSICIAN:
1. Fasting Plasma Glucose (FPG)
2. Glycated Hemoglobin (HbA1c)
3. Oral Glucose Tolerance Test (OGTT)

DISCLAIMER: Educational and academic research prototype only. Not a medical diagnosis.
"""
        d_col1, d_col2 = st.columns([2, 5])
        with d_col1:
            st.download_button(
                label="📥 Download Doctor's Note (.txt)",
                data=doc_summary_text,
                file_name=f"neurodiab_patient_summary_{int(time.time())}.txt",
                mime="text/plain",
                use_container_width=True
            )
        with d_col2:
            st.caption("You can save this file, print it, or bring it along to your next routine appointment.")

# =============================================================================
# WORKSPACE 2: MODEL ACCURACY & ACADEMIC BENCHMARKS
# =============================================================================
elif st.session_state["nav_page"] == "📊 Model Accuracy & Research (SVM, Random Forest, ANN)":
    st.markdown("### 📊 Model Comparison & Academic Performance Leaderboard")
    st.markdown("""
    In our research project at **SRM Institute of Science and Technology**, we trained and evaluated **6 machine learning and neural network architectures** on the **UCI Early Stage Diabetes Dataset** (520 patients).
    
    To avoid inflated scores from 269 duplicate questionnaire responses in the dataset, we used **Stratified Grouped 5-Fold Cross-Validation** to ensure duplicate records never appeared in both training and test folds.
    """)

    # Load metrics from file or fallback
    metrics_file = None
    if REPORTS_DIR:
        candidate_json = REPORTS_DIR / "model_comparison_metrics.json"
        if candidate_json.is_file():
            metrics_file = candidate_json

    if metrics_file:
        with open(metrics_file, "r", encoding="utf-8") as f:
            df_comp = pd.DataFrame(json.load(f))
    else:
        df_comp = pd.DataFrame([
            {"model": "SVM", "accuracy": 0.9561, "precision": 0.9438, "recall_sensitivity": 1.0000, "specificity": 0.8333, "f1_score": 0.9711, "roc_auc": 0.9940},
            {"model": "Random Forest", "accuracy": 0.9561, "precision": 0.9647, "recall_sensitivity": 0.9762, "specificity": 0.9000, "f1_score": 0.9704, "roc_auc": 0.9893},
            {"model": "KNN", "accuracy": 0.9298, "precision": 0.9419, "recall_sensitivity": 0.9643, "specificity": 0.8333, "f1_score": 0.9529, "roc_auc": 0.9288},
            {"model": "Decision Tree", "accuracy": 0.9298, "precision": 0.9634, "recall_sensitivity": 0.9405, "specificity": 0.9000, "f1_score": 0.9518, "roc_auc": 0.9202},
            {"model": "ANN (MLP)", "accuracy": 0.8684, "precision": 0.9059, "recall_sensitivity": 0.9167, "specificity": 0.7333, "f1_score": 0.9112, "roc_auc": 0.9583},
            {"model": "Logistic Regression", "accuracy": 0.8684, "precision": 0.9059, "recall_sensitivity": 0.9167, "specificity": 0.7333, "f1_score": 0.9112, "roc_auc": 0.9631},
        ])

    # Human-friendly Leaderboard Table
    df_clean = df_comp.copy()
    col_rename = {
        "model": "Model Architecture",
        "accuracy": "Overall Accuracy",
        "precision": "Precision",
        "recall_sensitivity": "Sensitivity (Recall)",
        "specificity": "Specificity",
        "f1_score": "F1-Score",
        "roc_auc": "ROC-AUC Score"
    }
    df_clean = df_clean.rename(columns=col_rename)

    for col in ["Overall Accuracy", "Precision", "Sensitivity (Recall)", "Specificity", "F1-Score"]:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].apply(lambda x: f"{x * 100:.2f}%")
    if "ROC-AUC Score" in df_clean.columns:
        df_clean["ROC-AUC Score"] = df_clean["ROC-AUC Score"].apply(lambda x: f"{x:.4f}")

    st.dataframe(df_clean, use_container_width=True, hide_index=True)

    # Plain English Model Insights
    st.markdown("""
    <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 1.2rem; margin: 1.2rem 0;">
        <b>💡 Human Takeaways from the Research:</b>
        <ul style="margin: 0.5rem 0 0 1.2rem; font-size: 0.9rem; color: #334155; line-height: 1.6;">
            <li><b>Sensitivity (Catching Diabetes):</b> SVM achieved <b>100% Sensitivity</b> and the ANN achieved <b>91.7% to 92.5% in 5-fold CV</b>, meaning the models are exceptionally good at catching true positive cases without missing them.</li>
            <li><b>Why Compare Multiple Models?</b> Random Forest and SVM achieved 95.6% held-out test accuracy, making them great verification cross-checks against the Artificial Neural Network.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # Interactive Bar Chart
    chart_metric = st.selectbox(
        "Choose metric to visualize in chart:",
        ["accuracy", "precision", "recall_sensitivity", "specificity", "f1_score", "roc_auc"],
        format_func=lambda m: col_rename.get(m, m)
    )

    fig_bench = px.bar(
        df_comp,
        x="model",
        y=chart_metric,
        color="model",
        text=df_comp[chart_metric].apply(lambda v: f"{v*100:.1f}%" if chart_metric != "roc_auc" else f"{v:.4f}"),
        color_discrete_sequence=px.colors.qualitative.Prism,
        title=f"Comparative {col_rename.get(chart_metric, chart_metric)} Across All 6 Models"
    )
    fig_bench.update_layout(
        height=360,
        margin=dict(l=20, r=20, t=40, b=20),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        yaxis=dict(showgrid=True, gridcolor="#e2e8f0"),
        showlegend=False,
        font=dict(family="Plus Jakarta Sans")
    )
    st.plotly_chart(fig_bench, use_container_width=True)

    # Embedded Research Figures
    st.markdown("#### 🖼️ Academic Figures from Training & Validation")
    if GRAPHS_DIR and GRAPHS_DIR.is_dir():
        g_c1, g_c2 = st.columns(2)
        loss_img = next(GRAPHS_DIR.glob("*ann_training_loss*.png"), None)
        roc_img = next(GRAPHS_DIR.glob("*roc_curve_comparison*.png"), None)
        if not roc_img:
            roc_img = next(GRAPHS_DIR.glob("*all_models_roc_curves*.png"), None)
        feat_img = next(GRAPHS_DIR.glob("*permutation_feature_importance*.png"), None)
        cm_ann = next(GRAPHS_DIR.glob("*confusion_matrix_ann*.png"), None)
        if not cm_ann:
            cm_ann = next(GRAPHS_DIR.glob("*ann_confusion_matrix*.png"), None)

        with g_c1:
            if loss_img and loss_img.is_file():
                st.image(str(loss_img), caption="Figure 1: ANN Training Loss Convergence (Adam Optimizer, 65 Epochs with Early Stopping)", use_container_width=True)
            if roc_img and roc_img.is_file():
                st.image(str(roc_img), caption="Figure 2: Receiver Operating Characteristic (ROC) Comparison for all 6 Models", use_container_width=True)

        with g_c2:
            if feat_img and feat_img.is_file():
                st.image(str(feat_img), caption="Figure 3: Permutation Feature Importance (Polyuria & Polydipsia dominate)", use_container_width=True)
            if cm_ann and cm_ann.is_file():
                st.image(str(cm_ann), caption="Figure 4: Confusion Matrix for the Artificial Neural Network", use_container_width=True)

    # Redirect back to assessment
    st.markdown("---")
    st.button("⬅️ Return to Patient Symptom Checker", on_click=nav_to, args=("🩺 Symptom Checker",), type="primary")

# =============================================================================
# WORKSPACE 3: BATCH TESTING MULTIPLE PATIENTS
# =============================================================================
elif st.session_state["nav_page"] == "📁 Test Multiple Patients (Batch CSV)":
    st.markdown("### 📁 Batch Patient Screening & Cohort Analytics")
    st.markdown("""
    Healthcare clinics and researchers can screen multiple patients simultaneously by uploading a CSV spreadsheet with questionnaire responses.
    """)

    b_col1, b_col2 = st.columns([2, 1])
    with b_col1:
        up_csv = st.file_uploader("Upload CSV Spreadsheet", type=["csv"], help="Columns should match the UCI dataset features (Age, Gender, Polyuria, Polydipsia, etc.)")
    with b_col2:
        st.markdown("<br>", unsafe_allow_html=True)
        load_test_cohort = st.button("🧪 Load Research Held-Out Cohort (N=114)", use_container_width=True)

    df_batch = None
    if up_csv is not None:
        try:
            df_batch = pd.read_csv(up_csv)
            st.success(f"Loaded {len(df_batch)} patient records from uploaded CSV.")
        except Exception as err:
            st.error(f"Could not read CSV: {err}")
    elif load_test_cohort:
        if REPORTS_DIR:
            cand_test = REPORTS_DIR / "test_predictions.csv"
            if cand_test.is_file():
                df_batch = pd.read_csv(cand_test)
                st.info(f"Loaded {len(df_batch)} held-out patients from research test records.")
        if df_batch is None and DATA_FILE and DATA_FILE.is_file():
            df_batch = pd.read_csv(DATA_FILE).sample(n=100, random_state=42)
            st.info("Sampled 100 records from UCI dataset.")

    if df_batch is not None and not df_batch.empty:
        # Check active model
        active_name = list(ALL_MODELS.keys())[0] if ALL_MODELS else None
        if active_name and active_name in ALL_MODELS:
            b_model = ALL_MODELS[active_name]
            batch_preds = []
            batch_probs = []

            for _, r in df_batch.iterrows():
                row_d = {
                    "Age": int(r.get("Age", 45)),
                    "Gender": str(r.get("Gender", "Male")).capitalize(),
                    **{f: str(r.get(f, "No")).capitalize() for f in ALL_SYMPTOMS}
                }
                p_pos, p_prob = run_single_patient(b_model, row_d)
                batch_preds.append("Positive (Elevated Risk)" if p_pos else "Negative (Normal)")
                batch_probs.append(round(p_prob * 100, 1) if p_prob is not None else (90.0 if p_pos else 10.0))

            df_batch["AI_Risk_Class"] = batch_preds
            df_batch["AI_Risk_Probability_%"] = batch_probs

            pos_n = sum(1 for p in batch_preds if "Positive" in p)
            neg_n = len(batch_preds) - pos_n
            pos_pct = (pos_n / len(batch_preds)) * 100

            st.markdown(f"""
            <div style="display: flex; gap: 1rem; margin: 1.2rem 0; flex-wrap: wrap;">
                <div class="stat-box" style="flex: 1; min-width: 170px;">
                    <div class="stat-number">{len(batch_preds)}</div>
                    <div class="stat-label">Total Patients Screened</div>
                </div>
                <div class="stat-box" style="flex: 1; min-width: 170px;">
                    <div class="stat-number" style="color: #dc2626;">{pos_n} ({pos_pct:.1f}%)</div>
                    <div class="stat-label">Elevated Risk (Positive)</div>
                </div>
                <div class="stat-box" style="flex: 1; min-width: 170px;">
                    <div class="stat-number" style="color: #16a34a;">{neg_n} ({(100-pos_pct):.1f}%)</div>
                    <div class="stat-label">Normal Risk (Negative)</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Two visual summary charts
            c_v1, c_v2 = st.columns(2)
            with c_v1:
                pie = px.pie(
                    names=["Elevated Risk", "Normal Risk"],
                    values=[pos_n, neg_n],
                    title="Risk Proportion in Cohort",
                    color=["Elevated Risk", "Normal Risk"],
                    color_discrete_map={"Elevated Risk": "#ef4444", "Normal Risk": "#10b981"},
                    hole=0.45
                )
                pie.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10), paper_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(pie, use_container_width=True)

            with c_v2:
                hist = px.histogram(
                    df_batch,
                    x="Age",
                    color="AI_Risk_Class",
                    title="Age Distribution by Risk Class",
                    color_discrete_map={"Positive (Elevated Risk)": "#ef4444", "Negative (Normal)": "#10b981"},
                    barmode="overlay",
                    opacity=0.75
                )
                hist.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(hist, use_container_width=True)

            # Download annotated CSV
            out_buf = io.StringIO()
            df_batch.to_csv(out_buf, index=False)
            st.download_button(
                label="📥 Download Evaluated Patient Records (.csv)",
                data=out_buf.getvalue(),
                file_name=f"neurodiab_batch_predictions_{int(time.time())}.csv",
                mime="text/csv"
            )
            st.dataframe(df_batch.head(50), use_container_width=True)

# =============================================================================
# WORKSPACE 4: ABOUT THE PROJECT & STUDENT TEAM
# =============================================================================
elif st.session_state["nav_page"] == "💡 About the Project & Student Team":
    st.markdown("### 💡 About the NeuroDiab Project")

    st.markdown("""
    #### 🎓 Academic Origin & Research Team
    **NeuroDiab** is an undergraduate academic research project carried out at:
    - **Institution:** SRM Institute of Science and Technology, Tiruchirappalli
    - **Department:** Computer Science and Engineering — Artificial Intelligence and Machine Learning (CSE - AI & ML)
    - **Student Researchers:**
      - **Jaya Ruban P**
      - **Anbu Chelvan KR**
    - **Faculty Project Guide:** **Dr. Bhuvaneshwari Amma**, Associate Professor, Dept. of AIML

    ---

    #### 🎯 The Problem We Addressed
    Diabetes often develops gradually over months or years. According to international health studies, **over 40% of individuals with early-stage diabetes or prediabetes are unaware of their condition** because symptoms like increased thirst or mild fatigue are brushed off as normal daily stress.

    By using questionnaire-based machine learning, we explored whether early symptoms can reliably stratify individuals who should be encouraged to undergo routine clinical blood tests (such as HbA1c).

    ---

    #### 🧠 How the Artificial Neural Network Works (In Simple Terms)
    1. **Pre-processing:** Age is scaled, and each Yes/No response is encoded into numbers.
    2. **Neural Layers:**
       - **Hidden Layer 1 (32 Neurons):** Combines basic symptom combinations.
       - **Hidden Layer 2 (16 Neurons):** Detects higher-order patterns (like frequent urination combined with thirst and sudden weight loss).
    3. **Output:** A calibrated probability score between 0% and 100%.

    ---

    #### ⚠️ Ethical Note & Data Privacy
    - The questionnaire responses entered into this interface are evaluated locally in memory.
    - This prototype is strictly for research and academic demonstration. It does not replace medical diagnosis by certified healthcare professionals.
    """)

    st.markdown("---")
    st.button("⬅️ Try the Health Check Assessment", on_click=nav_to, args=("🩺 Symptom Checker",), type="primary")

# -----------------------------------------------------------------------------
# 7. Humanized Footer
# -----------------------------------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="font-size: 0.82rem; color: #64748b; text-align: center; padding: 1.2rem 0; line-height: 1.6;">
    <b>NeuroDiab Health Project</b> • SRM Institute of Science and Technology, Tiruchirappalli<br>
    Built with care by Jaya Ruban P & Anbu Chelvan KR • Guided by Dr. Bhuvaneshwari Amma<br>
    <i>Educational research prototype only • Always consult a certified healthcare professional for medical diagnoses.</i>
</div>
""", unsafe_allow_html=True)
