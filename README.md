# NeuroDiab — Advanced Early Stage Diabetes Prediction System

An end-to-end early-stage diabetes risk screening project combining **6 trained machine learning and neural network classifiers** with both an interactive **Streamlit** clinical portal and a standalone **single-file HTML/JavaScript** web portal.

> **Medical Disclaimer:** This project is an educational and research prototype only. It is **not** a clinically validated diagnostic tool and must never replace medical advice, laboratory testing (such as Fasting Plasma Glucose or HbA1c), or diagnosis by a qualified healthcare professional.

---

## Project Overview

**NeuroDiab** analyzes 16 demographic and symptom-based questionnaire features from the **UCI Early Stage Diabetes Risk Prediction Dataset** to estimate early-stage diabetes risk. Duplicate records are grouped during evaluation to reduce data leakage between training and test splits.

The repository includes:
- A multi-page **Streamlit portal** (`app.py` → `NeuroDiab_Review1_Code_Graphs/app.py`) running all **6 trained scikit-learn pipelines** live.
- A self-contained **static web portal** (`index.html` and `NeuroDiab_Portal.html`) running **4 trained models (`ANN`, `SVM`, `Logistic Regression`, `Decision Tree`)** directly in the browser with no backend server required.
- Full training scripts, saved `.joblib` pipelines, evaluation metrics, reports, and generated plots.

---

## Project Objectives

- Build and evaluate an **Artificial Neural Network (MLP)** alongside five baseline/comparison classifiers (`SVM`, `Random Forest`, `Logistic Regression`, `Decision Tree`, and `KNN`).
- Prevent duplicate-record leakage using **grouped stratified splitting** (`StratifiedGroupKFold`).
- Present symptom screening in plain, patient-friendly language with interactive risk visualizations and multi-model consensus.
- Support both single-patient assessments and CSV-based batch cohort screening.
- Provide a downloadable clinical summary sheet to support informed doctor visits.
- Offer an offline-capable HTML/JS version alongside the Python Streamlit application.

---

## Features

- **Home & Screening Portal**
  - Hospital-portal layout with hero overview, metric ribbon, and specialist spotlight (`Dr. Anbu Chelvan, MD`).
  - Quick diagnostic filter bar (symptom domain, primary model, age/sex presets).
  - **6 interactive symptom domain cards** (*Kidneys & Fluid, Metabolic & Heart, Cellular Energy, Vision & Sensory, Nerves & Muscle, Skin & Healing*) that highlight or filter the questionnaire.
  - **6 one-click example profiles**: *High-Risk, Healthy, Atypical Female, Senior Nerve Signs, Randomize,* and *Reset*.
  - Live risk probability gauge, symptom footprint radar chart (Streamlit app), and multi-model consensus comparison.
  - Dataset fairness note displayed when zero-symptom female profiles are evaluated (reflecting label skew in the UCI training set).
  - One-click download of a formatted **Doctor's Discussion Summary (`.txt`)**.
- **Model Accuracy & Benchmarks**
  - Side-by-side tables and interactive charts for both the **held-out grouped test split (`N=114`)** and **Stratified Grouped 5-Fold Cross-Validation**.
  - Embedded training loss curve, ROC comparison, permutation feature importance, and confusion matrices (Streamlit app).
- **Batch Patient Screening**
  - Upload a custom CSV file with case-insensitive column matching and validation.
  - Downloadable CSV template and scored output CSV export.
  - Load sample cohorts (`N=100`, `N=520` in Streamlit; 10-patient demo in HTML) or inspect saved held-out predictions (`N=114` in Streamlit).
- **Book Consultation (UI Demo)**
  - Specialist selector, appointment date/time picker, input validation, confirmation banner, and optional attached screening summary download. *(No backend booking service is connected.)*

---

## Technologies Used

- **Languages:** Python, HTML5, CSS3, JavaScript
- **Machine Learning & Data:** `scikit-learn`, `pandas`, `numpy`, `joblib`
- **Web App & Visualization:** `streamlit`, `plotly`, `matplotlib`
- **Static Export:** Custom Python bundler (`export_bundle.py`, `build_html.py`) embedding serialized model weights and base64 assets into `index.html` / `NeuroDiab_Portal.html`
- **Version Control & Hosting:** Git, GitHub, GitHub Pages

---

## Machine Learning Methodology

All classifiers share a leak-free `scikit-learn` `Pipeline` + `ColumnTransformer` preprocessing step:
- **Numerical feature (`Age`):** Median imputation → `StandardScaler`
- **Categorical features (`Gender` + 14 binary symptom flags):** Most-frequent imputation → `OneHotEncoder(handle_unknown="ignore")`

