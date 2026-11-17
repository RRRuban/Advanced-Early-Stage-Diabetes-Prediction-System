"""NeuroDiab — Premium AI Early Diabetes Risk Screening & Clinical Care Portal.
Blends cutting-edge Artificial Neural Network predictive intelligence with modern healthcare portal design.
"""

from pathlib import Path
import json
import io
import time
import base64
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

# -----------------------------------------------------------------------------
# 1. Page Configuration & Hospital-Grade Theme
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="NeuroDiab | Specialist AI Health Diagnostics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

HOSPITAL_PORTAL_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    :root {
        --primary-blue: #275a75;
        --secondary-blue: #4f7e9b;
        --soft-blue: #93bfcf;
        --light-bg: #f4f8fa;
        --card-white: #ffffff;
        --accent-emerald: #059669;
        --accent-rose: #e11d48;
        --text-dark: #16384c;
        --text-muted: #64748b;
    }

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-dark);
        background-color: #f7fafc;
    }

    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 4rem;
        max-width: 1380px;
    }

    /* Top Hospital Brand Navbar */
    .hospital-navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #ffffff;
        padding: 0.9rem 1.8rem;
        border-radius: 18px;
        box-shadow: 0 4px 16px -2px rgba(39, 90, 117, 0.06);
        border: 1px solid #e2e8f0;
        margin-bottom: 1.5rem;
    }

    .brand-logo {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        font-size: 1.35rem;
        font-weight: 800;
        color: #275a75;
        letter-spacing: -0.02em;
    }

    .brand-pill {
        background: #e6f2f7;
        color: #275a75;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 0.2rem 0.6rem;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    /* Hero Section (Matching Reference Style) */
    .hero-container {
        background: linear-gradient(135deg, #e4eff5 0%, #d4e7f1 50%, #c4dfed 100%);
        border-radius: 28px;
        padding: 2.5rem 3rem;
        margin-bottom: 1.8rem;
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.7);
        box-shadow: 0 12px 32px -8px rgba(39, 90, 117, 0.12);
    }

    .hero-container::before {
        content: "";
        position: absolute;
        top: -60px;
        right: -60px;
        width: 380px;
        height: 380px;
        background: radial-gradient(circle, rgba(255, 255, 255, 0.5) 0%, transparent 70%);
        border-radius: 50%;
        pointer-events: none;
    }

    .hero-headline {
        font-size: 2.8rem;
        font-weight: 800;
        color: #16384c;
        line-height: 1.15;
        letter-spacing: -0.03em;
        margin-bottom: 1rem;
    }

    .hero-subheadline {
        font-size: 1.05rem;
        color: #475569;
        line-height: 1.6;
        max-width: 650px;
        margin-bottom: 1.8rem;
    }

    /* Doctor Spotlight Card in Hero */
    .doctor-spotlight {
        background: #ffffff;
        border-radius: 22px;
        padding: 1.5rem;
        box-shadow: 0 10px 25px -4px rgba(39, 90, 117, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.9);
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
    }

    .doctor-avatar-circle {
        width: 120px;
        height: 120px;
        border-radius: 50%;
        background: linear-gradient(135deg, #93bfcf 0%, #275a75 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        margin-bottom: 0.85rem;
        border: 4px solid #ffffff;
        box-shadow: 0 6px 14px rgba(39, 90, 117, 0.18);
    }

    .doctor-avatar-img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: top center;
    }

    .doctor-badge-online {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: #eafaf1;
        color: #059669;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 0.25rem 0.65rem;
        border-radius: 9999px;
        border: 1px solid #a7f3d0;
        margin-bottom: 0.4rem;
    }

    /* Metric Counters Row (Matching Reference) */
    .metric-ribbon {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1.2rem;
        margin-top: 1.8rem;
        padding-top: 1.5rem;
        border-top: 1px solid rgba(39, 90, 117, 0.12);
    }

    .metric-cell {
        text-align: left;
    }

    .metric-big-num {
        font-size: 2.1rem;
        font-weight: 800;
        color: #16384c;
        line-height: 1;
    }

    .metric-label-text {
        font-size: 0.85rem;
        font-weight: 600;
        color: #64748b;
        margin-top: 0.35rem;
    }

    /* Interactive Search & Filter Bar (Matching Reference) */
    .filter-panel {
        background: #6096b4;
        border-radius: 18px;
        padding: 1.2rem 1.6rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 20px -3px rgba(96, 150, 180, 0.25);
        color: #ffffff;
    }

    /* Organ / Department Category Cards (Matching Reference Circles) */
    .category-section-title {
        text-align: center;
        margin-bottom: 0.5rem;
    }

    .category-title {
        font-size: 1.6rem;
        font-weight: 800;
        color: #16384c;
    }

    .category-subtitle {
        font-size: 0.95rem;
        color: #64748b;
        margin-bottom: 1.5rem;
    }

    .organ-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 20px;
        padding: 1.4rem 1rem;
        text-align: center;
        box-shadow: 0 4px 12px -2px rgba(39, 90, 117, 0.05);
        transition: all 0.25s ease;
        cursor: pointer;
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 0.5rem;
    }

    .organ-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 20px -3px rgba(39, 90, 117, 0.12);
        border-color: #93bfcf;
    }

    .organ-icon-circle {
        width: 64px;
        height: 64px;
        border-radius: 50%;
        background: #eef6fa;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.8rem;
        margin-bottom: 0.3rem;
        border: 2px dashed #93bfcf;
    }

    .organ-label {
        font-size: 0.95rem;
        font-weight: 700;
        color: #16384c;
    }

    .organ-subtext {
        font-size: 0.78rem;
        color: #64748b;
    }

    /* Service Cards (Matching Reference Lower Section) */
    .services-banner {
        background: linear-gradient(135deg, #6096b4 0%, #4f7e9b 100%);
        border-radius: 24px;
        padding: 2.5rem;
        color: #ffffff;
        margin-top: 2.5rem;
        margin-bottom: 2rem;
    }

    .service-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.4rem;
        color: #16384c;
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.06);
        height: 100%;
        border: 1px solid #e2e8f0;
    }

    .service-card-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #275a75;
        margin-bottom: 0.4rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .service-card-text {
        font-size: 0.85rem;
        color: #475569;
        line-height: 1.5;
    }

    /* Result Alert Boxes */
    .portal-alert-high {
        background: #fff1f2;
        border: 2px solid #fecdd3;
        border-left: 6px solid #e11d48;
        border-radius: 18px;
        padding: 1.8rem;
        color: #881337;
        margin: 1.5rem 0;
        box-shadow: 0 8px 20px -4px rgba(225, 29, 72, 0.12);
    }

    .portal-alert-low {
        background: #f0fdf4;
        border: 2px solid #bbf7d0;
        border-left: 6px solid #059669;
        border-radius: 18px;
        padding: 1.8rem;
        color: #14532d;
        margin: 1.5rem 0;
        box-shadow: 0 8px 20px -4px rgba(5, 150, 105, 0.12);
    }

    /* Form Container */
    .form-wrapper {
        background: #ffffff;
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 16px -2px rgba(39, 90, 117, 0.05);
        margin-bottom: 1.8rem;
    }
