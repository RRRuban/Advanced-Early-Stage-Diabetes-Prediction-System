"""NeuroDiab — AI Early Diabetes Risk Screening & Clinical Care Portal.
Combines trained Artificial Neural Network & ML classifiers with a modern hospital portal experience.
"""

from pathlib import Path
import base64
import datetime
import io
import json
import time

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# 1. Page Configuration & Hospital Portal Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="NeuroDiab | Specialist AI Health Diagnostics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

NAV_PAGES = [
    "🏠 Home & Screening",
    "📊 Model Accuracy",
    "📁 Batch Screening",
    "📅 Book Consultation",
]

DOMAIN_OPTIONS = [
    "All Symptom Domains",
    "Kidneys & Fluid",
    "Metabolic & Heart",
    "Cellular Energy",
    "Vision & Sensory",
    "Nerves & Muscle",
    "Skin & Healing",
]

HOSPITAL_PORTAL_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    :root {
        --primary-blue: #275a75;
        --secondary-blue: #4f7e9b;
        --steel-blue: #6096b4;
        --soft-blue: #93bfcf;
        --light-bg: #f4f8fb;
        --card-white: #ffffff;
        --accent-emerald: #059669;
        --accent-rose: #e11d48;
        --accent-amber: #d97706;
        --text-dark: #16384c;
        --text-muted: #5a6f82;
        --border-subtle: #dbe6ee;
    }

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-dark);
    }

    .stApp {
        background: linear-gradient(180deg, #f3f7fa 0%, #f8fbfd 45%, #f4f8fb 100%);
    }

    /* Hide default Streamlit header/footer chrome clutter while keeping layout clean */
    header[data-testid="stHeader"] {
        background: transparent;
    }

    .main .block-container {
        padding-top: 0.9rem;
        padding-bottom: 3.5rem;
        max-width: 1360px;
    }

    /* ---------- Keyed Container Styles (Native Streamlit Containers) ---------- */
    .st-key-navbar_box {
        background: #ffffff;
        border: 1px solid var(--border-subtle);
        border-radius: 18px;
        padding: 0.7rem 1.25rem;
        box-shadow: 0 6px 20px -6px rgba(39, 90, 117, 0.08);
        margin-bottom: 1.2rem;
    }

    /* Make horizontal nav radio look like crisp pills */
    .st-key-navbar_box div[role="radiogroup"] {
        display: flex;
        flex-wrap: wrap;
        gap: 0.35rem;
        justify-content: center;
        background: #f1f6f9;
        padding: 0.28rem;
        border-radius: 12px;
    }
    .st-key-navbar_box div[role="radiogroup"] label {
        padding: 0.38rem 0.75rem !important;
        border-radius: 9px !important;
        margin: 0 !important;
        font-size: 0.86rem !important;
        font-weight: 600 !important;
        color: #4b6577 !important;
        border: none !important;
        transition: all 0.18s ease !important;
    }
    .st-key-navbar_box div[role="radiogroup"] label:has(input:checked) {
        background: #ffffff !important;
        color: #275a75 !important;
        box-shadow: 0 2px 8px rgba(39, 90, 117, 0.12) !important;
    }
    .st-key-navbar_box div[role="radiogroup"] label div[data-testid="stMarkdownContainer"] p {
        font-size: 0.84rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
    }
    /* Hide the tiny radio dot inside navbar pills */
    .st-key-navbar_box div[role="radiogroup"] label > div:first-child {
        display: none !important;
    }

    /* Hero Card */
    .st-key-hero_left_card {
        background: linear-gradient(135deg, #e5f0f6 0%, #d4e7f1 55%, #c5dfec 100%);
        border: 1px solid rgba(255, 255, 255, 0.9);
        border-radius: 26px;
        padding: 2rem 2.3rem 1.8rem;
        box-shadow: 0 14px 34px -10px rgba(39, 90, 117, 0.16);
        height: 100%;
    }

    .st-key-hero_right_card {
        background: #ffffff;
        border: 1px solid var(--border-subtle);
        border-radius: 26px;
        padding: 1.5rem 1.4rem;
        box-shadow: 0 14px 34px -12px rgba(39, 90, 117, 0.14);
        height: 100%;
    }

    /* Blue Quick Filter Bar */
    .st-key-filter_bar_card {
        background: linear-gradient(135deg, #5d94b2 0%, #487996 100%);
        border-radius: 20px;
        padding: 1.05rem 1.4rem 1.15rem;
        box-shadow: 0 10px 26px -8px rgba(72, 121, 150, 0.35);
        margin-top: 0.4rem;
        margin-bottom: 1.6rem;
    }
    .st-key-filter_bar_card label,
    .st-key-filter_bar_card .filter-caption {
        color: #f1f7fa !important;
        font-size: 0.78rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.02em;
    }

    /* Form Wrapper Card */
    .st-key-screening_form_card,
    .st-key-booking_form_card,
    .st-key-batch_card,
    .st-key-models_card {
        background: #ffffff;
        border: 1px solid var(--border-subtle);
        border-radius: 22px;
        padding: 1.8rem 2rem;
        box-shadow: 0 8px 24px -8px rgba(39, 90, 117, 0.08);
        margin-bottom: 1.5rem;
    }

    /* Results Card */
    .st-key-results_card {
        background: #ffffff;
        border: 1px solid var(--border-subtle);
        border-radius: 22px;
        padding: 1.7rem 2rem;
        box-shadow: 0 10px 28px -10px rgba(39, 90, 117, 0.1);
        margin-bottom: 1.8rem;
    }

    /* Lower Services Banner */
    .st-key-services_banner_card {
        background: linear-gradient(135deg, #6096b4 0%, #3d6d89 100%);
        border-radius: 26px;
        padding: 2.2rem 2.2rem;
        box-shadow: 0 14px 30px -10px rgba(39, 90, 117, 0.28);
        margin-top: 1.4rem;
        margin-bottom: 1rem;
    }

    /* Organ Category Card Wrapper */
    div[class*="st-key-organ_card_"] {
        background: #ffffff;
        border: 1px solid var(--border-subtle);
        border-radius: 18px;
        padding: 1rem 0.7rem 0.85rem;
        text-align: center;
        box-shadow: 0 4px 14px -4px rgba(39, 90, 117, 0.08);
        transition: all 0.2s ease;
    }
    div[class*="st-key-organ_card_"]:hover {
        border-color: #6096b4;
        transform: translateY(-2px);
        box-shadow: 0 10px 20px -6px rgba(39, 90, 117, 0.15);
    }

    /* Highlighted active organ card */
    .organ-card-active {
        border: 2px solid #275a75;
        background: #eef6fa;
        border-radius: 12px;
        padding: 0.45rem 0.35rem;
        margin-bottom: 0.4rem;
    }

    /* ---------- Typography & Custom Elements ---------- */
    .brand-logo {
        display: flex;
        align-items: center;
        gap: 0.55rem;
        font-size: 1.32rem;
        font-weight: 800;
        color: #275a75;
        letter-spacing: -0.02em;
        padding-top: 0.22rem;
    }
    .brand-pill {
        background: #e6f2f7;
        color: #275a75;
        font-size: 0.66rem;
        font-weight: 700;
        padding: 0.2rem 0.55rem;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        white-space: nowrap;
    }

    .hero-eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: rgba(255, 255, 255, 0.78);
        color: #275a75;
        font-size: 0.76rem;
        font-weight: 700;
        padding: 0.28rem 0.75rem;
        border-radius: 9999px;
        margin-bottom: 0.9rem;
        border: 1px solid rgba(39, 90, 117, 0.12);
    }
    .hero-headline {
        font-size: 2.5rem;
        font-weight: 800;
        color: #16384c;
        line-height: 1.13;
        letter-spacing: -0.03em;
        margin-bottom: 0.85rem;
    }
    .hero-subheadline {
        font-size: 1rem;
        color: #3f586b;
        line-height: 1.6;
        max-width: 650px;
        margin-bottom: 1.35rem;
    }

    .metric-ribbon {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin-top: 1.45rem;
        padding-top: 1.25rem;
        border-top: 1px solid rgba(39, 90, 117, 0.14);
    }
    .metric-big-num {
        font-size: 1.85rem;
        font-weight: 800;
        color: #16384c;
        line-height: 1.05;
    }
    .metric-label-text {
        font-size: 0.8rem;
        font-weight: 600;
        color: #4b6577;
        margin-top: 0.25rem;
    }

    /* Doctor Spotlight */
    .doctor-spotlight-inner {
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
    }
    .doctor-badge-online {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        background: #eafaf1;
        color: #059669;
        font-size: 0.74rem;
        font-weight: 700;
        padding: 0.25rem 0.7rem;
        border-radius: 9999px;
        border: 1px solid #a7f3d0;
        margin-bottom: 0.85rem;
    }
    .doctor-avatar-circle {
        width: 124px;
        height: 124px;
        border-radius: 50%;
        background: linear-gradient(135deg, #93bfcf 0%, #275a75 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        margin-bottom: 0.9rem;
        border: 4px solid #f4f8fb;
        box-shadow: 0 8px 18px rgba(39, 90, 117, 0.18);
        font-size: 3.3rem;
    }
    .doctor-avatar-img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: top center;
    }
    .doctor-name {
        font-size: 1.25rem;
        font-weight: 800;
        color: #16384c;
    }
    .doctor-role {
        font-size: 0.82rem;
        color: #5a6f82;
        font-weight: 600;
        margin-bottom: 0.85rem;
    }
    .doctor-quote {
        font-size: 0.84rem;
        color: #425a6c;
        line-height: 1.55;
        background: #f6f9fc;
        padding: 0.85rem 1rem;
        border-radius: 14px;
        border: 1px solid var(--border-subtle);
        width: 100%;
    }

    /* Organ Circles */
    .organ-icon-circle {
        width: 58px;
        height: 58px;
        border-radius: 50%;
        background: #edf5fa;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.7rem;
        margin: 0 auto 0.45rem;
        border: 2px dashed #8bb7ca;
    }
    .organ-label {
        font-size: 0.9rem;
        font-weight: 700;
        color: #16384c;
        line-height: 1.25;
    }
    .organ-subtext {
        font-size: 0.74rem;
        color: #64748b;
        margin-top: 0.18rem;
        margin-bottom: 0.55rem;
        min-height: 2rem;
    }

    /* Symptom Block */
    .symptom-header {
        display: flex;
        align-items: center;
        gap: 0.45rem;
        font-size: 0.95rem;
        font-weight: 700;
        color: #16384c;
        margin-top: 0.55rem;
    }
    .symptom-header-highlight {
        background: #e6f3f9;
        border-left: 4px solid #275a75;
        padding: 0.35rem 0.65rem;
        border-radius: 8px;
    }
    .domain-tag {
        display: inline-block;
        font-size: 0.66rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        padding: 0.12rem 0.48rem;
        border-radius: 9999px;
        background: #eef5f9;
        color: #275a75;
    }

    /* Result Banners */
    .portal-alert-high {
        background: #fff1f2;
        border: 2px solid #fecdd3;
        border-left: 7px solid #e11d48;
        border-radius: 18px;
        padding: 1.55rem 1.7rem;
        color: #881337;
        margin: 0.6rem 0 1.4rem;
    }
    .portal-alert-low {
        background: #f0fdf4;
        border: 2px solid #bbf7d0;
        border-left: 7px solid #059669;
        border-radius: 18px;
        padding: 1.55rem 1.7rem;
        color: #14532d;
        margin: 0.6rem 0 1.4rem;
    }

    /* Cards inside services banner */
    .service-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.25rem 1.35rem;
        color: #16384c;
        box-shadow: 0 8px 18px rgba(15, 38, 52, 0.08);
        border: 1px solid var(--border-subtle);
        height: 100%;
    }
    .service-card-title {
        font-size: 1rem;
        font-weight: 800;
        color: #275a75;
        margin-bottom: 0.4rem;
        display: flex;
        align-items: center;
        gap: 0.45rem;
    }
    .service-card-text {
        font-size: 0.84rem;
        color: #4b6172;
        line-height: 1.5;
    }

    .kpi-tile {
        background: #f8fbfd;
        border: 1px solid var(--border-subtle);
        border-radius: 14px;
        padding: 1rem 1.1rem;
        text-align: center;
    }
    .kpi-num {
        font-size: 1.9rem;
        font-weight: 800;
        color: #16384c;
        line-height: 1.1;
    }
    .kpi-lbl {
        font-size: 0.74rem;
        font-weight: 700;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-top: 0.25rem;
    }

    .section-title-center {
        text-align: center;
        margin: 0.5rem 0 1.1rem;
    }
    .section-title-center h2 {
        font-size: 1.65rem;
        font-weight: 800;
        color: #16384c;
        margin: 0;
        letter-spacing: -0.02em;
    }
    .section-title-center p {
        font-size: 0.94rem;
        color: #5a6f82;
        margin: 0.25rem 0 0;
    }

    /* Cleaner buttons */
    div.stButton > button {
        border-radius: 11px !important;
        font-weight: 700 !important;
        transition: all 0.16s ease !important;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #275a75 0%, #3a7594 100%) !important;
        border: none !important;
        color: #ffffff !important;
        box-shadow: 0 6px 14px -4px rgba(39, 90, 117, 0.35) !important;
    }
    div.stButton > button[kind="primary"]:hover {
        filter: brightness(1.06);
        transform: translateY(-1px);
    }

    @media (max-width: 900px) {
        .hero-headline { font-size: 1.9rem; }
        .metric-ribbon { grid-template-columns: repeat(2, 1fr); }
    }
</style>
"""
st.markdown(HOSPITAL_PORTAL_CSS, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. Resource & Asset Discovery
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
def load_all_models(models_folder: Path | None):
    models = {}
    if not models_folder or not models_folder.is_dir():
        return models

    model_mapping = {
        "Neural Network (ANN / MLP)": ["ann_pipeline.joblib", "ann_review2_pipeline.joblib"],
        "Support Vector Machine (SVM)": ["svm_pipeline.joblib"],
        "Random Forest Classifier": ["random_forest_pipeline.joblib"],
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


@st.cache_data(show_spinner=False)
def get_doctor_image_b64():
    candidates_img = [
        ROOT.parent / "assets" / "doctor_profile.jpg",
        ROOT / "assets" / "doctor_profile.jpg",
        ROOT / "doctor_profile.jpg",
        ROOT.parent / "doctor_profile.jpg",
    ]
    img_path = next((p for p in candidates_img if p.is_file()), None)
    if img_path:
        try:
            return base64.b64encode(img_path.read_bytes()).decode("utf-8")
        except Exception:
            return None
    return None


@st.cache_data(show_spinner=False)
def load_metrics_tables(reports_folder: Path | None):
    df_holdout = None
    df_cv = None
    if reports_folder and reports_folder.is_dir():
        m_json = reports_folder / "model_comparison_metrics.json"
        if m_json.is_file():
            df_holdout = pd.DataFrame(json.loads(m_json.read_text(encoding="utf-8")))
        cv_csv = reports_folder / "grouped_5fold_cv_metrics.csv"
        if cv_csv.is_file():
            df_cv = pd.read_csv(cv_csv)
    if df_holdout is None:
        df_holdout = pd.DataFrame([
            {"model": "SVM", "accuracy": 0.9561, "precision": 0.9438, "recall_sensitivity": 1.0000, "specificity": 0.8333, "f1_score": 0.9711, "roc_auc": 0.9940},
            {"model": "Random Forest", "accuracy": 0.9561, "precision": 0.9647, "recall_sensitivity": 0.9762, "specificity": 0.9000, "f1_score": 0.9704, "roc_auc": 0.9893},
            {"model": "KNN", "accuracy": 0.9298, "precision": 0.9419, "recall_sensitivity": 0.9643, "specificity": 0.8333, "f1_score": 0.9529, "roc_auc": 0.9288},
            {"model": "Decision Tree", "accuracy": 0.9298, "precision": 0.9634, "recall_sensitivity": 0.9405, "specificity": 0.9000, "f1_score": 0.9518, "roc_auc": 0.9202},
            {"model": "ANN", "accuracy": 0.8684, "precision": 0.9059, "recall_sensitivity": 0.9167, "specificity": 0.7333, "f1_score": 0.9112, "roc_auc": 0.9583},
            {"model": "Logistic Regression", "accuracy": 0.8684, "precision": 0.9059, "recall_sensitivity": 0.9167, "specificity": 0.7333, "f1_score": 0.9112, "roc_auc": 0.9631},
        ])
    return df_holdout, df_cv


ALL_MODELS = load_all_models(MODELS_DIR)
DOCTOR_IMG_B64 = get_doctor_image_b64()
DF_HOLDOUT_METRICS, DF_CV_METRICS = load_metrics_tables(REPORTS_DIR)

# -----------------------------------------------------------------------------
# 3. Clinical Symptom Metadata & Specialist Directory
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

REQUIRED_FEATURE_COLS = ["Age", "Gender", *ALL_SYMPTOMS]

HUMAN_SYMPTOMS = {
    "Polyuria": {
        "name": "Frequent Urination",
        "domain": "Kidneys & Fluid",
        "question": "Do you need to pee much more often than usual, especially waking up at night?",
        "tip": "When blood sugar stays high, the kidneys pull extra water to flush glucose out.",
    },
    "Polydipsia": {
        "name": "Excessive or Constant Thirst",
        "domain": "Metabolic & Heart",
        "question": "Do you feel thirsty even right after drinking water?",
        "tip": "Losing fluid through frequent urination triggers strong thirst signals.",
    },
    "sudden weight loss": {
        "name": "Sudden Unexplained Weight Loss",
        "domain": "Metabolic & Heart",
        "question": "Have you lost weight noticeably without changing your diet or exercise?",
        "tip": "When cells cannot use sugar properly, the body burns fat and muscle for energy.",
    },
    "Polyphagia": {
        "name": "Persistent Hunger",
        "domain": "Cellular Energy",
        "question": "Do you still feel very hungry shortly after eating a full meal?",
        "tip": "Cells lacking steady energy keep signaling the brain for more food.",
    },
    "weakness": {
        "name": "Constant Fatigue & Weakness",
        "domain": "Cellular Energy",
        "question": "Do you feel drained or unusually tired even after resting well?",
        "tip": "Poor sugar uptake lowers day-to-day cellular energy availability.",
    },
    "visual blurring": {
        "name": "Blurry Vision",
        "domain": "Vision & Sensory",
        "question": "Does your eyesight blur or shift in focus at times during the day?",
        "tip": "Swings in blood sugar temporarily change fluid levels inside the eye lens.",
    },
    "partial paresis": {
        "name": "Numbness, Tingling or Weakness",
        "domain": "Nerves & Muscle",
        "question": "Do you notice pins-and-needles, numbness, or weak spots in your limbs?",
        "tip": "Long-term elevated glucose can irritate delicate peripheral nerves.",
    },
    "muscle stiffness": {
        "name": "Stiff or Cramping Muscles",
        "domain": "Nerves & Muscle",
        "question": "Do your muscles feel tight, stiff, or prone to cramping during daily tasks?",
        "tip": "Fluid and electrolyte shifts often contribute to muscle tightness.",
    },
    "Irritability": {
        "name": "Unusual Irritability or Mood Swings",
        "domain": "Vision & Sensory",
        "question": "Have you noticed quicker frustration or sudden shifts in mood?",
        "tip": "Rapid blood sugar fluctuations can temporarily affect energy and mood.",
    },
    "delayed healing": {
        "name": "Slow-Healing Cuts & Scratches",
        "domain": "Skin & Healing",
        "question": "Do small cuts or scrapes take much longer than usual to close up?",
        "tip": "Elevated glucose slows blood flow and normal skin repair.",
    },
    "Genital thrush": {
        "name": "Recurring Yeast / Thrush Infections",
        "domain": "Skin & Healing",
        "question": "Have you had recurring itching, soreness, or yeast infections?",
        "tip": "Extra sugar in fluids can encourage yeast overgrowth.",
    },
    "Itching": {
        "name": "Persistent Skin Itchiness",
        "domain": "Skin & Healing",
        "question": "Does your skin often feel dry, irritated, or persistently itchy?",
        "tip": "Dehydration and reduced circulation commonly cause dry, itchy skin.",
    },
    "Alopecia": {
        "name": "Hair Thinning or Patchy Loss",
        "domain": "Skin & Healing",
        "question": "Have you noticed unusual hair shedding or thinning patches?",
        "tip": "Ongoing metabolic stress can disrupt normal hair growth cycles.",
    },
    "Obesity": {
        "name": "Significant Overweight (BMI ≥ 30)",
        "domain": "Metabolic & Heart",
        "question": "Has a doctor noted a BMI of 30 or above, or significant weight gain around the waist?",
        "tip": "Higher visceral body fat increases the chance of insulin resistance.",
    },
}

ORGAN_CARDS = [
    ("Kidneys & Fluid", "💧", "Frequent urination & fluid balance"),
    ("Metabolic & Heart", "🫀", "Thirst, weight loss & BMI"),
    ("Cellular Energy", "🫁", "Fatigue, weakness & hunger"),
    ("Vision & Sensory", "👁️", "Blurry vision & mood shifts"),
    ("Nerves & Muscle", "🧠", "Tingling, numbness & stiffness"),
    ("Skin & Healing", "🩹", "Slow healing, itching & thrush"),
]

UCI_BENCHMARKS = {
    "Positive Diabetic Cohort (%)": {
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
    "Healthy Non-Diabetic Cohort (%)": {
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

SPECIALISTS = {
    "Dr. Anbu Chelvan, MD (Chief Endocrinologist)": {
        "name": "Dr. Anbu Chelvan, MD",
        "role": "Chief Endocrinologist & Clinical AI Advisor",
        "badge": "Available Today",
        "emoji": "👨‍⚕️",
        "use_photo": True,
        "specialties": [
            "Early Glycemic Risk Assessment",
            "Prediabetes Reversal & Prevention",
            "Fasting Glucose & HbA1c Review",
            "AI-Assisted Symptom Triage",
        ],
    },
    "Dr. Marcus Wright, MD (Preventive Diabetology)": {
        "name": "Dr. Marcus Wright, MD",
        "role": "Senior Diabetologist & Clinical Lead",
        "badge": "Specialist On-Call",
        "emoji": "👨‍⚕️",
        "use_photo": False,
        "specialties": [
            "Metabolic Syndrome Management",
            "Neuropathy & Early Nerve Screening",
            "Long-Term Glucose Monitoring",
            "Preventive Cardiac-Metabolic Care",
        ],
    },
    "Dr. Elena Rostova, MD (Metabolic Health & Nutrition)": {
        "name": "Dr. Elena Rostova, MD",
        "role": "Metabolic Health & Lifestyle Specialist",
        "badge": "Accepting Consults",
        "emoji": "👩‍⚕️",
        "use_photo": False,
        "specialties": [
            "Low-Glycemic Nutrition Planning",
            "Insulin Sensitivity Coaching",
            "Sustainable Weight Management",
            "Post-Meal Exercise Protocols",
        ],
    },
}


# -----------------------------------------------------------------------------
# 4. Helpers & Guaranteed-Working Callbacks
# -----------------------------------------------------------------------------
def init_state():
    defaults = {
        "nav_page": NAV_PAGES[0],
        "main_hospital_nav": NAV_PAGES[0],
        "active_domain": "All Symptom Domains",
        "domain_select_box": "All Symptom Domains",
        "active_model": list(ALL_MODELS.keys())[0] if ALL_MODELS else "Neural Network (ANN / MLP)",
        "model_select_box": list(ALL_MODELS.keys())[0] if ALL_MODELS else "Neural Network (ANN / MLP)",
        "flt_age_group": "Keep Current Age",
        "flt_gender_val": "Keep Current Sex",
        "Age": 42,
        "Gender": "Male",
        "show_only_domain": False,
        "last_evaluated_at": None,
        "batch_mode": None,
        "batch_df": None,
        "batch_label": "",
        "latest_booking": None,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val
    for s in ALL_SYMPTOMS:
        if s not in st.session_state:
            st.session_state[s] = "No"


init_state()


def nav_to(page_name: str):
    """Switch page cleanly and keep top navbar radio in sync."""
    st.session_state["nav_page"] = page_name
    st.session_state["main_hospital_nav"] = page_name


def on_nav_radio_change():
    st.session_state["nav_page"] = st.session_state["main_hospital_nav"]


def select_domain(domain_name: str):
    st.session_state["active_domain"] = domain_name
    st.session_state["domain_select_box"] = domain_name


def on_domain_dropdown_change():
    st.session_state["active_domain"] = st.session_state["domain_select_box"]


def on_model_dropdown_change():
    st.session_state["active_model"] = st.session_state["model_select_box"]


def apply_filter_bar():
    st.session_state["active_domain"] = st.session_state["domain_select_box"]
    st.session_state["active_model"] = st.session_state["model_select_box"]
    age_choice = st.session_state["flt_age_group"]
    if "Young" in age_choice:
        st.session_state["Age"] = 26
    elif "Middle" in age_choice:
        st.session_state["Age"] = 45
    elif "Senior" in age_choice:
        st.session_state["Age"] = 66
    gender_choice = st.session_state["flt_gender_val"]
    if gender_choice in {"Male", "Female"}:
        st.session_state["Gender"] = gender_choice
    st.session_state["last_evaluated_at"] = time.strftime("%H:%M:%S")


def set_preset_high_risk():
    st.session_state["Age"] = 52
    st.session_state["Gender"] = "Male"
    values = {
        "Polyuria": "Yes", "Polydipsia": "Yes", "sudden weight loss": "Yes",
        "weakness": "Yes", "Polyphagia": "Yes", "Genital thrush": "No",
        "visual blurring": "Yes", "Itching": "No", "Irritability": "Yes",
        "delayed healing": "Yes", "partial paresis": "Yes", "muscle stiffness": "No",
        "Alopecia": "No", "Obesity": "Yes",
    }
    for k, v in values.items():
        st.session_state[k] = v
    st.session_state["last_evaluated_at"] = time.strftime("%H:%M:%S")


def set_preset_healthy():
    st.session_state["Age"] = 32
    st.session_state["Gender"] = "Male"
    for s in ALL_SYMPTOMS:
        st.session_state[s] = "No"
    st.session_state["last_evaluated_at"] = time.strftime("%H:%M:%S")


def set_preset_atypical_female():
    st.session_state["Age"] = 44
    st.session_state["Gender"] = "Female"
    values = {
        "Polyuria": "Yes", "Polydipsia": "Yes", "sudden weight loss": "No",
        "weakness": "Yes", "Polyphagia": "No", "Genital thrush": "Yes",
        "visual blurring": "Yes", "Itching": "Yes", "Irritability": "No",
        "delayed healing": "Yes", "partial paresis": "No", "muscle stiffness": "Yes",
        "Alopecia": "Yes", "Obesity": "No",
    }
    for k, v in values.items():
        st.session_state[k] = v
    st.session_state["last_evaluated_at"] = time.strftime("%H:%M:%S")


def set_preset_senior_neuropathy():
    st.session_state["Age"] = 68
    st.session_state["Gender"] = "Male"
    values = {
        "Polyuria": "Yes", "Polydipsia": "No", "sudden weight loss": "Yes",
        "weakness": "Yes", "Polyphagia": "No", "Genital thrush": "No",
        "visual blurring": "Yes", "Itching": "Yes", "Irritability": "No",
        "delayed healing": "Yes", "partial paresis": "Yes", "muscle stiffness": "Yes",
        "Alopecia": "No", "Obesity": "No",
    }
    for k, v in values.items():
        st.session_state[k] = v
    st.session_state["last_evaluated_at"] = time.strftime("%H:%M:%S")


def set_preset_random():
    rng = np.random.default_rng()
    st.session_state["Age"] = int(rng.integers(20, 78))
    st.session_state["Gender"] = str(rng.choice(["Male", "Female"]))
    for s in ALL_SYMPTOMS:
        st.session_state[s] = str(rng.choice(["No", "Yes"], p=[0.6, 0.4]))
    st.session_state["last_evaluated_at"] = time.strftime("%H:%M:%S")


def set_reset_all():
    st.session_state["Age"] = 35
    st.session_state["Gender"] = "Male"
    st.session_state["active_domain"] = "All Symptom Domains"
    st.session_state["domain_select_box"] = "All Symptom Domains"
    st.session_state["show_only_domain"] = False
    for s in ALL_SYMPTOMS:
        st.session_state[s] = "No"
    st.session_state["last_evaluated_at"] = None


def mark_evaluated():
    st.session_state["last_evaluated_at"] = time.strftime("%H:%M:%S")


def load_batch_sample():
    if DATA_FILE and DATA_FILE.is_file():
        df = pd.read_csv(DATA_FILE).sample(n=100, random_state=42).reset_index(drop=True)
        st.session_state["batch_mode"] = "live"
        st.session_state["batch_df"] = df
        st.session_state["batch_label"] = "Sample Patient Cohort from UCI Dataset (N=100)"


def load_batch_full():
    if DATA_FILE and DATA_FILE.is_file():
        df = pd.read_csv(DATA_FILE).reset_index(drop=True)
        st.session_state["batch_mode"] = "live"
        st.session_state["batch_df"] = df
        st.session_state["batch_label"] = "Full UCI Early Stage Diabetes Dataset (N=520)"


def load_batch_holdout():
    if REPORTS_DIR:
        cand = REPORTS_DIR / "test_predictions.csv"
        if cand.is_file():
            st.session_state["batch_mode"] = "holdout"
            st.session_state["batch_df"] = pd.read_csv(cand)
            st.session_state["batch_label"] = "Saved Held-Out Test Split Predictions (N=114)"


def clear_batch_data():
    st.session_state["batch_mode"] = None
    st.session_state["batch_df"] = None
    st.session_state["batch_label"] = ""


def is_positive(label) -> bool:
    if isinstance(label, str):
        return label.strip().lower() in {"1", "positive", "yes", "true"}
    return label == 1 or label is True


def run_single_patient(model, patient_dict: dict):
    df_row = pd.DataFrame([patient_dict], columns=REQUIRED_FEATURE_COLS)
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
            prob = 0.90 if pos else 0.10
    else:
        prob = 0.90 if pos else 0.10
    return pos, prob


def run_batch_predictions(model, df_raw: pd.DataFrame):
    df_norm = df_raw.copy()
    # Case-insensitive column matcher so user CSVs with slightly different casing still work
    lower_map = {c.strip().lower(): c for c in df_norm.columns}
    missing = [col for col in REQUIRED_FEATURE_COLS if col.lower() not in lower_map]
    if missing:
        return None, missing

    X = pd.DataFrame()
    X["Age"] = pd.to_numeric(df_norm[lower_map["age"]], errors="coerce").fillna(45).astype(int)
    X["Gender"] = (
        df_norm[lower_map["gender"]].astype(str).str.strip().str.capitalize()
        .where(lambda s: s.isin(["Male", "Female"]), "Male")
    )
    for col in ALL_SYMPTOMS:
        raw = df_norm[lower_map[col.lower()]].astype(str).str.strip().str.lower()
        X[col] = np.where(raw.isin(["yes", "1", "true", "y", "positive"]), "Yes", "No")

    preds = model.predict(X)
    pos_flags = np.array([is_positive(p) for p in preds])
    if hasattr(model, "predict_proba"):
        try:
            probs_all = model.predict_proba(X)
            classes = list(model.classes_)
            pos_idx = [i for i, c in enumerate(classes) if is_positive(c)]
            idx = pos_idx[0] if pos_idx else -1
            probs = probs_all[:, idx].astype(float)
        except Exception:
            probs = np.where(pos_flags, 0.90, 0.10)
    else:
        probs = np.where(pos_flags, 0.90, 0.10)

    out = df_raw.copy()
    out["AI_Risk_Class"] = np.where(pos_flags, "Positive (Elevated Risk)", "Negative (Normal)")
    out["AI_Risk_Probability_%"] = np.round(probs * 100.0, 1)
    return out, []


def render_doctor_card(spec: dict):
    if spec.get("use_photo") and DOCTOR_IMG_B64:
        avatar_html = f'<img class="doctor-avatar-img" src="data:image/jpeg;base64,{DOCTOR_IMG_B64}" alt="{spec["name"]}" />'
    else:
        avatar_html = spec.get("emoji", "👨‍⚕️")

    items_html = "<br>".join(f"• {s}" for s in spec.get("specialties", []))
    st.markdown(
        f"""
        <div class="doctor-spotlight-inner">
            <div class="doctor-badge-online"><span>●</span> {spec['badge']}</div>
            <div class="doctor-avatar-circle">{avatar_html}</div>
            <div class="doctor-name">{spec['name']}</div>
            <div class="doctor-role">{spec['role']}</div>
            <div class="doctor-quote" style="text-align: left;">
                <b>Focus Areas</b><br>
                {items_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def build_summary_text(current_patient: dict, model_name: str, is_pos: bool, score_pct: float) -> str:
    symptom_lines = "\n".join(
        f"- {HUMAN_SYMPTOMS[s]['name']}: {current_patient[s]}" for s in ALL_SYMPTOMS
    )
    return f"""NEURODIAB PATIENT SCREENING SUMMARY
Date: {time.strftime('%Y-%m-%d %H:%M')}
Reviewing Specialist: Dr. Anbu Chelvan, MD

PATIENT PROFILE:
- Age: {current_patient['Age']}
- Biological Sex: {current_patient['Gender']}
- Significant Overweight (BMI >= 30): {current_patient['Obesity']}

REPORTED SYMPTOMS:
{symptom_lines}

AI ASSESSMENT RESULT:
- Classifier Used: {model_name}
- Result: {'Elevated Diabetes Risk (Positive)' if is_pos else 'Low / Normal Risk (Negative)'}
- Estimated Risk Probability: {score_pct:.1f}%

QUESTIONS TO ASK YOUR DOCTOR:
1. Could these symptoms suggest prediabetes or early-stage diabetes?
2. Would you recommend a Fasting Plasma Glucose (FPG) or HbA1c test?
3. What diet, hydration, or activity changes make the most sense right now?

DISCLAIMER: Preliminary screening tool only. Not a medical diagnosis.
"""


# -----------------------------------------------------------------------------
# 5. Top Hospital Navbar (All Tabs & Buttons Synced Properly)
# -----------------------------------------------------------------------------
with st.container(key="navbar_box"):
    nav_col1, nav_col2, nav_col3 = st.columns([2.8, 6.8, 2.1], vertical_alignment="center")

    with nav_col1:
        st.markdown(
            """
            <div class="brand-logo">
                <span style="font-size: 1.55rem;">🏥</span>
                <span>NeuroDiab</span>
                <span class="brand-pill">AI Diagnostics</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with nav_col2:
        st.radio(
            "Navigation",
            NAV_PAGES,
            horizontal=True,
            label_visibility="collapsed",
            key="main_hospital_nav",
            on_change=on_nav_radio_change,
        )

    with nav_col3:
        st.button(
            "📅 Book Consult",
            on_click=nav_to,
            args=("📅 Book Consultation",),
            type="primary",
            width="stretch",
            key="top_book_btn",
        )


# -----------------------------------------------------------------------------
# 6. PAGE 1: HOME & SCREENING PORTAL
# -----------------------------------------------------------------------------
current_page = st.session_state["nav_page"]

if current_page == "🏠 Home & Screening":
    # Hero Split Section (Native containers prevent broken DOM tags)
    hero_left, hero_right = st.columns([7.2, 3.8], gap="medium")

    with hero_left:
        with st.container(key="hero_left_card"):
            st.markdown(
                """
                <div class="hero-eyebrow">● Live Multi-Model Diabetes Risk Portal</div>
                <div class="hero-headline">Advanced AI Diagnostics<br>for a Healthy Lifestyle</div>
                <div class="hero-subheadline">
                    Check early diabetes warning signs in under a minute using our trained Artificial Neural Network and five companion clinical models. Get clear risk scoring, symptom insights, and a printable summary for your doctor visit.
                </div>
                """,
                unsafe_allow_html=True,
            )

            h_b1, h_b2, h_b3 = st.columns([1.45, 1.55, 1.2])
            with h_b1:
                st.button(
                    "▶ Try High-Risk Demo",
                    on_click=set_preset_high_risk,
                    type="primary",
                    width="stretch",
                    help="Loads a classic symptomatic profile so you can see the AI risk dashboard in action immediately",
                )
            with h_b2:
                st.button(
                    "📊 Compare 6 AI Models",
                    on_click=nav_to,
                    args=("📊 Model Accuracy",),
                    width="stretch",
                )
            with h_b3:
                st.button(
                    "📁 Batch Check",
                    on_click=nav_to,
                    args=("📁 Batch Screening",),
                    width="stretch",
                )

            st.markdown(
                f"""
                <div class="metric-ribbon">
                    <div>
                        <div class="metric-big-num">520</div>
                        <div class="metric-label-text">Clinical Records</div>
                    </div>
                    <div>
                        <div class="metric-big-num">100%</div>
                        <div class="metric-label-text">Top Hold-Out Recall</div>
                    </div>
                    <div>
                        <div class="metric-big-num">{len(ALL_MODELS) or 6} Models</div>
                        <div class="metric-label-text">Live Ensemble</div>
                    </div>
                    <div>
                        <div class="metric-big-num">Instant</div>
                        <div class="metric-label-text">Risk Breakdown</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with hero_right:
        with st.container(key="hero_right_card"):
            if DOCTOR_IMG_B64:
                hero_avatar = (
                    f'<img class="doctor-avatar-img" src="data:image/jpeg;base64,{DOCTOR_IMG_B64}" '
                    f'alt="Dr. Anbu Chelvan, MD" />'
                )
            else:
                hero_avatar = "👨‍⚕️"
            st.markdown(
                f"""
                <div class="doctor-spotlight-inner">
                    <div class="doctor-badge-online"><span>●</span> 2,500+ Clinical Verifications</div>
                    <div class="doctor-avatar-circle">{hero_avatar}</div>
                    <div class="doctor-name">Dr. Anbu Chelvan, MD</div>
                    <div class="doctor-role">Chief Endocrinologist & Clinical AI Advisor</div>
                    <div class="doctor-quote">
                        <i>"Early detection of glycemic symptoms makes a real difference. When spotted early, diabetes risk can often be managed or turned around."</i>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("<div style='height: 0.7rem;'></div>", unsafe_allow_html=True)
            st.button(
                "Schedule Review with Dr. Anbu",
                on_click=nav_to,
                args=("📅 Book Consultation",),
                width="stretch",
                key="hero_book_btn",
            )

    # Blue Quick Filter & Diagnostic Bar
    with st.container(key="filter_bar_card"):
        st.markdown(
            "<div style='color:#ffffff; font-size:0.95rem; font-weight:800; margin-bottom:0.45rem;'>"
            "⚡ Quick Diagnostic Setup & Filter Bar</div>",
            unsafe_allow_html=True,
        )
        bar_c1, bar_c2, bar_c3, bar_c4, bar_c5 = st.columns(
            [2.4, 2.7, 2.1, 1.9, 1.7], vertical_alignment="bottom"
        )
        model_names = list(ALL_MODELS.keys()) or ["Neural Network (ANN / MLP)"]
        with bar_c1:
            st.selectbox(
                "Symptom Domain",
                DOMAIN_OPTIONS,
                key="domain_select_box",
                on_change=on_domain_dropdown_change,
            )
        with bar_c2:
            st.selectbox(
                "Primary AI Model",
                model_names,
                key="model_select_box",
                on_change=on_model_dropdown_change,
            )
        with bar_c3:
            st.selectbox(
                "Age Preset",
                ["Keep Current Age", "Young Adult (26)", "Middle-Aged (45)", "Senior (66)"],
                key="flt_age_group",
            )
        with bar_c4:
            st.selectbox(
                "Sex Preset",
                ["Keep Current Sex", "Male", "Female"],
                key="flt_gender_val",
            )
        with bar_c5:
            st.button(
                "🔍 Apply Filters",
                on_click=apply_filter_bar,
                width="stretch",
                key="apply_filter_btn",
            )

    # 6 Interactive Organ / Symptom Domain Cards
    st.markdown(
        """
        <div class="section-title-center">
            <h2>Clinical Symptom Domains</h2>
            <p>Click any organ category to highlight or focus its warning signs in the checkup below</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cat_cols = st.columns(6, gap="small")
    for idx, (dom_name, emoji, desc) in enumerate(ORGAN_CARDS):
        is_active = st.session_state["active_domain"] == dom_name
        with cat_cols[idx]:
            with st.container(key=f"organ_card_{idx}"):
                active_cls = "organ-card-active" if is_active else ""
                st.markdown(
                    f"""
                    <div class="{active_cls}">
                        <div class="organ-icon-circle">{emoji}</div>
                        <div class="organ-label">{dom_name}</div>
                        <div class="organ-subtext">{desc}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.button(
                    "Active ✓" if is_active else "Explore",
                    key=f"organ_btn_{idx}",
                    on_click=select_domain,
                    args=(dom_name,),
                    type="primary" if is_active else "secondary",
                    width="stretch",
                )

    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

    # Interactive Patient Screening Questionnaire
    active_domain = st.session_state["active_domain"]
    selected_model = st.session_state["active_model"]
    yes_count = sum(1 for s in ALL_SYMPTOMS if st.session_state.get(s) == "Yes")

    with st.container(key="screening_form_card"):
        hdr_l, hdr_r = st.columns([4, 1.8], vertical_alignment="center")
        with hdr_l:
            st.markdown(
                f"""
                <div style="font-size:1.4rem; font-weight:800; color:#16384c;">
                    🩺 Patient Symptom Screening Assessment
                </div>
                <div style="font-size:0.88rem; color:#5a6f82;">
                    Answer in plain yes/no terms or tap a quick example profile. Risk updates live as you change answers.
                </div>
                """,
                unsafe_allow_html=True,
            )
        with hdr_r:
            st.markdown(
                f"""
                <div style="background:#eef6fa; border:1px solid #c6dfeb; border-radius:12px; padding:0.55rem 0.85rem; text-align:center;">
                    <div style="font-size:0.7rem; font-weight:700; color:#4b6577; text-transform:uppercase;">Symptoms Marked Yes</div>
                    <div style="font-size:1.35rem; font-weight:800; color:#275a75;">{yes_count} of {len(ALL_SYMPTOMS)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Quick Example Profile Chips
        st.markdown("##### ⚡ Quick Example Profiles")
        p_cols = st.columns([1.25, 1.25, 1.35, 1.3, 1.1, 0.95])
        with p_cols[0]:
            st.button("🔴 High-Risk", on_click=set_preset_high_risk, width="stretch", help="Classic symptomatic profile")
        with p_cols[1]:
            st.button("🟢 Healthy", on_click=set_preset_healthy, width="stretch", help="No symptoms reported")
        with p_cols[2]:
            st.button("🟡 Atypical Female", on_click=set_preset_atypical_female, width="stretch", help="Common non-classic signs in women")
        with p_cols[3]:
            st.button("🟣 Senior Nerve Signs", on_click=set_preset_senior_neuropathy, width="stretch", help="Older adult with tingling & stiffness")
        with p_cols[4]:
            st.button("🎲 Randomize", on_click=set_preset_random, width="stretch", help="Generate a random test profile")
        with p_cols[5]:
            st.button("🔄 Reset", on_click=set_reset_all, width="stretch", help="Reset all answers to No")

        # Active Domain Indicator & Optional Focus Toggle
        if active_domain != "All Symptom Domains":
            d_info_l, d_info_m, d_info_r = st.columns([3.5, 2, 1.2], vertical_alignment="center")
            with d_info_l:
                st.info(f"Highlighting symptom domain: **{active_domain}**", icon="🔎")
            with d_info_m:
                st.checkbox("Show only this domain", key="show_only_domain")
            with d_info_r:
                st.button("Clear Filter", on_click=select_domain, args=("All Symptom Domains",), width="stretch")

        st.markdown("---")

        # Helper to render a symptom question cleanly
        only_domain = st.session_state.get("show_only_domain", False) and active_domain != "All Symptom Domains"

        def render_symptom_item(field_key: str, show_tip: bool = False):
            info = HUMAN_SYMPTOMS[field_key]
            in_domain = active_domain != "All Symptom Domains" and info["domain"] == active_domain
            if only_domain and not in_domain:
                return
            hl_class = "symptom-header symptom-header-highlight" if in_domain else "symptom-header"
            st.markdown(
                f'<div class="{hl_class}"><span>{info["name"]}</span>'
                f'<span class="domain-tag">{info["domain"]}</span></div>',
                unsafe_allow_html=True,
            )
            caption_txt = f"{info['question']} — *{info['tip']}*" if show_tip else info["question"]
            st.caption(caption_txt)
            st.radio(
                info["name"],
                ["No", "Yes"],
                key=field_key,
                horizontal=True,
                label_visibility="collapsed",
            )

        f_c1, f_c2 = st.columns(2, gap="large")
        with f_c1:
            st.markdown("#### 👤 Demographics & Key Vitals")
            st.slider("Patient Age (Years)", min_value=15, max_value=90, key="Age")
            st.radio("Biological Sex", ["Male", "Female"], key="Gender", horizontal=True)
            render_symptom_item("Obesity", show_tip=False)

            st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
            st.markdown("#### 💧 Fluid, Thirst & Energy Signs")
            for field in ["Polyuria", "Polydipsia", "sudden weight loss", "Polyphagia", "weakness"]:
                render_symptom_item(field, show_tip=field in {"Polyuria", "Polydipsia"})

        with f_c2:
            st.markdown("#### ⚡ Vision, Mood & Nerve Signs")
            for field in ["visual blurring", "partial paresis", "muscle stiffness", "Irritability"]:
                render_symptom_item(field, show_tip=False)

            st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
            st.markdown("#### 🩹 Skin, Healing & Hair Signs")
            for field in ["delayed healing", "Genital thrush", "Itching", "Alopecia"]:
                render_symptom_item(field, show_tip=False)

        st.markdown("<div style='height:0.8rem;'></div>", unsafe_allow_html=True)
        run_check = st.button(
            "🚀 Run AI Risk Assessment & Update Guidance",
            type="primary",
            width="stretch",
            on_click=mark_evaluated,
            key="calculate_risk_btn",
        )
        if run_check or st.session_state.get("last_evaluated_at"):
            stamp = st.session_state.get("last_evaluated_at") or time.strftime("%H:%M:%S")
            st.caption(f"Live evaluation updated at **{stamp}** using **{selected_model}**.")

    # Live Results Dashboard Card
    current_patient = {
        "Age": int(st.session_state["Age"]),
        "Gender": st.session_state["Gender"],
        **{f: st.session_state[f] for f in ALL_SYMPTOMS},
    }

    with st.container(key="results_card"):
        st.markdown("### 📋 AI Risk Stratification & Clinical Evaluation")

        if selected_model in ALL_MODELS:
            active_pipeline = ALL_MODELS[selected_model]
            is_pos, prob_val = run_single_patient(active_pipeline, current_patient)
            score_pct = float(prob_val * 100.0) if prob_val is not None else (90.0 if is_pos else 10.0)

            if current_patient["Gender"] == "Female" and yes_count == 0:
                st.info(
                    "**Fairness note:** In the underlying UCI training dataset, most female records were labeled positive. "
                    "Because of that skew, some models assign higher baseline risk to female profiles even with zero symptoms. "
                    "Always confirm with a Fasting Plasma Glucose or HbA1c lab test.",
                    icon="ℹ️",
                )

            if is_pos:
                st.markdown(
                    f"""
                    <div class="portal-alert-high">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1rem;">
                            <div style="flex:1; min-width:260px;">
                                <div style="font-size:0.82rem; font-weight:800; text-transform:uppercase; color:#e11d48; letter-spacing:0.05em;">
                                    ⚠️ Elevated Risk Flagged
                                </div>
                                <div style="font-size:1.7rem; font-weight:800; color:#9f1239; margin:0.25rem 0;">
                                    Positive Screening — Follow-Up Recommended
                                </div>
                                <div style="font-size:0.94rem; color:#881337; line-height:1.55;">
                                    <b>{selected_model}</b> detected a symptom pattern linked with early-stage diabetes.
                                    This is an early screening estimate — not a diagnosis. A quick fasting blood sugar or HbA1c test with a doctor can confirm your actual status.
                                </div>
                            </div>
                            <div style="background:rgba(225,29,72,0.1); border:2px solid #fda4af; padding:0.9rem 1.5rem; border-radius:16px; text-align:center; min-width:155px;">
                                <div style="font-size:0.72rem; text-transform:uppercase; font-weight:700; color:#9f1239;">Risk Probability</div>
                                <div style="font-size:2.35rem; font-weight:900; color:#e11d48; line-height:1.1;">{score_pct:.1f}%</div>
                                <div style="font-size:0.72rem; color:#881337; font-weight:600;">Positive Likelihood</div>
                            </div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f"""
                    <div class="portal-alert-low">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:1rem;">
                            <div style="flex:1; min-width:260px;">
                                <div style="font-size:0.82rem; font-weight:800; text-transform:uppercase; color:#059669; letter-spacing:0.05em;">
                                    ✅ Low / Normal Risk Profile
                                </div>
                                <div style="font-size:1.7rem; font-weight:800; color:#14532d; margin:0.25rem 0;">
                                    Negative Screening — Few Warning Signs
                                </div>
                                <div style="font-size:0.94rem; color:#166534; line-height:1.55;">
                                    Your answers show low overlap with classic early diabetes patterns according to <b>{selected_model}</b>.
                                    Keep up balanced nutrition, daily movement, and routine annual checkups.
                                </div>
                            </div>
                            <div style="background:rgba(5,150,105,0.1); border:2px solid #a7f3d0; padding:0.9rem 1.5rem; border-radius:16px; text-align:center; min-width:155px;">
                                <div style="font-size:0.72rem; text-transform:uppercase; font-weight:700; color:#14532d;">Low-Risk Score</div>
                                <div style="font-size:2.35rem; font-weight:900; color:#059669; line-height:1.1;">{(100 - score_pct):.1f}%</div>
                                <div style="font-size:0.72rem; color:#166534; font-weight:600;">({score_pct:.1f}% risk)</div>
                            </div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            # Visual Charts Row
            v_col1, v_col2 = st.columns([5, 7], gap="medium")
            with v_col1:
                st.markdown("#### 🎯 Risk Probability Dial")
                bar_color = "#e11d48" if score_pct >= 65 else "#d97706" if score_pct >= 35 else "#059669"
                gauge_fig = go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=score_pct,
                        domain={"x": [0, 1], "y": [0, 1]},
                        title={
                            "text": f"<b>{selected_model}</b>",
                            "font": {"size": 13, "family": "Plus Jakarta Sans", "color": "#16384c"},
                        },
                        number={"suffix": "%", "font": {"size": 34, "color": bar_color}},
                        gauge={
                            "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#94a3b8"},
                            "bar": {"color": bar_color, "thickness": 0.3},
                            "bgcolor": "#f8fafc",
                            "borderwidth": 1,
                            "bordercolor": "#cbd5e1",
                            "steps": [
                                {"range": [0, 35], "color": "rgba(5, 150, 105, 0.16)"},
                                {"range": [35, 65], "color": "rgba(217, 119, 6, 0.16)"},
                                {"range": [65, 100], "color": "rgba(225, 29, 72, 0.16)"},
                            ],
                        },
                    )
                )
                gauge_fig.update_layout(
                    height=280,
                    margin=dict(l=20, r=20, t=48, b=16),
                    paper_bgcolor="rgba(0,0,0,0)",
                    font=dict(family="Plus Jakarta Sans"),
                )
                st.plotly_chart(gauge_fig, width="stretch")

            with v_col2:
                st.markdown("#### 🕸️ Your Symptom Footprint vs. Dataset Cohorts")
                radar_labels = list(UCI_BENCHMARKS["Positive Diabetic Cohort (%)"].keys())
                field_lookup = {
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
                patient_vals = [100 if st.session_state[field_lookup[k]] == "Yes" else 0 for k in radar_labels]
                diab_vals = [UCI_BENCHMARKS["Positive Diabetic Cohort (%)"][k] for k in radar_labels]
                norm_vals = [UCI_BENCHMARKS["Healthy Non-Diabetic Cohort (%)"][k] for k in radar_labels]

                radar_fig = go.Figure()
                radar_fig.add_trace(
                    go.Scatterpolar(
                        r=diab_vals + [diab_vals[0]],
                        theta=radar_labels + [radar_labels[0]],
                        fill="toself",
                        name="Diabetic Cohort (%)",
                        line=dict(color="rgba(225, 29, 72, 0.75)", width=2, dash="dot"),
                        fillcolor="rgba(225, 29, 72, 0.08)",
                    )
                )
                radar_fig.add_trace(
                    go.Scatterpolar(
                        r=norm_vals + [norm_vals[0]],
                        theta=radar_labels + [radar_labels[0]],
                        fill="toself",
                        name="Healthy Cohort (%)",
                        line=dict(color="rgba(5, 150, 105, 0.75)", width=2, dash="dot"),
                        fillcolor="rgba(5, 150, 105, 0.08)",
                    )
                )
                radar_fig.add_trace(
                    go.Scatterpolar(
                        r=patient_vals + [patient_vals[0]],
                        theta=radar_labels + [radar_labels[0]],
                        fill="toself",
                        name="Current Profile",
                        line=dict(color="#275a75", width=3),
                        fillcolor="rgba(39, 90, 117, 0.30)",
                    )
                )
                radar_fig.update_layout(
                    polar=dict(
                        radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=9, color="#64748b")),
                        angularaxis=dict(tickfont=dict(size=10)),
                    ),
                    height=280,
                    margin=dict(l=40, r=40, t=14, b=24),
                    paper_bgcolor="rgba(0,0,0,0)",
                    legend=dict(orientation="h", yanchor="bottom", y=-0.26, xanchor="center", x=0.5, font=dict(size=10)),
                    font=dict(family="Plus Jakarta Sans"),
                )
                st.plotly_chart(radar_fig, width="stretch")

            # Multi-Model Consensus
            if len(ALL_MODELS) > 1:
                st.markdown("#### ⚖️ Multi-Model Consensus Across All 6 Classifiers")
                consensus_rows = []
                for m_name, m_pipe in ALL_MODELS.items():
                    m_pos, m_prob = run_single_patient(m_pipe, current_patient)
                    consensus_rows.append({
                        "Model": m_name,
                        "Prediction": "Elevated Risk" if m_pos else "Normal",
                        "Score": float(m_prob) if m_prob is not None else (0.9 if m_pos else 0.1),
                        "Pos": int(m_pos),
                    })
                df_con = pd.DataFrame(consensus_rows)
                agree_pos = int(df_con["Pos"].sum())
                total_m = len(df_con)
                majority_pos = agree_pos >= total_m / 2
                shown_agree = agree_pos if majority_pos else (total_m - agree_pos)

                c_l, c_r = st.columns([3.8, 8.2], vertical_alignment="center")
                with c_l:
                    verdict_color = "#e11d48" if majority_pos else "#059669"
                    verdict_txt = "Elevated Risk" if majority_pos else "Normal Risk"
                    st.markdown(
                        f"""
                        <div class="kpi-tile" style="padding:1.4rem 1rem;">
                            <div class="kpi-lbl">Model Agreement</div>
                            <div style="font-size:2.4rem; font-weight:900; color:{verdict_color}; margin:0.25rem 0;">
                                {shown_agree} of {total_m}
                            </div>
                            <div style="font-size:0.88rem; font-weight:700; color:#1e293b;">
                                Agree on <span style="color:{verdict_color};">{verdict_txt}</span>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                with c_r:
                    bar_con = px.bar(
                        df_con,
                        x="Score",
                        y="Model",
                        orientation="h",
                        color="Prediction",
                        color_discrete_map={"Elevated Risk": "#e11d48", "Normal": "#059669"},
                        text=df_con["Score"].apply(lambda s: f"{s:.1%}"),
                        range_x=[0, 1.16],
                    )
                    bar_con.update_layout(
                        height=230,
                        margin=dict(l=10, r=20, t=8, b=10),
                        paper_bgcolor="rgba(0,0,0,0)",
                        plot_bgcolor="rgba(0,0,0,0)",
                        xaxis=dict(showgrid=True, gridcolor="#e2e8f0", tickformat=".0%", title="Risk Probability"),
                        yaxis=dict(autorange="reversed", title=""),
                        font=dict(family="Plus Jakarta Sans", size=11),
                        showlegend=False,
                    )
                    st.plotly_chart(bar_con, width="stretch")

            # Action Steps & Summary Download
            st.markdown("#### 🩺 Recommended Next Steps")
            g1, g2, g3 = st.columns(3)
            with g1:
                st.markdown(
                    """
                    <div class="service-card">
                        <div class="service-card-title">🩸 1. Lab Confirmation</div>
                        <div class="service-card-text">Ask a doctor for a <b>Fasting Plasma Glucose (FPG)</b> or <b>HbA1c</b> test. Normal HbA1c is below 5.7%; 5.7%–6.4% flags prediabetes.</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with g2:
                st.markdown(
                    """
                    <div class="service-card">
                        <div class="service-card-title">📝 2. 3-Day Symptom Log</div>
                        <div class="service-card-text">Jot down thirst spikes, nighttime bathroom trips, and energy dips over 3 days to give your physician clear real-life context.</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with g3:
                st.markdown(
                    """
                    <div class="service-card">
                        <div class="service-card-title">🥗 3. Everyday Habits</div>
                        <div class="service-card-text">Swap sugary drinks for water, favor fiber-rich meals, and take a relaxed 15-minute walk after meals to steady glucose.</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            summary_text = build_summary_text(current_patient, selected_model, is_pos, score_pct)
            st.markdown("<div style='height:0.8rem;'></div>", unsafe_allow_html=True)
            dl_c1, dl_c2, dl_c3 = st.columns([2.5, 2.2, 3.3], vertical_alignment="center")
            with dl_c1:
                st.download_button(
                    label="📥 Download Doctor Summary (.txt)",
                    data=summary_text,
                    file_name=f"neurodiab_summary_{int(time.time())}.txt",
                    mime="text/plain",
                    width="stretch",
                )
            with dl_c2:
                st.button(
                    "📅 Book Doctor Review",
                    on_click=nav_to,
                    args=("📅 Book Consultation",),
                    type="primary",
                    width="stretch",
                    key="results_book_btn",
                )
            with dl_c3:
                st.caption("Save this sheet and share it with a physician during your visit.")
        else:
            st.error("Trained model files could not be found in `review2_results/models/` or `models/`.")

    # Lower Services Banner
    with st.container(key="services_banner_card"):
        st.markdown(
            """
            <div style="color:#ffffff; margin-bottom:1.25rem;">
                <div style="font-size:1.9rem; font-weight:800; letter-spacing:-0.02em; margin-bottom:0.35rem;">
                    World-Class Diagnostic Intelligence for You & Your Loved Ones
                </div>
                <div style="font-size:0.95rem; color:#e6f0f5; max-width:720px;">
                    Built around transparent model benchmarks, clear symptom explanations, and practical next steps instead of confusing medical jargon.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        sc1, sc2, sc3, sc4 = st.columns(4)
        service_items = [
            ("🖥️", "Neural Risk AI", "Multi-Layer Perceptron (ANN) neural network paired with five classic ML models for side-by-side consensus."),
            ("🧪", "Laboratory Guidance", "Clear references for Fasting Plasma Glucose, HbA1c, and OGTT confirmation tests with your physician."),
            ("⚠️", "Early Warning Focus", "Highlights hallmark osmotic signs like frequent urination, constant thirst, and unexplained weight loss."),
            ("🥗", "Metabolic Care", "Practical everyday suggestions covering hydration, balanced meals, movement, and follow-up timing."),
        ]
        for col, (ico, title, body) in zip([sc1, sc2, sc3, sc4], service_items):
            with col:
                st.markdown(
                    f"""
                    <div class="service-card">
                        <div class="service-card-title"><span>{ico}</span><span>{title}</span></div>
                        <div class="service-card-text">{body}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# -----------------------------------------------------------------------------
# 7. PAGE 2: MODEL ACCURACY & COMPARISON
# -----------------------------------------------------------------------------
elif current_page == "📊 Model Accuracy":
    with st.container(key="models_card"):
        st.markdown("### 📊 Model Accuracy & Comparative Benchmarks")
        st.markdown(
            "All **6 classifiers** were evaluated on the **520-record Early Stage Diabetes dataset** "
            "using a grouped hold-out split (**N=114**) and **Stratified Grouped 5-Fold Cross-Validation** "
            "so duplicate records never leak between training and testing."
        )

        # Highlight KPI strip
        best_acc = DF_HOLDOUT_METRICS["accuracy"].max() * 100
        best_rec = DF_HOLDOUT_METRICS["recall_sensitivity"].max() * 100
        best_auc = DF_HOLDOUT_METRICS["roc_auc"].max()
        k1, k2, k3, k4 = st.columns(4)
        with k1:
            st.markdown(f'<div class="kpi-tile"><div class="kpi-num">520</div><div class="kpi-lbl">Total Records (251 Unique)</div></div>', unsafe_allow_html=True)
        with k2:
            st.markdown(f'<div class="kpi-tile"><div class="kpi-num">{best_acc:.1f}%</div><div class="kpi-lbl">Top Hold-Out Accuracy</div></div>', unsafe_allow_html=True)
        with k3:
            st.markdown(f'<div class="kpi-tile"><div class="kpi-num">{best_rec:.1f}%</div><div class="kpi-lbl">Top Sensitivity (Recall)</div></div>', unsafe_allow_html=True)
        with k4:
            st.markdown(f'<div class="kpi-tile"><div class="kpi-num">{best_auc:.4f}</div><div class="kpi-lbl">Top ROC-AUC (SVM)</div></div>', unsafe_allow_html=True)

        st.markdown("<div style='height:0.8rem;'></div>", unsafe_allow_html=True)
        view_tab1, view_tab2 = st.tabs(["Held-Out Test Split (N=114)", "5-Fold Cross-Validation"])

        col_map = {
            "model": "Model",
            "accuracy": "Accuracy",
            "precision": "Precision",
            "recall_sensitivity": "Sensitivity (Recall)",
            "specificity": "Specificity",
            "f1_score": "F1-Score",
            "roc_auc": "ROC-AUC",
        }

        with view_tab1:
            cols_keep = [c for c in col_map if c in DF_HOLDOUT_METRICS.columns]
            df_fmt = DF_HOLDOUT_METRICS[cols_keep].rename(columns=col_map).copy()
            for pct_col in ["Accuracy", "Precision", "Sensitivity (Recall)", "Specificity", "F1-Score"]:
                if pct_col in df_fmt.columns:
                    df_fmt[pct_col] = df_fmt[pct_col].apply(lambda x: f"{x * 100:.2f}%")
            if "ROC-AUC" in df_fmt.columns:
                df_fmt["ROC-AUC"] = df_fmt["ROC-AUC"].apply(lambda x: f"{x:.4f}")
            st.dataframe(df_fmt, width="stretch", hide_index=True)

            metric_selected = st.selectbox(
                "Choose metric to visualize:",
                ["accuracy", "precision", "recall_sensitivity", "specificity", "f1_score", "roc_auc"],
                format_func=lambda m: col_map.get(m, m),
                key="benchmark_metric_select",
            )
            fig_bench = px.bar(
                DF_HOLDOUT_METRICS.sort_values(metric_selected, ascending=False),
                x="model",
                y=metric_selected,
                color="model",
                text=DF_HOLDOUT_METRICS.sort_values(metric_selected, ascending=False)[metric_selected].apply(
                    lambda v: f"{v * 100:.1f}%" if metric_selected != "roc_auc" else f"{v:.4f}"
                ),
                color_discrete_sequence=["#275a75", "#487996", "#6096b4", "#059669", "#d97706", "#e11d48"],
                title=f"Held-Out {col_map.get(metric_selected, metric_selected)} Across All 6 Models",
            )
            fig_bench.update_layout(
                height=360,
                margin=dict(l=20, r=20, t=44, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                yaxis=dict(showgrid=True, gridcolor="#e2e8f0", range=[0, 1.1]),
                xaxis=dict(title=""),
                showlegend=False,
                font=dict(family="Plus Jakarta Sans"),
            )
            st.plotly_chart(fig_bench, width="stretch")

        with view_tab2:
            if DF_CV_METRICS is not None:
                cv_fmt = pd.DataFrame({
                    "Model": DF_CV_METRICS["model"],
                    "Accuracy": DF_CV_METRICS.apply(lambda r: f"{r['accuracy_mean']*100:.2f}% ± {r['accuracy_std']*100:.1f}%", axis=1),
                    "Precision": DF_CV_METRICS.apply(lambda r: f"{r['precision_mean']*100:.2f}% ± {r['precision_std']*100:.1f}%", axis=1),
                    "Recall": DF_CV_METRICS.apply(lambda r: f"{r['recall_mean']*100:.2f}% ± {r['recall_std']*100:.1f}%", axis=1),
                    "F1-Score": DF_CV_METRICS.apply(lambda r: f"{r['f1_mean']*100:.2f}% ± {r['f1_std']*100:.1f}%", axis=1),
                    "ROC-AUC": DF_CV_METRICS.apply(lambda r: f"{r['roc_auc_mean']:.4f} ± {r['roc_auc_std']:.4f}", axis=1),
                })
                st.dataframe(cv_fmt, width="stretch", hide_index=True)

                fig_cv = px.bar(
                    DF_CV_METRICS.sort_values("roc_auc_mean", ascending=False),
                    x="model",
                    y="roc_auc_mean",
                    error_y="roc_auc_std",
                    color="model",
                    title="Grouped 5-Fold CV ROC-AUC (Mean ± Std)",
                    color_discrete_sequence=["#275a75", "#487996", "#6096b4", "#059669", "#d97706", "#e11d48"],
                )
                fig_cv.update_layout(
                    height=340,
                    margin=dict(l=20, r=20, t=44, b=20),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    yaxis=dict(showgrid=True, gridcolor="#e2e8f0", range=[0.75, 1.04]),
                    xaxis=dict(title=""),
                    showlegend=False,
                    font=dict(family="Plus Jakarta Sans"),
                )
                st.plotly_chart(fig_cv, width="stretch")
            else:
                st.info("Cross-validation summary file not found.")

        st.markdown("#### 🖼️ Training & Evaluation Figures")
        if GRAPHS_DIR and GRAPHS_DIR.is_dir():
            g_c1, g_c2 = st.columns(2)
            loss_img = next(GRAPHS_DIR.glob("*ann_training_loss*.png"), None)
            roc_img = next(GRAPHS_DIR.glob("*roc_curve_comparison*.png"), None)
            feat_img = next(GRAPHS_DIR.glob("*permutation_feature_importance*.png"), None)
            cm_ann = next(GRAPHS_DIR.glob("*confusion_matrix_ann*.png"), None)
            with g_c1:
                if loss_img and loss_img.is_file():
                    st.image(str(loss_img), caption="ANN Training Loss Curve", width="stretch")
                if roc_img and roc_img.is_file():
                    st.image(str(roc_img), caption="ROC Curve Comparison (All 6 Models)", width="stretch")
            with g_c2:
                if feat_img and feat_img.is_file():
                    st.image(str(feat_img), caption="Permutation Feature Importance (ANN)", width="stretch")
                if cm_ann and cm_ann.is_file():
                    st.image(str(cm_ann), caption="Confusion Matrix — ANN", width="stretch")

        st.markdown("---")
        st.button(
            "⬅️ Back to Home & Screening",
            on_click=nav_to,
            args=("🏠 Home & Screening",),
            type="primary",
        )


# -----------------------------------------------------------------------------
# 8. PAGE 3: BATCH PATIENT SCREENING (REAL FEATURES + CSV VALIDATION)
# -----------------------------------------------------------------------------
elif current_page == "📁 Batch Screening":
    with st.container(key="batch_card"):
        st.markdown("### 📁 Batch Patient Screening & Registry Evaluation")
        st.markdown(
            "Upload a CSV file with patient symptoms to screen everyone at once, load a real sample cohort "
            "from the dataset, or inspect the saved held-out test split predictions."
        )

        # Controls Row
        b_ctrl1, b_ctrl2, b_ctrl3 = st.columns([2.2, 2.5, 1.3], vertical_alignment="bottom")
        model_names = list(ALL_MODELS.keys()) or ["Neural Network (ANN / MLP)"]
        with b_ctrl1:
            batch_model_name = st.selectbox(
                "Classifier for live CSV screening",
                model_names,
                index=model_names.index(st.session_state["active_model"])
                if st.session_state["active_model"] in model_names else 0,
                key="batch_model_select",
            )
        with b_ctrl2:
            up_csv = st.file_uploader(
                "Upload patient CSV",
                type=["csv"],
                help="Needs Age, Gender, and the 14 symptom columns (Yes/No).",
            )
        with b_ctrl3:
            sample_template_df = pd.DataFrame([
                {
                    "Age": 52, "Gender": "Male", "Polyuria": "Yes", "Polydipsia": "Yes",
                    "sudden weight loss": "Yes", "weakness": "Yes", "Polyphagia": "Yes",
                    "Genital thrush": "No", "visual blurring": "Yes", "Itching": "No",
                    "Irritability": "Yes", "delayed healing": "Yes", "partial paresis": "Yes",
                    "muscle stiffness": "No", "Alopecia": "No", "Obesity": "Yes",
                },
                {
                    "Age": 29, "Gender": "Female", "Polyuria": "No", "Polydipsia": "No",
                    "sudden weight loss": "No", "weakness": "No", "Polyphagia": "No",
                    "Genital thrush": "No", "visual blurring": "No", "Itching": "No",
                    "Irritability": "No", "delayed healing": "No", "partial paresis": "No",
                    "muscle stiffness": "No", "Alopecia": "No", "Obesity": "No",
                },
            ])
            st.download_button(
                "📄 CSV Template",
                data=sample_template_df.to_csv(index=False),
                file_name="neurodiab_batch_template.csv",
                mime="text/csv",
                width="stretch",
            )

        q1, q2, q3, q4 = st.columns(4)
        with q1:
            st.button("🧪 Load Sample Cohort (N=100)", on_click=load_batch_sample, width="stretch")
        with q2:
            st.button("📚 Load Full Dataset (N=520)", on_click=load_batch_full, width="stretch")
        with q3:
            st.button("📊 Saved Hold-Out Results (N=114)", on_click=load_batch_holdout, width="stretch")
        with q4:
            st.button("🗑️ Clear Batch View", on_click=clear_batch_data, width="stretch")

        # Handle uploaded CSV directly
        active_mode = st.session_state.get("batch_mode")
        active_df = st.session_state.get("batch_df")
        active_label = st.session_state.get("batch_label")

        if up_csv is not None:
            try:
                active_df = pd.read_csv(up_csv)
                active_mode = "live"
                active_label = f"Uploaded file: {up_csv.name} ({len(active_df)} rows)"
            except Exception as exc:
                st.error(f"Could not read uploaded CSV: {exc}")
                active_df = None

        if active_df is not None and not active_df.empty:
            st.markdown("---")
            st.markdown(f"#### Results — {active_label}")

            if active_mode == "live":
                if batch_model_name not in ALL_MODELS:
                    st.error("No trained models loaded.")
                else:
                    scored_df, missing_cols = run_batch_predictions(ALL_MODELS[batch_model_name], active_df)
                    if missing_cols:
                        st.error(
                            "Your CSV is missing required columns: "
                            + ", ".join(f"`{c}`" for c in missing_cols)
                            + ". Download the **CSV Template** above to see the expected format."
                        )
                    else:
                        pos_n = int((scored_df["AI_Risk_Class"] == "Positive (Elevated Risk)").sum())
                        neg_n = len(scored_df) - pos_n
                        pos_pct = pos_n / len(scored_df) * 100.0

                        # If ground-truth class exists, show live accuracy too
                        gt_col = next((c for c in scored_df.columns if c.strip().lower() == "class"), None)
                        if gt_col:
                            actual_pos = scored_df[gt_col].apply(is_positive)
                            pred_pos = scored_df["AI_Risk_Class"] == "Positive (Elevated Risk)"
                            match_acc = (actual_pos == pred_pos).mean() * 100.0
                            k1, k2, k3, k4 = st.columns(4)
                            k4.markdown(f'<div class="kpi-tile"><div class="kpi-num" style="color:#275a75;">{match_acc:.1f}%</div><div class="kpi-lbl">Match vs Label</div></div>', unsafe_allow_html=True)
                        else:
                            k1, k2, k3 = st.columns(3)

                        k1.markdown(f'<div class="kpi-tile"><div class="kpi-num">{len(scored_df)}</div><div class="kpi-lbl">Total Screened</div></div>', unsafe_allow_html=True)
                        k2.markdown(f'<div class="kpi-tile"><div class="kpi-num" style="color:#e11d48;">{pos_n} ({pos_pct:.1f}%)</div><div class="kpi-lbl">Elevated Risk</div></div>', unsafe_allow_html=True)
                        k3.markdown(f'<div class="kpi-tile"><div class="kpi-num" style="color:#059669;">{neg_n} ({100-pos_pct:.1f}%)</div><div class="kpi-lbl">Low / Normal</div></div>', unsafe_allow_html=True)

                        st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
                        c_v1, c_v2 = st.columns(2)
                        with c_v1:
                            pie = px.pie(
                                names=["Elevated Risk", "Low / Normal"],
                                values=[pos_n, neg_n],
                                title=f"Risk Breakdown ({batch_model_name})",
                                color=["Elevated Risk", "Low / Normal"],
                                color_discrete_map={"Elevated Risk": "#e11d48", "Low / Normal": "#059669"},
                                hole=0.46,
                            )
                            pie.update_layout(height=290, margin=dict(l=10, r=10, t=40, b=10), paper_bgcolor="rgba(0,0,0,0)")
                            st.plotly_chart(pie, width="stretch")

                        with c_v2:
                            age_col = next((c for c in scored_df.columns if c.strip().lower() == "age"), None)
                            if age_col:
                                hist = px.histogram(
                                    scored_df,
                                    x=age_col,
                                    color="AI_Risk_Class",
                                    title="Age Distribution by Predicted Risk",
                                    color_discrete_map={"Positive (Elevated Risk)": "#e11d48", "Negative (Normal)": "#059669"},
                                    barmode="overlay",
                                    opacity=0.72,
                                )
                                hist.update_layout(height=290, margin=dict(l=10, r=10, t=40, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
                                st.plotly_chart(hist, width="stretch")

                        st.download_button(
                            "📥 Download Scored Records (.csv)",
                            data=scored_df.to_csv(index=False),
                            file_name=f"neurodiab_batch_scored_{int(time.time())}.csv",
                            mime="text/csv",
                        )
                        st.dataframe(scored_df.head(100), width="stretch", hide_index=True)

            elif active_mode == "holdout":
                pred_cols = [c for c in active_df.columns if c.startswith("pred_")]
                chosen_pred = st.selectbox(
                    "Inspect saved held-out predictions for model:",
                    pred_cols,
                    format_func=lambda c: c.replace("pred_", ""),
                    key="holdout_model_pick",
                )
                model_key = chosen_pred.replace("pred_", "")
                score_col = f"score_{model_key}"
                y_true = active_df["actual"].apply(is_positive)
                y_pred = active_df[chosen_pred].apply(is_positive)

                tp = int((y_true & y_pred).sum())
                tn = int((~y_true & ~y_pred).sum())
                fp = int((~y_true & y_pred).sum())
                fn = int((y_true & ~y_pred).sum())
                acc = (tp + tn) / len(active_df) * 100
                rec = tp / max(tp + fn, 1) * 100
                spec = tn / max(tn + fp, 1) * 100

                k1, k2, k3, k4 = st.columns(4)
                k1.markdown(f'<div class="kpi-tile"><div class="kpi-num">{acc:.1f}%</div><div class="kpi-lbl">Hold-Out Accuracy</div></div>', unsafe_allow_html=True)
                k2.markdown(f'<div class="kpi-tile"><div class="kpi-num" style="color:#059669;">{rec:.1f}%</div><div class="kpi-lbl">Sensitivity (Recall)</div></div>', unsafe_allow_html=True)
                k3.markdown(f'<div class="kpi-tile"><div class="kpi-num" style="color:#275a75;">{spec:.1f}%</div><div class="kpi-lbl">Specificity</div></div>', unsafe_allow_html=True)
                k4.markdown(f'<div class="kpi-tile"><div class="kpi-num" style="color:#e11d48;">{fn}</div><div class="kpi-lbl">False Negatives</div></div>', unsafe_allow_html=True)

                if score_col in active_df.columns:
                    df_plot = active_df.copy()
                    df_plot["Actual Label"] = np.where(y_true, "Positive", "Negative")
                    fig_dist = px.histogram(
                        df_plot,
                        x=score_col,
                        color="Actual Label",
                        nbins=20,
                        title=f"Predicted Probability Distribution — {model_key} (N={len(active_df)})",
                        color_discrete_map={"Positive": "#e11d48", "Negative": "#059669"},
                        barmode="overlay",
                        opacity=0.72,
                    )
                    fig_dist.update_layout(height=300, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
                    st.plotly_chart(fig_dist, width="stretch")

                st.dataframe(active_df, width="stretch", hide_index=True)

        st.markdown("---")
        st.button(
            "⬅️ Back to Home & Screening",
            on_click=nav_to,
            args=("🏠 Home & Screening",),
            type="primary",
        )


# -----------------------------------------------------------------------------
# 9. PAGE 4: BOOK DOCTOR CONSULTATION
# -----------------------------------------------------------------------------
elif current_page == "📅 Book Consultation":
    st.markdown(
        """
        <div style="margin-bottom:0.8rem;">
            <h2 style="font-weight:800; color:#16384c; margin-bottom:0.2rem;">📅 Schedule a Specialist Consultation</h2>
            <p style="color:#5a6f82; margin:0;">Book an in-clinic or virtual follow-up to review your screening summary and plan confirmatory blood tests.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    book_col1, book_col2 = st.columns([7, 4.5], gap="large")

    with book_col1:
        with st.container(key="booking_form_card"):
            st.markdown("#### Patient & Appointment Details")
            app_name = st.text_input("Patient Full Name", value="", placeholder="e.g. Priya Sharma")
            app_contact = st.text_input("Phone Number or Email", value="", placeholder="e.g. +91 98765 43210 or name@example.com")

            a1, a2 = st.columns(2)
            with a1:
                specialist_key = st.selectbox("Select Specialist", list(SPECIALISTS.keys()), key="consult_specialist_pick")
            with a2:
                consult_type = st.selectbox("Consultation Mode", ["In-Clinic Visit", "Video Telehealth Consultation"])

            d1, d2 = st.columns(2)
            with d1:
                app_date = st.date_input("Preferred Date", value=datetime.date.today() + datetime.timedelta(days=1), min_value=datetime.date.today())
            with d2:
                app_time = st.selectbox(
                    "Preferred Time Slot",
                    ["09:00 AM – 10:00 AM", "11:30 AM – 12:30 PM", "02:00 PM – 03:00 PM", "04:30 PM – 05:30 PM"],
                )

            include_summary = st.checkbox(
                "Attach my current NeuroDiab symptom screening summary",
                value=True,
            )

            notes = st.text_area("Additional Notes (Optional)", placeholder="Mention any recent lab values (FPG/HbA1c), medications, or family history.")

            if st.button("✅ Confirm Consultation Request", type="primary", width="stretch", key="confirm_booking_btn"):
                if not app_name.strip() or not app_contact.strip():
                    st.warning("Please enter both your name and a phone number or email before submitting.")
                else:
                    st.session_state["latest_booking"] = {
                        "name": app_name.strip(),
                        "contact": app_contact.strip(),
                        "specialist": SPECIALISTS[specialist_key]["name"],
                        "mode": consult_type,
                        "date": str(app_date),
                        "time": app_time,
                        "attached": include_summary,
                        "notes": notes.strip(),
                    }

            if st.session_state.get("latest_booking"):
                b = st.session_state["latest_booking"]
                st.success(
                    f"**Consultation request saved (demo mode)** for **{b['name']}** with **{b['specialist']}** "
                    f"on **{b['date']}** ({b['time']}, {b['mode']})."
                )
                if b["attached"] and st.session_state["active_model"] in ALL_MODELS:
                    cur_pat = {
                        "Age": int(st.session_state["Age"]),
                        "Gender": st.session_state["Gender"],
                        **{f: st.session_state[f] for f in ALL_SYMPTOMS},
                    }
                    is_pos, prob = run_single_patient(ALL_MODELS[st.session_state["active_model"]], cur_pat)
                    txt = build_summary_text(cur_pat, st.session_state["active_model"], is_pos, float(prob * 100))
                    st.download_button(
                        "📥 Download Attached Screening Summary (.txt)",
                        data=txt,
                        file_name=f"neurodiab_booking_{b['name'].replace(' ', '_').lower()}.txt",
                        mime="text/plain",
                    )

    with book_col2:
        chosen_spec = SPECIALISTS[st.session_state.get("consult_specialist_pick", list(SPECIALISTS.keys())[0])]
        with st.container(key="hero_right_card"):
            render_doctor_card(chosen_spec)

    st.markdown("---")
    st.button(
        "⬅️ Back to Home & Screening",
        on_click=nav_to,
        args=("🏠 Home & Screening",),
        type="primary",
    )


# -----------------------------------------------------------------------------
# 10. Clean Medical Footer
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div style="font-size: 0.82rem; color: #64748b; text-align: center; padding: 1.4rem 0 0.4rem; border-top: 1px solid #dbe6ee; margin-top: 2rem; line-height: 1.65;">
        <b>NeuroDiab Specialist AI Diagnostics</b> • Early Diabetes Risk Prediction System<br>
        <i>Preliminary screening prototype only — always confirm with a qualified doctor and laboratory blood tests (FPG / HbA1c).</i>
    </div>
    """,
    unsafe_allow_html=True,
)