### Grouping & Splitting Strategy
- The source CSV contains **520 records**, of which **269 are exact duplicate rows**, leaving **251 unique full-record groups**.
- Exact duplicate full records are grouped before splitting via `StratifiedGroupKFold` (`n_splits=5`, `random_state=42`) so identical rows do not cross between training and test sets.
- Reported hold-out split (`review2_results/reports/run_summary.json`): **406 training rows** (`236` positive, `170` negative) and **114 test rows** (`84` positive, `30` negative).

### Model Configurations (`02_model_training_evaluation.py`)

| Model | Key Configuration |
|---|---|
| **ANN (MLP)** | `hidden_layer_sizes=(32, 16)`, `activation="relu"`, `solver="adam"`, `alpha=0.001`, `learning_rate_init=0.001`, `max_iter=1000`, `early_stopping=True`, `validation_fraction=0.15`, `n_iter_no_change=25`, `random_state=42` |
| **SVM** | `kernel="rbf"`, `probability=True`, `class_weight="balanced"`, `random_state=42` |
| **Random Forest** | `n_estimators=300`, `class_weight="balanced"`, `random_state=42` |
| **Logistic Regression** | `max_iter=2000`, `class_weight="balanced"`, `random_state=42` |
| **Decision Tree** | `class_weight="balanced"`, `random_state=42` |
| **KNN** | `n_neighbors=5` |

### Verified Held-Out Test Results (`N=114`)
Source: `NeuroDiab_Review1_Code_Graphs/review2_results/reports/model_comparison_metrics.json`

| Model | Accuracy | Precision | Recall (Sensitivity) | Specificity | F1-Score | ROC-AUC | PR-AUC | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **SVM** | 95.61% | 94.38% | 100.00% | 83.33% | 97.11% | 0.9940 | 0.9980 | 0.0487 |
| **Random Forest** | 95.61% | 96.47% | 97.62% | 90.00% | 97.04% | 0.9893 | 0.9963 | 0.0394 |
| **KNN** | 92.98% | 94.19% | 96.43% | 83.33% | 95.29% | 0.9288 | 0.9534 | 0.0646 |
| **Decision Tree** | 92.98% | 96.34% | 94.05% | 90.00% | 95.18% | 0.9202 | 0.9499 | 0.0702 |
| **Logistic Regression** | 86.84% | 90.59% | 91.67% | 73.33% | 91.12% | 0.9631 | 0.9877 | 0.0707 |
| **ANN** | 86.84% | 90.59% | 91.67% | 73.33% | 91.12% | 0.9583 | 0.9858 | 0.0750 |

### Verified Grouped 5-Fold Cross-Validation Results
Source: `NeuroDiab_Review1_Code_Graphs/review2_results/reports/grouped_5fold_cv_metrics.csv`

| Model | Accuracy (Mean ± SD) | Precision (Mean ± SD) | Recall (Mean ± SD) | F1-Score (Mean ± SD) | ROC-AUC (Mean ± SD) |
|---|---:|---:|---:|---:|---:|
| **Random Forest** | 92.50% ± 4.27% | 94.77% ± 5.28% | 93.44% ± 7.92% | 93.79% ± 3.73% | 0.9842 ± 0.0136 |
| **ANN** | 90.58% ± 2.92% | 92.69% ± 5.45% | 92.50% ± 6.67% | 92.32% ± 2.44% | 0.9743 ± 0.0174 |
| **KNN** | 90.19% ± 6.81% | 98.36% ± 2.35% | 85.63% ± 11.82% | 91.12% ± 6.98% | 0.9542 ± 0.0378 |
| **SVM** | 89.62% ± 3.93% | 92.19% ± 7.32% | 91.88% ± 8.66% | 91.54% ± 3.30% | 0.9841 ± 0.0173 |
| **Decision Tree** | 89.42% ± 7.00% | 93.05% ± 3.45% | 89.69% ± 12.03% | 90.93% ± 6.55% | 0.8934 ± 0.0581 |
| **Logistic Regression** | 88.08% ± 2.60% | 93.08% ± 4.69% | 87.50% ± 6.25% | 89.98% ± 2.37% | 0.9657 ± 0.0143 |

*Note:* Cross-validation metrics and the single held-out split (`N=114`) are distinct evaluations and should be interpreted separately.

---

## Dataset Information and Source