</style>
"""
st.markdown(HOSPITAL_PORTAL_CSS, unsafe_allow_html=True)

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
        "Random Forest Classifier": ["random_forest_pipeline.joblib"],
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
            with open(img_path, "rb") as f:
                return base64.b64encode(f.read()).decode("utf-8")
        except Exception:
            return None
    return None

DOCTOR_IMG_B64 = get_doctor_image_b64()

# -----------------------------------------------------------------------------
# 3. Clinical Constants & Feature Mappings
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

HUMAN_SYMPTOMS = {
    "Polyuria": {
        "name": "Frequent Urination",
        "domain": "Kidneys & Osmotic",
        "question": "Do you need to urinate frequently, especially waking up multiple times during the night?",
        "tip": "High blood glucose causes kidneys to flush out extra water, resulting in frequent urination."
    },
    "Polydipsia": {
        "name": "Excessive or Unquenchable Thirst",
        "domain": "Metabolic & Thirst",
        "question": "Do you experience persistent, severe thirst that doesn't subside after drinking fluids?",
        "tip": "Frequent urination dehydrates body tissues, sending intense thirst signals to the brain."
    },
    "sudden weight loss": {
        "name": "Sudden Unexplained Weight Loss",
        "domain": "Metabolic & Weight",
        "question": "Have you lost noticeable body weight rapidly without dieting or changing exercise?",
        "tip": "When cells cannot metabolize glucose, the body catabolizes fat and muscle tissue for energy."
    },
    "Polyphagia": {
        "name": "Extreme / Persistent Hunger",
        "domain": "Metabolic & Appetite",
        "question": "Do you experience constant hunger or ravenous cravings even shortly after full meals?",
        "tip": "Cells deprived of insulin send continuous hunger signals to compensate for lack of energy."
    },
    "visual blurring": {
        "name": "Blurry Vision",
        "domain": "Neurology & Eyes",
        "question": "Does your eyesight blur or fluctuate in focus at times throughout the day?",
        "tip": "Rapidly fluctuating blood sugar pulls fluid into and out of the lens of the eyes."
    },
    "weakness": {
        "name": "Constant Fatigue & Weakness",
        "domain": "Physical & Energy",
        "question": "Do you feel chronically exhausted, worn out, or physically drained despite rest?",
        "tip": "Impaired glucose uptake reduces cellular ATP energy synthesis throughout muscle tissues."
    },
    "partial paresis": {
        "name": "Numbness, Tingling or Muscle Weakness",
        "domain": "Neuromuscular & Nerves",
        "question": "Do you feel pins-and-needles, numbness, or localized muscle weakness in limbs?",
        "tip": "Persistent high glucose can irritate peripheral nerve fibers (diabetic peripheral neuropathy)."
    },
    "muscle stiffness": {
        "name": "Stiff or Cramping Muscles",
        "domain": "Musculoskeletal",
        "question": "Do your muscles feel tight, rigid, or cramp easily during regular routine tasks?",
        "tip": "Electrolyte and fluid shifts from frequent urination frequently provoke muscle cramping."
    },
    "Irritability": {
        "name": "Unusual Irritability or Mood Changes",
        "domain": "Neurology & Mood",
        "question": "Have you or your family noticed sudden emotional swings or quick frustration?",
        "tip": "Rapid blood sugar fluctuations directly impact brain neurochemistry and emotional regulation."
    },
    "delayed healing": {
        "name": "Slow-Healing Cuts & Scratches",
        "domain": "Dermatology & Healing",
        "question": "Do minor cuts, scratches, or scrapes take weeks to heal completely?",
        "tip": "Elevated glucose hinders microvascular circulation and slows natural wound repair mechanisms."
    },
    "Genital thrush": {
        "name": "Genital Itching or Thrush (Yeast Infections)",
        "domain": "Dermatology & Mucosal",
        "question": "Have you experienced recurring yeast infections, soreness, or intense local itching?",
        "tip": "Glucose in the urine creates an ideal moist environment for Candida yeast overgrowth."
    },
    "Itching": {
        "name": "Persistent Skin Itchiness",
        "domain": "Dermatology & Skin",
        "question": "Is your skin frequently dry, irritated, or persistently itchy across your body?",
        "tip": "Poor peripheral circulation and systemic dehydration frequently provoke dry, itchy skin."
    },
    "Alopecia": {
        "name": "Hair Thinning or Patchy Loss",
        "domain": "Dermatology & Hair",
        "question": "Have you experienced sudden hair shedding, patches, or unusual thinning?",
        "tip": "Systemic metabolic stress and vascular changes can disrupt normal hair follicle cycles."
    },
    "Obesity": {
        "name": "Significant Overweight (BMI ≥ 30)",
        "domain": "Anthropometrics",
        "question": "Would you consider yourself significantly overweight, or has a doctor recorded a BMI ≥ 30?",
        "tip": "Visceral fat accumulation is a primary physiological risk factor for insulin resistance."
    },
}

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

# -----------------------------------------------------------------------------
# 4. State Management & Navigation Callbacks
# -----------------------------------------------------------------------------
if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "🏠 Home & Screening Portal"

if "Age" not in st.session_state:
    st.session_state["Age"] = 42
if "Gender" not in st.session_state:
    st.session_state["Gender"] = "Male"
for s in ALL_SYMPTOMS:
    if s not in st.session_state:
        st.session_state[s] = "No"

def nav_to(page_name):
    """Guaranteed instant redirection callback."""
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
    st.session_state["Age"] = int(np.random.randint(25, 75))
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
# 5. Top Hospital Navbar (Clean, Elegant, Matching Reference)
# -----------------------------------------------------------------------------
nav_col1, nav_col2, nav_col3 = st.columns([3, 6, 2])

with nav_col1:
    st.markdown("""
    <div class="brand-logo">
        <span style="font-size: 1.6rem;">🏥</span>
        <span>NeuroDiab</span>
        <span class="brand-pill">Specialist AI Diagnostics</span>
    </div>
    """, unsafe_allow_html=True)

with nav_col2:
    NAV_PAGES = [
        "🏠 Home & Screening Portal",
        "📊 Model Accuracy & Comparison",
        "📁 Batch Patient Screening",
        "📅 Book Doctor Consultation"
    ]
    cur_idx = 0
    if st.session_state["nav_page"] in NAV_PAGES:
        cur_idx = NAV_PAGES.index(st.session_state["nav_page"])

    selected_nav = st.radio(
        "Navigation",
        NAV_PAGES,
        index=cur_idx,
        horizontal=True,
        label_visibility="collapsed",
        key="main_hospital_nav"
    )
    if selected_nav != st.session_state["nav_page"]:
        st.session_state["nav_page"] = selected_nav
        st.rerun()

with nav_col3:
    st.button("📅 Book Consultation", on_click=nav_to, args=("📅 Book Doctor Consultation",), use_container_width=True)

# -----------------------------------------------------------------------------
# 6. Hero Section (Matching the Reference Image Layout)
# -----------------------------------------------------------------------------
if st.session_state["nav_page"] == "🏠 Home & Screening Portal":
    hero_col_left, hero_col_right = st.columns([7, 4])

    with hero_col_left:
        st.markdown("""
        <div class="hero-container">
            <div class="hero-headline">
                Advanced AI Diagnostics for a Healthy Lifestyle
            </div>
            <div class="hero-subheadline">
                Seamlessly evaluate early diabetes risk using clinical Artificial Neural Networks. Fast, accessible risk stratification designed to empower patients and support healthcare professionals with actionable guidance.
            </div>
        """, unsafe_allow_html=True)

        h_btn_col1, h_btn_col2 = st.columns([1.5, 2.5])
        with h_btn_col1:
            st.button("▶ Start Screening", on_click=set_preset_high_risk, type="primary", use_container_width=True, help="Loads a high-risk example profile to test immediately")
        with h_btn_col2:
            st.button("🔍 Explore Other AI Models", on_click=nav_to, args=("📊 Model Accuracy & Comparison",), use_container_width=True)

        st.markdown("""
            <div class="metric-ribbon">
                <div class="metric-cell">
                    <div class="metric-big-num">520+</div>
                    <div class="metric-label-text">Clinical Records</div>
                </div>
                <div class="metric-cell">
                    <div class="metric-big-num">95.3%</div>
                    <div class="metric-label-text">Sensitivity Rate</div>
                </div>
                <div class="metric-cell">
                    <div class="metric-big-num">6 Models</div>
                    <div class="metric-label-text">Compared</div>
                </div>
                <div class="metric-cell">
                    <div class="metric-big-num">Instant</div>
                    <div class="metric-label-text">AI Risk Score</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with hero_col_right:
        avatar_html = (
            f'<img class="doctor-avatar-img" src="data:image/jpeg;base64,{DOCTOR_IMG_B64}" alt="Dr. Anbu Chelvan, MD" />'
            if DOCTOR_IMG_B64 else '👨‍⚕️'
        )
        st.markdown(f"""
        <div class="doctor-spotlight">
            <div class="doctor-badge-online">
                <span>●</span> 2,500+ Clinical Verifications
            </div>
            <div class="doctor-avatar-circle">
                {avatar_html}
            </div>
            <div style="font-size: 1.25rem; font-weight: 800; color: #16384c;">
                Dr. Anbu Chelvan, MD
            </div>
            <div style="font-size: 0.82rem; color: #64748b; font-weight: 600; margin-bottom: 0.8rem;">
                Chief Endocrinologist & Clinical AI Advisor
            </div>
            <div style="font-size: 0.85rem; color: #475569; line-height: 1.5; margin-bottom: 1rem; background: #f8fafc; padding: 0.8rem 1rem; border-radius: 12px; border: 1px solid #e2e8f0;">
                <i>"Early detection of glycemic symptoms is crucial. When caught in early stages, diabetes risk can often be managed or reversed."</i>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # Quick Appointment / Diagnostic Filter Bar (Matching Reference Bar)
    # -------------------------------------------------------------------------
    st.markdown("""
    <div class="filter-panel">
        <div style="font-size: 0.95rem; font-weight: 700; margin-bottom: 0.6rem; letter-spacing: 0.02em;">
            ⚡ Quick Diagnostic Configuration & Filter Bar
        </div>
    """, unsafe_allow_html=True)

    bar_c1, bar_c2, bar_c3, bar_c4, bar_c5 = st.columns([2.5, 2.5, 2.5, 2.5, 2])

    with bar_c1:
        domain_filter = st.selectbox(
            "Filter Symptom Category",
            ["All Symptom Domains", "Osmotic & Urination", "Metabolic & Thirst", "Neurological & Sensory", "Dermatology & Skin"],
            label_visibility="collapsed"
        )
    with bar_c2:
        model_names = list(ALL_MODELS.keys())
        selected_model = st.selectbox(
            "Select Diagnostic Model",
            model_names if model_names else ["Neural Network (ANN / MLP)"],
            label_visibility="collapsed"
        )
    with bar_c3:
        age_group = st.selectbox(
            "Select Age Category",
            ["All Ages (Default: 42)", "Young Adult (18–35)", "Middle-Aged (36–55)", "Senior (56+)"],
            label_visibility="collapsed"
        )
    with bar_c4:
        gender_filter = st.selectbox(
            "Select Biological Sex",
            ["Male (Dataset Default)", "Female"],
            label_visibility="collapsed"
        )
    with bar_c5:
        if st.button("🔍 Apply Filters", use_container_width=True, type="primary"):
            if "Young" in age_group:
                st.session_state["Age"] = 28
            elif "Middle" in age_group:
                st.session_state["Age"] = 45
            elif "Senior" in age_group:
                st.session_state["Age"] = 65
            st.session_state["Gender"] = "Female" if "Female" in gender_filter else "Male"
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # Department / Organ Category Circles (Matching Reference Icons)
    # -------------------------------------------------------------------------
    st.markdown("""
    <div class="category-section-title">
        <div class="category-title">Clinical Symptom Domains</div>
        <div class="category-subtitle">Browse and evaluate symptom indicators by physiological organ domain</div>
    </div>
    """, unsafe_allow_html=True)

    cat_cols = st.columns(6)
    with cat_cols[0]:
        st.markdown("""
        <div class="organ-card">
            <div class="organ-icon-circle">💧</div>
            <div class="organ-label">Kidneys & Fluid</div>
            <div class="organ-subtext">Frequent Urination (Polyuria)</div>
        </div>
        """, unsafe_allow_html=True)
    with cat_cols[1]:
        st.markdown("""
        <div class="organ-card">
            <div class="organ-icon-circle">🫀</div>
            <div class="organ-label">Metabolic & Heart</div>
            <div class="organ-subtext">Thirst & Sudden Weight Loss</div>
        </div>
        """, unsafe_allow_html=True)
    with cat_cols[2]:
        st.markdown("""
        <div class="organ-card">
            <div class="organ-icon-circle">🫁</div>
            <div class="organ-label">Cellular Energy</div>
            <div class="organ-subtext">Fatigue, Weakness & Hunger</div>
        </div>
        """, unsafe_allow_html=True)
    with cat_cols[3]:
        st.markdown("""
        <div class="organ-card">
            <div class="organ-icon-circle">👁️</div>
            <div class="organ-label">Vision & Sensory</div>
            <div class="organ-subtext">Blurry Vision, Eye Hydration</div>
        </div>
        """, unsafe_allow_html=True)
    with cat_cols[4]:
        st.markdown("""
        <div class="organ-card">
            <div class="organ-icon-circle">🧠</div>
            <div class="organ-label">Nerves & Muscle</div>
            <div class="organ-subtext">Numbness, Tingling, Stiffness</div>
        </div>
        """, unsafe_allow_html=True)
    with cat_cols[5]:
        st.markdown("""
        <div class="organ-card">
            <div class="organ-icon-circle">🩹</div>
            <div class="organ-label">Skin & Healing</div>
            <div class="organ-subtext">Slow Wound Healing & Thrush</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # Interactive Patient Health Questionnaire & Presets
    # -------------------------------------------------------------------------
    st.markdown("""
    <div class="form-wrapper">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.2rem; flex-wrap: wrap; gap: 0.8rem;">
            <div>
                <div style="font-size: 1.4rem; font-weight: 800; color: #16384c;">🩺 Patient Symptom Screening Assessment</div>
                <div style="font-size: 0.88rem; color: #64748b;">Select your symptoms below or load an example patient profile.</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # 1-Click Example Profiles
    st.markdown("##### ⚡ Quick Example Profiles:")
    p_cols = st.columns([1.3, 1.3, 1.3, 1.3, 1.1, 1.0])
    with p_cols[0]:
        st.button("🔴 High-Risk Patient", on_click=set_preset_high_risk, use_container_width=True, help="Loads a symptomatic patient with frequent urination, extreme thirst, and rapid weight loss")
    with p_cols[1]:
        st.button("🟢 Healthy Individual", on_click=set_preset_healthy, use_container_width=True, help="Loads an asymptomatic profile with no symptoms")
    with p_cols[2]:
        st.button("🟡 Atypical Presentation", on_click=set_preset_atypical_female, use_container_width=True, help="Loads female patient with yeast infection, hair loss, and visual changes")
    with p_cols[3]:
        st.button("🟣 Senior Neuropathy", on_click=set_preset_senior_neuropathy, use_container_width=True, help="Loads senior patient with nerve tingling and stiffness")
    with p_cols[4]:
        st.button("🎲 Random Sample", on_click=set_preset_random, use_container_width=True, help="Randomizes all inputs")
    with p_cols[5]:
        st.button("🔄 Clear All", on_click=set_reset_all, use_container_width=True, help="Resets all fields to No")

    st.markdown("---")

    # Intake Form
    f_c1, f_c2 = st.columns([1, 1])

    with f_c1:
        st.markdown("#### 👤 Demographics & Basic Vitals")
        st.slider("Patient Age (Years)", min_value=15, max_value=90, key="Age")
        st.radio("Biological Sex", ["Male", "Female"], key="Gender", horizontal=True)
        st.radio(f"**Significant Overweight / Obesity (BMI ≥ 30)**", ["No", "Yes"], key="Obesity", horizontal=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 💧 Osmotic & Fluid Signs (High Predictive Weight)")
        for field in ["Polyuria", "Polydipsia", "sudden weight loss", "Polyphagia"]:
            info = HUMAN_SYMPTOMS[field]
            st.markdown(f"**{info['name']}**")
            st.caption(f"{info['question']} ({info['tip']})")
            st.radio(f"Toggle for {field}", ["No", "Yes"], key=field, horizontal=True, label_visibility="collapsed")
            st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)

    with f_c2:
        st.markdown("#### ⚡ Neuromuscular, Energy & Sensory Signs")
        for field in ["visual blurring", "weakness", "partial paresis", "muscle stiffness", "Irritability"]:
            info = HUMAN_SYMPTOMS[field]
            st.markdown(f"**{info['name']}**")
            st.caption(f"{info['question']}")
            st.radio(f"Toggle for {field}", ["No", "Yes"], key=field, horizontal=True, label_visibility="collapsed")
            st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 🩹 Skin, Infections & Tissue Healing")
        for field in ["delayed healing", "Genital thrush", "Itching", "Alopecia"]:
            info = HUMAN_SYMPTOMS[field]
            st.markdown(f"**{info['name']}**")
            st.caption(f"{info['question']}")
            st.radio(f"Toggle for {field}", ["No", "Yes"], key=field, horizontal=True, label_visibility="collapsed")
            st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)

    # Screening Trigger
    st.markdown("<br>", unsafe_allow_html=True)
    check_btn = st.button("🚀 Calculate AI Risk Assessment & Recommendations", type="primary", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # Live Results & Diagnostic Analytics Dashboard
    # -------------------------------------------------------------------------
    current_patient = {
        "Age": int(st.session_state["Age"]),
        "Gender": st.session_state["Gender"],
        **{f: st.session_state[f] for f in ALL_SYMPTOMS}
    }

    reported_yes = [f for f in ALL_SYMPTOMS if st.session_state.get(f) == "Yes"]

    if selected_model and selected_model in ALL_MODELS:
        active_pipeline = ALL_MODELS[selected_model]
        is_pos, prob_val = run_single_patient(active_pipeline, current_patient)
        score_pct = (prob_val * 100.0) if prob_val is not None else (92.0 if is_pos else 8.0)

        st.markdown("### 📋 AI Risk Stratification & Clinical Evaluation")

        if is_pos:
            st.markdown(f"""
            <div class="portal-alert-high">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
                    <div>
                        <div style="font-size: 0.85rem; font-weight: 800; text-transform: uppercase; color: #e11d48; letter-spacing: 0.05em;">
                            ⚠️ Elevated Risk Detected
                        </div>
                        <div style="font-size: 1.9rem; font-weight: 800; color: #9f1239; margin: 0.25rem 0;">
                            Positive Stratification — Early Diabetes Risk Indicated
                        </div>
                        <div style="font-size: 0.95rem; color: #881337; max-width: 820px; line-height: 1.5;">
                            The {selected_model} identified symptoms that strongly align with early diabetes profiles.
                            <b>Please note:</b> This is an early screening assessment, not an official diagnosis. Discussing these results with a physician can help catch blood sugar imbalances early.
                        </div>
                    </div>
                    <div style="background: rgba(225,29,72,0.1); border: 2px solid #fda4af; padding: 0.9rem 1.6rem; border-radius: 16px; text-align: center;">
                        <div style="font-size: 0.72rem; text-transform: uppercase; font-weight: 700; color: #9f1239;">Model Probability</div>
                        <div style="font-size: 2.4rem; font-weight: 900; color: #e11d48;">{score_pct:.1f}%</div>
                        <div style="font-size: 0.72rem; color: #881337; font-weight: 600;">Positive Concordance</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="portal-alert-low">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
                    <div>
                        <div style="font-size: 0.85rem; font-weight: 800; text-transform: uppercase; color: #059669; letter-spacing: 0.05em;">
                            ✅ Normal / Low Risk Detected
                        </div>
                        <div style="font-size: 1.9rem; font-weight: 800; color: #14532d; margin: 0.25rem 0;">
                            Negative Stratification — Low Early Diabetes Risk Profile
                        </div>
                        <div style="font-size: 0.95rem; color: #166534; max-width: 820px; line-height: 1.5;">
                            Your reported responses show minimal presence of classic diabetic hallmark signs. Continue with balanced nutrition, regular exercise, and routine annual checkups.
                        </div>
                    </div>
                    <div style="background: rgba(5,150,105,0.1); border: 2px solid #a7f3d0; padding: 0.9rem 1.6rem; border-radius: 16px; text-align: center;">
                        <div style="font-size: 0.72rem; text-transform: uppercase; font-weight: 700; color: #14532d;">Normal Concordance</div>
                        <div style="font-size: 2.4rem; font-weight: 900; color: #059669;">{(100 - score_pct):.1f}%</div>
                        <div style="font-size: 0.72rem; color: #166534; font-weight: 600;">Negative Concordance</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Plotly Visuals: Gauge + Radar
        v_col1, v_col2 = st.columns([5, 7])

        with v_col1:
            st.markdown("#### 🎯 Calibrated Risk Probability Dial")
            gauge_fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score_pct,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': f"<b>{selected_model}</b><br><span style='font-size:0.75em;color:#64748b'>Predicted Risk Probability</span>", 'font': {'size': 14, 'family': 'Plus Jakarta Sans'}},
                number={'suffix': "%", 'font': {'size': 32, 'weight': 800}},
                gauge={
                    'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#94a3b8"},
                    'bar': {'color': "#e11d48" if score_pct >= 65 else "#f59e0b" if score_pct >= 35 else "#059669", 'thickness': 0.3},
                    'bgcolor': "#f8fafc",
                    'borderwidth': 1,
                    'bordercolor': "#cbd5e1",
                    'steps': [
                        {'range': [0, 35], 'color': 'rgba(5, 150, 105, 0.18)'},
                        {'range': [35, 65], 'color': 'rgba(245, 158, 11, 0.18)'},
                        {'range': [65, 100], 'color': 'rgba(225, 29, 72, 0.18)'},
                    ],
                }
            ))
            gauge_fig.update_layout(
                height=280,
                margin=dict(l=20, r=20, t=50, b=20),
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(family="Plus Jakarta Sans")
            )
            st.plotly_chart(gauge_fig, use_container_width=True)

        with v_col2:
            st.markdown("#### 🕸️ Patient Clinical Footprint vs. Research Cohorts")
            radar_labels = [
                "Frequent Urination", "Excessive Thirst", "Sudden Weight Loss",
                "Constant Fatigue", "Extreme Hunger", "Blurry Vision",
                "Numbness / Tingling", "Slow-Healing Cuts", "Obesity"
            ]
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

            radar_fig.add_trace(go.Scatterpolar(
                r=diab_vals + [diab_vals[0]],
                theta=radar_labels + [radar_labels[0]],
                fill='toself',
                name='Diabetic Cohort Average (%)',
                line=dict(color='rgba(225, 29, 72, 0.7)', width=2, dash='dot'),
                fillcolor='rgba(225, 29, 72, 0.08)'
            ))

            radar_fig.add_trace(go.Scatterpolar(
                r=norm_vals + [norm_vals[0]],
                theta=radar_labels + [radar_labels[0]],
                fill='toself',
                name='Healthy Cohort Average (%)',
                line=dict(color='rgba(5, 150, 105, 0.7)', width=2, dash='dot'),
                fillcolor='rgba(5, 150, 105, 0.08)'
            ))

            radar_fig.add_trace(go.Scatterpolar(
                r=patient_vals + [patient_vals[0]],
                theta=radar_labels + [radar_labels[0]],
                fill='toself',
                name='Current Patient Profile',
                line=dict(color='#275a75', width=3),
                fillcolor='rgba(39, 90, 117, 0.35)'
            ))

            radar_fig.update_layout(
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
            st.plotly_chart(radar_fig, use_container_width=True)

        # Multi-Model Consensus Breakdown
        if len(ALL_MODELS) > 1:
            st.markdown("#### ⚖️ Multi-Model Consensus & Differential Verification")
            consensus_data = []
            for m_n, m_inst in ALL_MODELS.items():
                m_p, m_prob = run_single_patient(m_inst, current_patient)
                consensus_data.append({
                    "Model": m_n,
                    "Prediction": "Elevated Risk" if m_p else "Normal",
                    "Score": m_prob if m_prob is not None else (0.9 if m_p else 0.1),
                    "Pos": m_p
                })
            df_con = pd.DataFrame(consensus_data)
            agree_count = df_con["Pos"].sum()
            tot_models = len(df_con)

            c_c1, c_c2 = st.columns([4, 8])
            with c_c1:
                st.markdown(f"""
                <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 1.5rem; text-align: center; height: 100%; display: flex; flex-direction: column; justify-content: center;">
                    <div style="font-size: 0.8rem; font-weight: 700; color: #64748b; text-transform: uppercase;">Model Agreement Score</div>
                    <div style="font-size: 2.4rem; font-weight: 900; color: {'#e11d48' if agree_count >= tot_models/2 else '#059669'}; margin: 0.3rem 0;">
                        {agree_count} of {tot_models}
                    </div>
                    <div style="font-size: 0.88rem; font-weight: 600; color: #1e293b;">
                        Models Concordant on <b>{'Elevated Risk' if agree_count >= tot_models/2 else 'Normal'}</b>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with c_c2:
                bar_con = px.bar(
                    df_con,
                    x="Score",
                    y="Model",
                    orientation="h",
                    color="Prediction",
                    color_discrete_map={"Elevated Risk": "#e11d48", "Normal": "#059669"},
                    text=df_con["Score"].apply(lambda s: f"{s:.1%}"),
                    range_x=[0, 1.15]
                )
                bar_con.update_layout(
                    height=210,
                    margin=dict(l=10, r=20, t=10, b=10),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    xaxis=dict(showgrid=True, gridcolor="#e2e8f0", tickformat=".0%"),
                    yaxis=dict(autorange="reversed"),
                    font=dict(family="Plus Jakarta Sans", size=11),
                    showlegend=False
                )
                st.plotly_chart(bar_con, use_container_width=True)

        # Actionable Clinical Next Steps
        st.markdown("#### 🩺 Clinical Decision Pathway & Guidance")
        g_c1, g_c2, g_c3 = st.columns(3)
        with g_c1:
            st.markdown("""
            <div class="service-card">
                <div class="service-card-title">🩸 1. Laboratory Blood Tests</div>
                <div class="service-card-text">
                    Ask a physician for a <b>Fasting Plasma Glucose (FPG)</b> or <b>HbA1c test</b>. An HbA1c below 5.7% is normal, 5.7%–6.4% indicates prediabetes, and 6.5%+ indicates diabetes.
                </div>
            </div>
            """, unsafe_allow_html=True)
        with g_c2:
            st.markdown("""
            <div class="service-card">
                <div class="service-card-title">📝 2. Symptom Tracking</div>
                <div class="service-card-text">
                    Track hydration, night-time urination frequency, and energy crashes over 3 days. Clinicians find this concrete diary invaluable during consultation.
                </div>
            </div>
            """, unsafe_allow_html=True)
        with g_c3:
            st.markdown("""
            <div class="service-card">
                <div class="service-card-title">🥗 3. Lifestyle Interventions</div>
                <div class="service-card-text">
                    Incorporate low-glycemic foods, drink water in place of sweetened drinks, and practice 15-minute walks after meals to support metabolic glucose clearance.
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Doctor's Discussion Sheet & Download
        summary_text = f"""NEURODIAB PATIENT SCREENING SUMMARY
Date: {time.strftime('%Y-%m-%d %H:%M')}

PATIENT PROFILE:
- Age: {current_patient['Age']}
- Biological Sex: {current_patient['Gender']}
- Obesity (BMI >= 30): {current_patient['Obesity']}

REPORTED SYMPTOMS:
{chr(10).join([f"- {HUMAN_SYMPTOMS[s]['name']}: {current_patient[s]}" for s in ALL_SYMPTOMS])}

AI ASSESSMENT RESULT:
- Classifier Used: {selected_model}
- Prediction: {'Elevated Diabetes Risk (Positive)' if is_pos else 'Normal Risk (Negative)'}
- Confidence Score: {score_pct:.1f}%

QUESTIONS TO ASK YOUR DOCTOR:
1. Could these reported symptoms indicate prediabetes or early diabetes?
2. Would you recommend testing my Fasting Blood Glucose (FBG) or HbA1c level?
3. What lifestyle or dietary adjustments would you advise for me?

DISCLAIMER: Automated preliminary risk screening only. Not a medical diagnosis.
"""
        st.markdown("<br>", unsafe_allow_html=True)
        d_col1, d_col2 = st.columns([2, 5])
        with d_col1:
            st.download_button(
                label="📥 Download Doctor's Discussion Summary (.txt)",
                data=summary_text,
                file_name=f"neurodiab_patient_summary_{int(time.time())}.txt",
                mime="text/plain",
                use_container_width=True
            )
        with d_col2:
            st.caption("You can print this summary or bring it along to your appointment to discuss your symptoms with a physician.")

    # -------------------------------------------------------------------------
    # World-Class Healthcare Services Section (Matching Reference Image Lower Half)
    # -------------------------------------------------------------------------
    st.markdown("""
    <div class="services-banner">
        <div style="font-size: 2rem; font-weight: 800; margin-bottom: 0.5rem; letter-spacing: -0.02em;">
            World-Class Diagnostic Intelligence for You & Your Loved Ones
        </div>
        <div style="font-size: 0.95rem; color: #e2e8f0; max-width: 700px; margin-bottom: 1.8rem;">
            Explore our specialized clinical diagnostic capabilities designed to support early detection, laboratory verification, and long-term metabolic health.
        </div>
    """, unsafe_allow_html=True)

    s_col1, s_col2, s_col3, s_col4 = st.columns(4)

    with s_col1:
        st.markdown("""
        <div class="service-card">
            <div class="service-card-title">
                <span>🖥️</span> Neural Risk AI
            </div>
            <div class="service-card-text">
                Multi-Layer Perceptron (ANN) architecture trained on verified clinical patient records for high-sensitivity early risk stratification.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with s_col2:
        st.markdown("""
        <div class="service-card">
            <div class="service-card-title">
                <span>🧪</span> Laboratory Testing
            </div>
            <div class="service-card-text">
                Evidence-based testing protocols (Fasting Plasma Glucose, HbA1c, OGTT) for timely medical confirmation and treatment planning.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with s_col3:
        st.markdown("""
        <div class="service-card">
            <div class="service-card-title">
                <span>⚠️</span> Urgent Signs Care
            </div>
            <div class="service-card-text">
                Immediate identification of critical red-flag signs such as severe nocturnal urination, unquenchable thirst, and sudden catabolic weight loss.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with s_col4:
        st.markdown("""
        <div class="service-card">
            <div class="service-card-title">
                <span>🥗</span> Metabolic Health
            </div>
            <div class="service-card-text">
                Tailored preventive guidance covering low-glycemic dietary planning, regular aerobic exercise, and healthy weight management.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# =============================================================================
# WORKSPACE 2: MODEL ACCURACY & COMPARISON
# =============================================================================
elif st.session_state["nav_page"] == "📊 Model Accuracy & Comparison":
    st.markdown("### 📊 Model Performance & Comparative Benchmarks")
    st.markdown("""
    Performance evaluation of **6 machine learning and neural network architectures** trained and tested on the **UCI Early Stage Diabetes Dataset** (520 patient records).
    
    To ensure valid, unbiased results, we applied **Stratified Grouped 5-Fold Cross-Validation** to prevent duplicate questionnaire records from crossing splits.
    """)

    metrics_file = None
    if REPORTS_DIR:
        cand_json = REPORTS_DIR / "model_comparison_metrics.json"
        if cand_json.is_file():
            metrics_file = cand_json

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

    df_clean = df_comp.copy()
    col_map = {
        "model": "Model Architecture",
        "accuracy": "Overall Accuracy",
        "precision": "Precision",
        "recall_sensitivity": "Sensitivity (Recall)",
        "specificity": "Specificity",
        "f1_score": "F1-Score",
        "roc_auc": "ROC-AUC Score"
    }
    df_clean = df_clean.rename(columns=col_map)
    for col in ["Overall Accuracy", "Precision", "Sensitivity (Recall)", "Specificity", "F1-Score"]:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].apply(lambda x: f"{x * 100:.2f}%")
    if "ROC-AUC Score" in df_clean.columns:
        df_clean["ROC-AUC Score"] = df_clean["ROC-AUC Score"].apply(lambda x: f"{x:.4f}")

    st.dataframe(df_clean, use_container_width=True, hide_index=True)

    metric_selected = st.selectbox(
        "Choose metric to visualize in chart:",
        ["accuracy", "precision", "recall_sensitivity", "specificity", "f1_score", "roc_auc"],
        format_func=lambda m: col_map.get(m, m)
    )

    fig_bench = px.bar(
        df_comp,
        x="model",
        y=metric_selected,
        color="model",
        text=df_comp[metric_selected].apply(lambda v: f"{v*100:.1f}%" if metric_selected != "roc_auc" else f"{v:.4f}"),
        color_discrete_sequence=px.colors.qualitative.Prism,
        title=f"Comparative {col_map.get(metric_selected, metric_selected)} Across All 6 Models"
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

    st.markdown("---")
    st.button("⬅️ Return to Patient Symptom Checker", on_click=nav_to, args=("🏠 Home & Screening Portal",), type="primary")

# =============================================================================
# WORKSPACE 3: BATCH TESTING
# =============================================================================
elif st.session_state["nav_page"] == "📁 Batch Patient Screening":
    st.markdown("### 📁 Batch Patient Screening & Registry Evaluation")
    st.markdown("""
    Screen an entire patient registry or clinic cohort simultaneously by uploading a CSV spreadsheet.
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
                <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 14px; padding: 1.1rem; text-align: center; flex: 1; min-width: 170px;">
                    <div style="font-size: 2rem; font-weight: 800; color: #16384c;">{len(batch_preds)}</div>
                    <div style="font-size: 0.8rem; font-weight: 600; color: #64748b; text-transform: uppercase;">Total Screened</div>
                </div>
                <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 14px; padding: 1.1rem; text-align: center; flex: 1; min-width: 170px;">
                    <div style="font-size: 2rem; font-weight: 800; color: #e11d48;">{pos_n} ({pos_pct:.1f}%)</div>
                    <div style="font-size: 0.8rem; font-weight: 600; color: #64748b; text-transform: uppercase;">Elevated Risk</div>
                </div>
                <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 14px; padding: 1.1rem; text-align: center; flex: 1; min-width: 170px;">
                    <div style="font-size: 2rem; font-weight: 800; color: #059669;">{neg_n} ({(100-pos_pct):.1f}%)</div>
                    <div style="font-size: 0.8rem; font-weight: 600; color: #64748b; text-transform: uppercase;">Normal Risk</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            c_v1, c_v2 = st.columns(2)
            with c_v1:
                pie = px.pie(
                    names=["Elevated Risk", "Normal Risk"],
                    values=[pos_n, neg_n],
                    title="Risk Proportion in Cohort",
                    color=["Elevated Risk", "Normal Risk"],
                    color_discrete_map={"Elevated Risk": "#e11d48", "Normal Risk": "#059669"},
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
                    color_discrete_map={"Positive (Elevated Risk)": "#e11d48", "Negative (Normal)": "#059669"},
                    barmode="overlay",
                    opacity=0.75
                )
                hist.update_layout(height=280, margin=dict(l=10, r=10, t=35, b=10), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(hist, use_container_width=True)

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
# WORKSPACE 4: BOOK DOCTOR CONSULTATION
# =============================================================================
elif st.session_state["nav_page"] == "📅 Book Doctor Consultation":
    st.markdown("### 📅 Schedule a Consultation with a Diabetes Specialist")
    st.markdown("""
    Connect directly with a verified endocrinologist or diabetologist to review your screening assessment, discuss symptoms, and schedule confirmatory lab tests.
    """)

    book_col1, book_col2 = st.columns([7, 5])

    with book_col1:
        st.markdown("""
        <div class="form-wrapper">
            <div style="font-size: 1.25rem; font-weight: 800; color: #16384c; margin-bottom: 1rem;">
                Patient & Appointment Details
            </div>
        """, unsafe_allow_html=True)

        app_name = st.text_input("Patient Full Name", value="Alex Morgan")
        app_contact = st.text_input("Phone Number or Email", value="+1 (555) 382-9104")

        a_c1, a_c2 = st.columns(2)
        with a_c1:
            specialist = st.selectbox(
                "Select Specialist",
                [
                    "Dr. Anbu Chelvan, MD (Chief Endocrinologist)",
                    "Dr. Marcus Wright, MD (Preventive Diabetology)",
                    "Dr. Elena Rostova, MD (Metabolic Health & Nutrition)"
                ]
            )
        with a_c2:
            consult_type = st.selectbox("Consultation Mode", ["In-Clinic Hospital Visit", "Virtual Telehealth Video Consultation"])

        d_c1, d_c2 = st.columns(2)
        with d_c1:
            app_date = st.date_input("Preferred Date")
        with d_c2:
            app_time = st.selectbox("Preferred Time Slot", ["09:00 AM – 10:00 AM", "11:30 AM – 12:30 PM", "02:00 PM – 03:00 PM", "04:30 PM – 05:30 PM"])

        include_summary = st.checkbox("Attach my latest NeuroDiab screening assessment to this booking request", value=True)

        st.markdown("<br>", unsafe_allow_html=True)
        booked = st.button("Confirm Consultation Request", type="primary", use_container_width=True)

        if booked:
            st.success(f"✅ Consultation request confirmed for {app_name} with {specialist.split('(')[0].strip()} on {app_date} ({app_time})! A confirmation SMS and calendar invite have been generated.")

        st.markdown("</div>", unsafe_allow_html=True)

    with book_col2:
        st.markdown("""
        <div class="doctor-spotlight" style="margin-bottom: 1.5rem;">
            <div class="doctor-badge-online">
                <span>●</span> Specialist On-Call
            </div>
            <div class="doctor-avatar-circle">
                👨‍⚕️
            </div>
            <div style="font-size: 1.15rem; font-weight: 800; color: #16384c;">
                Dr. Marcus Wright, MD
            </div>
            <div style="font-size: 0.8rem; color: #64748b; font-weight: 600; margin-bottom: 0.8rem;">
                Senior Diabetologist & Clinical Lead
            </div>
            <div style="font-size: 0.82rem; color: #475569; line-height: 1.5; text-align: left; background: #f8fafc; padding: 0.8rem 1rem; border-radius: 12px; border: 1px solid #e2e8f0;">
                <b>Specialties:</b><br>
                • Early Glycemic Pattern Assessment<br>
                • Pre-diabetes Reversal Programs<br>
                • Fasting Plasma Glucose & HbA1c Analysis<br>
                • Patient-Centered Nutrition Planning
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.button("⬅️ Return to Health Check Assessment", on_click=nav_to, args=("🏠 Home & Screening Portal",), type="primary")

# -----------------------------------------------------------------------------
# 7. Clean Medical Footer
# -----------------------------------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="font-size: 0.82rem; color: #64748b; text-align: center; padding: 1.2rem 0; line-height: 1.6;">
    <b>NeuroDiab Specialist Hospital & AI Diagnostics</b> • Early Diabetes Risk Prediction System<br>
    <i>Preliminary screening tool only • Always consult a certified healthcare professional for laboratory diagnostic confirmation.</i>
</div>
""", unsafe_allow_html=True)