- **Dataset:** UCI Early Stage Diabetes Risk Prediction Dataset
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset)
- **Local Path:** `NeuroDiab_Review1_Code_Graphs/data/diabetes_data_upload.csv`

| Property | Value |
|---|---|
| Total rows | 520 |
| Columns (including target) | 17 |
| Input features | 16 (`Age`, `Gender`, and 14 binary symptom flags) |
| Target column | `class` (`Positive`: 320, `Negative`: 200) |
| Missing cells | 0 |
| Exact duplicate rows | 269 |
| Unique full-record groups | 251 |

**Input features:** `Age`, `Gender`, `Polyuria`, `Polydipsia`, `sudden weight loss`, `weakness`, `Polyphagia`, `Genital thrush`, `visual blurring`, `Itching`, `Irritability`, `delayed healing`, `partial paresis`, `muscle stiffness`, `Alopecia`, `Obesity`.

---

## Repository Structure

```text
Advanced-Early-Stage-Diabetes-Prediction-System/
├── app.py                              # Root launcher for the Streamlit portal
├── index.html                          # Standalone 4-model web portal (GitHub Pages ready)
├── NeuroDiab_Portal.html               # Offline copy of the standalone web portal
├── export_bundle.py                    # Exports trained sklearn models to site_bundle.json
├── build_html.py                       # Generates index.html & NeuroDiab_Portal.html
├── requirements.txt                    # Python dependencies
├── run.bat / run.ps1                   # Windows launcher scripts
├── assets/
│   └── doctor_profile.jpg              # Profile image embedded in UI
├── .streamlit/config.toml              # Streamlit configuration
├── .nojekyll                           # Disables Jekyll processing for GitHub Pages
└── NeuroDiab_Review1_Code_Graphs/
    ├── app.py                          # Full 6-model Streamlit web application
    ├── 01_train_ann.py                 # ANN training & evaluation script
    ├── 02_compare_models.py            # Model comparison utilities
    ├── 02_model_training_evaluation.py # 6-model Review-II training & evaluation pipeline
    ├── neurodiab_review1.py            # Exploratory data audit & Review-I visuals
    ├── data/
    │   └── diabetes_data_upload.csv    # UCI dataset (520 rows, 17 columns)
    ├── models/                         # Initial trained pipelines (.joblib)
    ├── reports/                        # Initial metrics & classification reports
    ├── graphs/                         # Initial evaluation charts
    └── review2_results/
        ├── models/                     # Final 6 trained pipelines (.joblib)
        ├── reports/                    # Verified hold-out & 5-fold CV reports
        └── graphs/                     # Confusion matrices, ROC, loss & importance plots
```

---

## Installation and Execution

### Option 1: Run the Full 6-Model Streamlit Portal (Python)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/RRRuban/Advanced-Early-Stage-Diabetes-Prediction-System.git
   cd Advanced-Early-Stage-Diabetes-Prediction-System
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   ```
   On Windows PowerShell:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   On macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application:**
   ```bash
   python -m streamlit run app.py
   ```
   Open `http://localhost:8501` in your browser. On Windows, you can also run `.\run.ps1` or double-click `run.bat`.

### Option 2: Use the Standalone Web Portal (No Python Required)
- Open `index.html` or `NeuroDiab_Portal.html` directly in any modern browser.
- Runs 4 trained models (`ANN`, `SVM`, `Logistic Regression`, `Decision Tree`) client-side with zero server setup.

### Option 3: Rebuild the Standalone HTML Bundle
If you retrain models, regenerate the static HTML portal with:
```bash
python export_bundle.py
python build_html.py
```

---

## Project Limitations

- **Small questionnaire dataset:** Only 520 total rows (251 unique full records), self-reported/questionnaire-based rather than laboratory-confirmed measurements (e.g., FPG, HbA1c, OGTT).
- **High duplicate count:** 269 exact duplicate rows exist in the UCI source data; while grouped splitting prevents exact duplicates from crossing train/test folds, effective sample diversity remains limited.
- **Demographic / label skew:** Most female records in the UCI dataset are labeled positive, which can cause elevated baseline risk predictions even when zero symptoms are selected.
- **No external clinical validation:** Reported metrics come solely from internal splits of this single dataset and have not been validated on independent hospital cohorts.
- **Demo booking & client-side subset:** The Consultation Booking form is a UI prototype with no live scheduling backend. The static HTML portal embeds 4 of the 6 models (`Random Forest` and `KNN` run in the Python Streamlit app only).
- **Not a diagnostic device:** Output scores should only be used for educational exploration and early-awareness discussion with a qualified physician.
