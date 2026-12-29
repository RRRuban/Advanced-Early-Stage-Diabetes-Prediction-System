"""Generate self-contained NeuroDiab web portal as index.html (GitHub Pages) & NeuroDiab_Portal.html."""
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent
BUNDLE_PATH = REPO / "NeuroDiab_Review1_Code_Graphs" / "site_bundle.json"
bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))

doctor_b64 = bundle["doctor_img"]
bundle_json = json.dumps(bundle, separators=(",", ":"))

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NeuroDiab | Specialist AI Diabetes Risk Screening Portal</title>
  <meta name="description" content="Early diabetes risk screening powered by client-side ANN, SVM, Logistic Regression, and Decision Tree models." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --primary: #275a75;
      --primary-dark: #16384c;
      --secondary: #4f7e9b;
      --steel: #6096b4;
      --soft: #93bfcf;
      --bg: #f3f7fa;
      --card: #ffffff;
      --emerald: #059669;
      --rose: #e11d48;
      --amber: #d97706;
      --muted: #5a6f82;
      --border: #dbe6ee;
      --shadow: 0 10px 28px -10px rgba(39, 90, 117, 0.14);
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: linear-gradient(180deg, #f3f7fa 0%, #f8fbfd 50%, #f2f7fa 100%);
      color: var(--primary-dark);
      line-height: 1.5;
      padding: 1rem 1.25rem 3rem;
    }}
    .container {{ max-width: 1340px; margin: 0 auto; }}

    /* Navbar */
    .navbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 1rem;
      flex-wrap: wrap;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 0.78rem 1.35rem;
      box-shadow: 0 6px 20px -6px rgba(39, 90, 117, 0.08);
      margin-bottom: 1.35rem;
      position: sticky;
      top: 0.6rem;
      z-index: 40;
    }}
    .brand {{ display: flex; align-items: center; gap: 0.55rem; font-size: 1.3rem; font-weight: 800; color: var(--primary); letter-spacing: -0.02em; }}
    .brand-pill {{ background: #e6f2f7; color: var(--primary); font-size: 0.66rem; font-weight: 800; padding: 0.2rem 0.58rem; border-radius: 999px; text-transform: uppercase; letter-spacing: 0.05em; }}
    .nav-tabs {{ display: flex; gap: 0.28rem; background: #f1f6f9; padding: 0.28rem; border-radius: 12px; flex-wrap: wrap; }}
    .nav-tab {{
      border: none; background: transparent; color: #4b6577; font-family: inherit;
      font-size: 0.85rem; font-weight: 700; padding: 0.48rem 0.9rem; border-radius: 9px;
      cursor: pointer; transition: all 0.16s ease;
    }}
    .nav-tab:hover {{ color: var(--primary); }}
    .nav-tab.active {{ background: #fff; color: var(--primary); box-shadow: 0 2px 8px rgba(39, 90, 117, 0.12); }}

    /* Buttons */
    .btn {{
      font-family: inherit; font-weight: 700; font-size: 0.88rem; border-radius: 11px;
      padding: 0.62rem 1.15rem; cursor: pointer; border: 1px solid var(--border);
      background: #fff; color: var(--primary-dark); transition: all 0.16s ease;
      display: inline-flex; align-items: center; justify-content: center; gap: 0.4rem;
    }}
    .btn:hover {{ border-color: var(--steel); transform: translateY(-1px); }}
    .btn-primary {{
      background: linear-gradient(135deg, #275a75 0%, #3a7594 100%);
      color: #fff; border: none; box-shadow: 0 6px 14px -4px rgba(39, 90, 117, 0.35);
    }}
    .btn-primary:hover {{ filter: brightness(1.06); }}
    .btn-danger {{
      background: linear-gradient(135deg, #e11d48 0%, #be123c 100%);
      color: #fff; border: none; box-shadow: 0 6px 14px -4px rgba(225, 29, 72, 0.32);
    }}

    /* Workspaces */
    .page {{ display: none; }}
    .page.active {{ display: block; animation: fadeIn 0.22s ease; }}
    @keyframes fadeIn {{ from {{ opacity: 0; transform: translateY(5px); }} to {{ opacity: 1; transform: translateY(0); }} }}

    /* Hero */
    .hero-grid {{ display: grid; grid-template-columns: 7.2fr 3.8fr; gap: 1.35rem; margin-bottom: 1.35rem; }}
    @media (max-width: 960px) {{ .hero-grid {{ grid-template-columns: 1fr; }} }}
    .hero-card {{
      background: linear-gradient(135deg, #e5f0f6 0%, #d4e7f1 55%, #c5dfec 100%);
      border: 1px solid rgba(255, 255, 255, 0.9);
      border-radius: 26px; padding: 2.2rem 2.4rem 1.8rem;
      box-shadow: var(--shadow); display: flex; flex-direction: column; justify-content: space-between;
    }}
    .eyebrow {{
      display: inline-flex; align-items: center; gap: 0.4rem;
      background: rgba(255, 255, 255, 0.8); color: var(--primary);
      font-size: 0.76rem; font-weight: 700; padding: 0.26rem 0.75rem;
      border-radius: 999px; margin-bottom: 0.9rem; width: fit-content;
      border: 1px solid rgba(39, 90, 117, 0.12);
    }}
    .hero-title {{ font-size: clamp(1.9rem, 3.2vw, 2.55rem); font-weight: 800; line-height: 1.13; letter-spacing: -0.03em; margin-bottom: 0.85rem; }}
    .hero-sub {{ font-size: 1rem; color: #3f586b; max-width: 640px; margin-bottom: 1.35rem; }}
    .hero-actions {{ display: flex; flex-wrap: wrap; gap: 0.65rem; margin-bottom: 1.4rem; }}
    .metric-ribbon {{
      display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem;
      padding-top: 1.25rem; border-top: 1px solid rgba(39, 90, 117, 0.14);
    }}
    @media (max-width: 580px) {{ .metric-ribbon {{ grid-template-columns: repeat(2, 1fr); }} }}
    .metric-num {{ font-size: 1.8rem; font-weight: 800; line-height: 1.05; }}
    .metric-lbl {{ font-size: 0.79rem; font-weight: 600; color: #4b6577; margin-top: 0.25rem; }}

    /* Doctor Spotlight Card */
    .doctor-card {{
      background: #fff; border: 1px solid var(--border); border-radius: 26px;
      padding: 1.55rem 1.4rem; box-shadow: var(--shadow);
      display: flex; flex-direction: column; align-items: center; text-align: center; justify-content: center;
    }}
    .online-pill {{
      background: #eafaf1; color: var(--emerald); border: 1px solid #a7f3d0;
      font-size: 0.73rem; font-weight: 700; padding: 0.24rem 0.7rem;
      border-radius: 999px; margin-bottom: 0.85rem;
    }}
    .avatar-circle {{
      width: 124px; height: 124px; border-radius: 50%;
      background: linear-gradient(135deg, #93bfcf 0%, #275a75 100%);
      display: flex; align-items: center; justify-content: center;
      overflow: hidden; border: 4px solid #f4f8fb; font-size: 3.3rem;
      box-shadow: 0 8px 18px rgba(39, 90, 117, 0.18); margin-bottom: 0.85rem;
    }}
    .avatar-circle img {{ width: 100%; height: 100%; object-fit: cover; object-position: top center; }}
    .doc-name {{ font-size: 1.24rem; font-weight: 800; }}
    .doc-role {{ font-size: 0.81rem; color: var(--muted); font-weight: 600; margin-bottom: 0.85rem; }}
    .doc-quote {{
      font-size: 0.83rem; color: #425a6c; background: #f6f9fc; border: 1px solid var(--border);
      padding: 0.85rem 1rem; border-radius: 14px; width: 100%; margin-bottom: 0.9rem;
    }}

    /* Blue Filter Bar */
    .filter-bar {{
      background: linear-gradient(135deg, #5d94b2 0%, #487996 100%);
      border-radius: 20px; padding: 1.05rem 1.4rem 1.2rem;
      box-shadow: 0 10px 26px -8px rgba(72, 121, 150, 0.35);
      margin-bottom: 1.65rem; color: #fff;
    }}
    .filter-title {{ font-size: 0.94rem; font-weight: 800; margin-bottom: 0.65rem; }}
    .filter-grid {{ display: grid; grid-template-columns: repeat(4, 1fr) 150px; gap: 0.7rem; align-items: end; }}
    @media (max-width: 900px) {{ .filter-grid {{ grid-template-columns: 1fr 1fr; }} }}
    @media (max-width: 520px) {{ .filter-grid {{ grid-template-columns: 1fr; }} }}
    .filter-field label {{ display: block; font-size: 0.74rem; font-weight: 700; margin-bottom: 0.3rem; color: #edf5f9; }}
    .filter-field select {{
      width: 100%; padding: 0.58rem 0.75rem; border-radius: 10px;
      border: 1px solid rgba(255, 255, 255, 0.5); font-family: inherit;
      font-size: 0.85rem; font-weight: 600; color: var(--primary-dark); background: #fff;
    }}

    /* Organ Grid */
    .section-head {{ text-align: center; margin-bottom: 1rem; }}
    .section-head h2 {{ font-size: 1.6rem; font-weight: 800; letter-spacing: -0.02em; }}
    .section-head p {{ font-size: 0.92rem; color: var(--muted); }}
    .organ-grid {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 0.85rem; margin-bottom: 1.5rem; }}
    @media (max-width: 1000px) {{ .organ-grid {{ grid-template-columns: repeat(3, 1fr); }} }}
    @media (max-width: 520px) {{ .organ-grid {{ grid-template-columns: repeat(2, 1fr); }} }}
    .organ-card {{
      background: #fff; border: 1px solid var(--border); border-radius: 18px;
      padding: 1rem 0.7rem 0.85rem; text-align: center;
      box-shadow: 0 4px 14px -4px rgba(39, 90, 117, 0.08);
      cursor: pointer; transition: all 0.18s ease;
    }}
    .organ-card:hover {{ border-color: var(--steel); transform: translateY(-2px); }}
    .organ-card.active {{ border: 2px solid var(--primary); background: #eef6fa; }}
    .organ-icon {{
      width: 56px; height: 56px; border-radius: 50%; background: #edf5fa;
      border: 2px dashed #8bb7ca; display: flex; align-items: center; justify-content: center;
      font-size: 1.65rem; margin: 0 auto 0.45rem;
    }}
    .organ-name {{ font-size: 0.88rem; font-weight: 800; }}
    .organ-desc {{ font-size: 0.73rem; color: var(--muted); margin: 0.2rem 0 0.55rem; min-height: 2rem; }}

    /* White Panel Cards */
    .panel {{
      background: #fff; border: 1px solid var(--border); border-radius: 22px;
      padding: 1.75rem 1.9rem; box-shadow: 0 8px 24px -8px rgba(39, 90, 117, 0.08);
      margin-bottom: 1.5rem;
    }}
    .panel-header {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; margin-bottom: 1rem; }}
    .count-badge {{
      background: #eef6fa; border: 1px solid #c6dfeb; border-radius: 12px;
      padding: 0.5rem 1rem; text-align: center;
    }}
    .count-badge .lbl {{ font-size: 0.68rem; font-weight: 800; color: #4b6577; text-transform: uppercase; }}
    .count-badge .val {{ font-size: 1.3rem; font-weight: 800; color: var(--primary); }}

    /* Presets */
    .preset-row {{ display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1rem; }}
    .chip {{
      border: 1px solid #cbd5e1; background: #f8fafc; color: #1e293b;
      font-family: inherit; font-size: 0.8rem; font-weight: 700;
      padding: 0.44rem 0.88rem; border-radius: 999px; cursor: pointer; transition: all 0.14s ease;
    }}
    .chip:hover {{ filter: brightness(0.95); }}
    .chip-red {{ background: #ffe4e6; border-color: #fda4af; color: #9f1239; }}
    .chip-green {{ background: #dcfce7; border-color: #86efac; color: #14532d; }}
    .chip-amber {{ background: #fef3c7; border-color: #fcd34d; color: #78350f; }}
    .chip-purple {{ background: #f3e8ff; border-color: #d8b4fe; color: #581c87; }}

    .domain-banner {{
      display: none; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 0.6rem;
      background: #e9f4fa; border: 1px solid #b8d8e8; border-radius: 12px;
      padding: 0.65rem 1rem; margin-bottom: 1rem; font-size: 0.86rem;
    }}
    .domain-banner.show {{ display: flex; }}

    /* Form Grid */
    .form-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.8rem; }}
    @media (max-width: 840px) {{ .form-grid {{ grid-template-columns: 1fr; }} }}
    .col-heading {{ font-size: 1.05rem; font-weight: 800; color: var(--primary-dark); padding-bottom: 0.4rem; border-bottom: 2px solid #edf3f7; margin: 0.8rem 0 0.9rem; }}
    .symptom-item {{
      background: #fafcfe; border: 1px solid #e6eef4; border-radius: 13px;
      padding: 0.78rem 0.95rem; margin-bottom: 0.68rem; transition: all 0.15s;
    }}
    .symptom-item.highlighted {{ background: #e8f4fa; border-color: var(--primary); box-shadow: inset 4px 0 0 var(--primary); }}
    .symptom-item.hidden {{ display: none; }}
    .sym-top {{ display: flex; align-items: center; gap: 0.45rem; flex-wrap: wrap; font-size: 0.92rem; font-weight: 700; margin-bottom: 0.18rem; }}
    .tag {{ font-size: 0.64rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.04em; background: #eaf3f8; color: var(--primary); padding: 0.12rem 0.46rem; border-radius: 999px; }}
    .sym-q {{ font-size: 0.78rem; color: var(--muted); margin-bottom: 0.52rem; }}
    .pill-group {{ display: inline-flex; gap: 0.4rem; }}
    .pill-opt {{
      display: inline-flex; align-items: center; gap: 0.3rem;
      padding: 0.32rem 0.88rem; border-radius: 8px; border: 1px solid #cbd5e1;
      background: #fff; color: #334155; font-size: 0.82rem; font-weight: 700;
      cursor: pointer; transition: all 0.14s ease;
    }}
    .pill-opt input {{ display: none; }}
    .pill-opt:has(input:checked) {{ background: var(--primary); border-color: var(--primary); color: #fff; }}

    .slider-box {{ background: #fafcfe; border: 1px solid #e6eef4; border-radius: 13px; padding: 0.85rem 1rem; margin-bottom: 0.75rem; }}
    .slider-box label {{ display: flex; justify-content: space-between; font-size: 0.9rem; font-weight: 700; margin-bottom: 0.45rem; }}
    .slider-box input[type="range"] {{ width: 100%; accent-color: var(--primary); }}

    /* Results */
    .fairness-note {{
      display: none; background: #eff6ff; border: 1px solid #bfdbfe; color: #1e3a8a;
      border-radius: 12px; padding: 0.8rem 1rem; font-size: 0.84rem; margin-bottom: 0.9rem;
    }}
    .fairness-note.show {{ display: block; }}
    .alert-box {{ border-radius: 18px; padding: 1.5rem 1.7rem; margin-bottom: 1.25rem; display: flex; justify-content: space-between; align-items: center; gap: 1.2rem; flex-wrap: wrap; }}
    .alert-high {{ background: #fff1f2; border: 2px solid #fecdd3; border-left: 7px solid var(--rose); color: #881337; }}
    .alert-low {{ background: #f0fdf4; border: 2px solid #bbf7d0; border-left: 7px solid var(--emerald); color: #14532d; }}
    .score-pill {{ padding: 0.9rem 1.5rem; border-radius: 16px; text-align: center; min-width: 155px; }}
    .score-pill.high {{ background: rgba(225, 29, 72, 0.1); border: 2px solid #fda4af; color: var(--rose); }}
    .score-pill.low {{ background: rgba(5, 150, 105, 0.1); border: 2px solid #a7f3d0; color: var(--emerald); }}
    .score-pill .big {{ font-size: 2.3rem; font-weight: 900; line-height: 1.05; }}

    .viz-grid {{ display: grid; grid-template-columns: 5fr 7fr; gap: 1.5rem; align-items: center; margin-bottom: 1.35rem; }}
    @media (max-width: 820px) {{ .viz-grid {{ grid-template-columns: 1fr; }} }}
    .viz-card {{ background: #f8fbfd; border: 1px solid var(--border); border-radius: 16px; padding: 1.15rem 1.25rem; }}
    .consensus-row {{ display: grid; grid-template-columns: 195px 1fr 56px; align-items: center; gap: 0.7rem; margin: 0.65rem 0; font-size: 0.84rem; }}
    .bar-track {{ height: 14px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }}
    .bar-fill {{ height: 100%; border-radius: 999px; transition: width 0.35s ease; }}

    .cards-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin: 1rem 0 1.2rem; }}
    .cards-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin-top: 1.2rem; }}
    @media (max-width: 900px) {{ .cards-4 {{ grid-template-columns: repeat(2, 1fr); }} .cards-3 {{ grid-template-columns: 1fr; }} }}
    @media (max-width: 540px) {{ .cards-4 {{ grid-template-columns: 1fr; }} }}
    .info-card {{ background: #fff; border: 1px solid var(--border); border-radius: 16px; padding: 1.25rem; box-shadow: 0 6px 16px rgba(15, 38, 52, 0.06); }}
    .info-card h4 {{ font-size: 0.98rem; font-weight: 800; color: var(--primary); margin-bottom: 0.35rem; }}
    .info-card p {{ font-size: 0.83rem; color: #4b6172; }}

    /* Services Banner */
    .services-banner {{
      background: linear-gradient(135deg, #6096b4 0%, #3d6d89 100%);
      border-radius: 26px; padding: 2.2rem; color: #fff;
      box-shadow: 0 14px 30px -10px rgba(39, 90, 117, 0.28); margin-bottom: 1.5rem;
    }}

    /* Tables & KPI */
    .kpi-row {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.9rem; margin: 1rem 0 1.2rem; }}
    @media (max-width: 720px) {{ .kpi-row {{ grid-template-columns: repeat(2, 1fr); }} }}
    .kpi-tile {{ background: #f8fbfd; border: 1px solid var(--border); border-radius: 14px; padding: 1rem; text-align: center; }}
    .kpi-num {{ font-size: 1.75rem; font-weight: 800; color: var(--primary-dark); }}
    .kpi-lbl {{ font-size: 0.72rem; font-weight: 800; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; margin-top: 0.2rem; }}

    .table-wrap {{ overflow-x: auto; border: 1px solid var(--border); border-radius: 14px; }}
    table {{ width: 100%; border-collapse: collapse; background: #fff; }}
    th, td {{ padding: 0.74rem 0.95rem; text-align: left; border-bottom: 1px solid #e6eef4; font-size: 0.86rem; }}
    th {{ background: #f1f6f9; font-weight: 800; color: var(--primary-dark); }}
    tr:last-child td {{ border-bottom: none; }}
    tr:hover td {{ background: #f9fcfe; }}

    /* Form Controls on Booking / Batch */
    .field {{ margin-bottom: 0.9rem; }}
    .field label {{ display: block; font-size: 0.84rem; font-weight: 700; margin-bottom: 0.28rem; }}
    .field input, .field select, .field textarea {{
      width: 100%; padding: 0.62rem 0.85rem; border: 1px solid #cbd5e1; border-radius: 10px;
      font-family: inherit; font-size: 0.88rem; color: var(--primary-dark); background: #fff;
    }}
    .book-grid {{ display: grid; grid-template-columns: 7fr 4.3fr; gap: 1.5rem; align-items: start; }}
    @media (max-width: 860px) {{ .book-grid {{ grid-template-columns: 1fr; }} }}
    .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0.9rem; }}
    @media (max-width: 580px) {{ .two-col {{ grid-template-columns: 1fr; }} }}

    .subtabs {{ display: inline-flex; gap: 0.35rem; background: #f1f6f9; padding: 0.25rem; border-radius: 11px; margin-bottom: 1rem; }}
    .subtab {{ border: none; background: transparent; padding: 0.42rem 0.95rem; border-radius: 8px; font-family: inherit; font-weight: 700; font-size: 0.82rem; color: #4b6577; cursor: pointer; }}
    .subtab.active {{ background: #fff; color: var(--primary); box-shadow: 0 2px 6px rgba(0,0,0,0.06); }}

    footer {{ text-align: center; font-size: 0.82rem; color: var(--muted); padding: 1.4rem 0 0.4rem; border-top: 1px solid var(--border); margin-top: 1.8rem; line-height: 1.65; }}
    .toast {{
      background: #dcfce7; border: 1px solid #86efac; color: #14532d;
      padding: 0.85rem 1rem; border-radius: 12px; font-size: 0.88rem; margin-top: 0.9rem; display: none;
    }}
    .toast.warn {{ background: #fef3c7; border-color: #fcd34d; color: #78350f; }}
    .toast.err {{ background: #ffe4e6; border-color: #fda4af; color: #9f1239; }}
    .toast.show {{ display: block; }}
  </style>
</head>
<body>
  <div class="container">
    <!-- Top Navbar -->
    <header class="navbar">
      <div class="brand">
        <span style="font-size:1.5rem;">🏥</span>
        <span>NeuroDiab</span>
        <span class="brand-pill">AI Diagnostics</span>
      </div>
      <nav class="nav-tabs" id="nav-tabs">
        <button class="nav-tab active" data-tab="home" onclick="switchTab('home')">🏠 Home &amp; Screening</button>
        <button class="nav-tab" data-tab="models" onclick="switchTab('models')">📊 Model Accuracy</button>
        <button class="nav-tab" data-tab="batch" onclick="switchTab('batch')">📁 Batch Screening</button>
        <button class="nav-tab" data-tab="consult" onclick="switchTab('consult')">📅 Book Consultation</button>
      </nav>
      <button class="btn btn-primary" onclick="switchTab('consult')">📅 Book Consult</button>
    </header>

    <!-- PAGE 1: HOME & SCREENING -->
    <main id="page-home" class="page active">
      <section class="hero-grid">
        <div class="hero-card">
          <div>
            <div class="eyebrow">● Live 4-Model Client-Side Diabetes Screening</div>
            <h1 class="hero-title">Advanced AI Diagnostics<br/>for a Healthy Lifestyle</h1>
            <p class="hero-sub">
              Check early diabetes warning signs right in your browser using our trained Artificial Neural Network, SVM, Logistic Regression, and Decision Tree models — no server or login required.
            </p>
            <div class="hero-actions">
              <button class="btn btn-primary" onclick="loadPreset('high', true)">▶ Try High-Risk Demo</button>
              <button class="btn" onclick="switchTab('models')">📊 Compare 6 AI Models</button>
              <button class="btn" onclick="switchTab('batch')">📁 Batch Check</button>
            </div>
          </div>
          <div class="metric-ribbon">
            <div><div class="metric-num">520</div><div class="metric-lbl">Clinical Records</div></div>
            <div><div class="metric-num">100%</div><div class="metric-lbl">Top Hold-Out Recall</div></div>
            <div><div class="metric-num">4 Live</div><div class="metric-lbl">In-Browser Models</div></div>
            <div><div class="metric-num">Instant</div><div class="metric-lbl">Risk Breakdown</div></div>
          </div>
        </div>

        <aside class="doctor-card">
          <div class="online-pill">● 2,500+ Clinical Verifications</div>
          <div class="avatar-circle">
            <img src="data:image/jpeg;base64,{doctor_b64}" alt="Dr. Anbu Chelvan, MD" />
          </div>
          <div class="doc-name">Dr. Anbu Chelvan, MD</div>
          <div class="doc-role">Chief Endocrinologist &amp; Clinical AI Advisor</div>
          <div class="doc-quote"><i>"Early detection of glycemic symptoms makes a real difference. When spotted early, diabetes risk can often be managed or turned around."</i></div>
          <button class="btn" style="width:100%;" onclick="switchTab('consult')">Schedule Review with Dr. Anbu</button>
        </aside>
      </section>

      <!-- Filter Bar -->
      <section class="filter-bar">
        <div class="filter-title">⚡ Quick Diagnostic Setup &amp; Filter Bar</div>
        <div class="filter-grid">
          <div class="filter-field">
            <label for="flt-domain">Symptom Domain</label>
            <select id="flt-domain" onchange="setDomain(this.value)">
              <option>All Symptom Domains</option>
              <option>Kidneys &amp; Fluid</option>
              <option>Metabolic &amp; Heart</option>
              <option>Cellular Energy</option>
              <option>Vision &amp; Sensory</option>
              <option>Nerves &amp; Muscle</option>
              <option>Skin &amp; Healing</option>
            </select>
          </div>
          <div class="filter-field">
            <label for="flt-model">Primary AI Model</label>
            <select id="flt-model" onchange="evaluatePatient()">
              <option value="ann">Neural Network (ANN / MLP)</option>
              <option value="svm">Support Vector Machine (SVM)</option>
              <option value="lr">Logistic Regression</option>
              <option value="dt">Decision Tree Classifier</option>
            </select>
          </div>
          <div class="filter-field">
            <label for="flt-age">Age Preset</label>
            <select id="flt-age">
              <option value="">Keep Current Age</option>
              <option value="26">Young Adult (26)</option>
              <option value="45">Middle-Aged (45)</option>
              <option value="66">Senior (66)</option>
            </select>
          </div>
          <div class="filter-field">
            <label for="flt-gender">Sex Preset</label>
            <select id="flt-gender">
              <option value="">Keep Current Sex</option>
              <option value="Male">Male</option>
              <option value="Female">Female</option>
            </select>
          </div>
          <button class="btn" style="height:40px;" onclick="applyFilters()">🔍 Apply Filters</button>
        </div>
      </section>

      <!-- Organ Category Circles -->
      <section>
        <div class="section-head">
          <h2>Clinical Symptom Domains</h2>
          <p>Click any organ category to highlight or focus its warning signs below</p>
        </div>
        <div class="organ-grid" id="organ-grid"></div>
      </section>

      <!-- Symptom Questionnaire -->
      <section class="panel" id="questionnaire-panel">
        <div class="panel-header">
          <div>
            <h2 style="font-size:1.38rem; font-weight:800;">🩺 Patient Symptom Screening Assessment</h2>
            <p style="font-size:0.87rem; color:var(--muted);">Answer in plain yes/no terms or tap a quick example profile. Risk updates live as you pick.</p>
          </div>
          <div class="count-badge">
            <div class="lbl">Symptoms Marked Yes</div>
            <div class="val" id="yes-count">0 of 14</div>
          </div>
        </div>

        <div style="font-size:0.84rem; font-weight:800; margin-bottom:0.45rem;">⚡ Quick Example Profiles</div>
        <div class="preset-row">
          <button class="chip chip-red" onclick="loadPreset('high')">🔴 High-Risk</button>
          <button class="chip chip-green" onclick="loadPreset('healthy')">🟢 Healthy</button>
          <button class="chip chip-amber" onclick="loadPreset('female')">🟡 Atypical Female</button>
          <button class="chip chip-purple" onclick="loadPreset('senior')">🟣 Senior Nerve Signs</button>
          <button class="chip" onclick="loadPreset('random')">🎲 Randomize</button>
          <button class="chip" onclick="loadPreset('reset')">🔄 Reset</button>
        </div>

        <div class="domain-banner" id="domain-banner">
          <span>🔎 Highlighting domain: <b id="domain-banner-name"></b></span>
          <div style="display:flex; align-items:center; gap:0.8rem; flex-wrap:wrap;">
            <label style="display:inline-flex; align-items:center; gap:0.35rem; font-weight:600; cursor:pointer;">
              <input type="checkbox" id="only-domain-chk" onchange="renderDomainFilter()" /> Show only this domain
            </label>
            <button class="btn" style="padding:0.34rem 0.75rem; font-size:0.78rem;" onclick="setDomain('All Symptom Domains')">Clear Filter</button>
          </div>
        </div>

        <div class="form-grid" id="form-grid">
          <div id="col-left">
            <div class="col-heading">👤 Demographics &amp; Key Vitals</div>
            <div class="slider-box">
              <label for="inp-age"><span>Patient Age (Years)</span><span id="age-display" style="color:var(--primary); font-weight:800;">42</span></label>
              <input type="range" id="inp-age" min="15" max="90" value="42" oninput="document.getElementById('age-display').innerText=this.value; evaluatePatient();" />
            </div>
            <div class="symptom-item">
              <div class="sym-top">Biological Sex</div>
              <div class="pill-group">
                <label class="pill-opt"><input type="radio" name="Gender" value="Male" checked onchange="evaluatePatient()" /> Male</label>
                <label class="pill-opt"><input type="radio" name="Gender" value="Female" onchange="evaluatePatient()" /> Female</label>
              </div>
            </div>
            <div id="left-obesity"></div>
            <div class="col-heading">💧 Fluid, Thirst &amp; Energy Signs</div>
            <div id="left-symptoms"></div>
          </div>

          <div id="col-right">
            <div class="col-heading">⚡ Vision, Mood &amp; Nerve Signs</div>
            <div id="right-nerves"></div>
            <div class="col-heading">🩹 Skin, Healing &amp; Hair Signs</div>
            <div id="right-skin"></div>
          </div>
        </div>

        <div style="margin-top:1rem;">
          <button class="btn btn-primary" style="width:100%; padding:0.85rem; font-size:1rem;" onclick="evaluatePatient(true)">
            🚀 Calculate AI Risk Assessment &amp; Recommendations
          </button>
        </div>
      </section>

      <!-- Results Panel -->
      <section class="panel" id="results-panel">
        <h3 style="font-size:1.3rem; font-weight:800; margin-bottom:0.8rem;">📋 AI Risk Stratification &amp; Multi-Model Consensus</h3>
        <div class="fairness-note" id="fairness-note">
          <b>ℹ️ Dataset fairness note:</b> In the public UCI training dataset, most female records were labeled positive. Because of that skew, some models assign higher baseline risk to female profiles even with zero symptoms. Always confirm with a Fasting Plasma Glucose or HbA1c blood test.
        </div>

        <div class="alert-box alert-low" id="alert-box">
          <div style="flex:1; min-width:250px;">
            <div id="res-kicker" style="font-size:0.8rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;"></div>
            <div id="res-title" style="font-size:1.6rem; font-weight:800; margin:0.2rem 0;"></div>
            <div id="res-body" style="font-size:0.92rem; line-height:1.55;"></div>
          </div>
          <div class="score-pill low" id="score-pill">
            <div id="score-pill-top" style="font-size:0.7rem; font-weight:800; text-transform:uppercase;"></div>
            <div class="big" id="score-pill-val">--%</div>
            <div id="score-pill-sub" style="font-size:0.72rem; font-weight:700;"></div>
          </div>
        </div>

        <div class="viz-grid">
          <div class="viz-card" style="text-align:center;">
            <div style="font-weight:800; font-size:0.96rem; margin-bottom:0.4rem;">🎯 Risk Probability Dial</div>
            <div id="gauge-model-lbl" style="font-size:0.78rem; color:var(--muted); margin-bottom:0.35rem;"></div>
            <svg viewBox="0 0 260 155" width="100%" style="max-width:300px;">
              <path d="M 30 130 A 100 100 0 0 1 230 130" fill="none" stroke="#e2e8f0" stroke-width="22" stroke-linecap="round" />
              <path d="M 30 130 A 100 100 0 0 1 78 44" fill="none" stroke="rgba(5,150,105,0.28)" stroke-width="22" />
              <path d="M 78 44 A 100 100 0 0 1 182 44" fill="none" stroke="rgba(217,119,6,0.28)" stroke-width="22" />
              <path d="M 182 44 A 100 100 0 0 1 230 130" fill="none" stroke="rgba(225,29,72,0.28)" stroke-width="22" />
              <path id="gauge-arc" d="M 30 130 A 100 100 0 0 1 30 130" fill="none" stroke="#059669" stroke-width="22" stroke-linecap="round" />
              <text id="gauge-text" x="130" y="122" text-anchor="middle" font-size="34" font-weight="800" fill="#16384c">0.0%</text>
              <text x="130" y="143" text-anchor="middle" font-size="11" font-weight="600" fill="#64748b">Estimated Positive Probability</text>
            </svg>
          </div>
          <div class="viz-card">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem; margin-bottom:0.5rem;">
              <div style="font-weight:800; font-size:0.96rem;">⚖️ Live 4-Model Consensus</div>
              <span id="consensus-badge" style="font-size:0.78rem; font-weight:800; padding:0.2rem 0.65rem; border-radius:999px; background:#eaf3f8; color:var(--primary);"></span>
            </div>
            <div id="consensus-bars"></div>
          </div>
        </div>

        <h4 style="font-size:1rem; font-weight:800; margin-bottom:0.4rem;">🩺 Recommended Next Steps</h4>
        <div class="cards-3">
          <div class="info-card"><h4>🩸 1. Lab Confirmation</h4><p>Ask a doctor for a <b>Fasting Plasma Glucose (FPG)</b> or <b>HbA1c</b> test. Normal HbA1c is below 5.7%; 5.7%–6.4% flags prediabetes.</p></div>
          <div class="info-card"><h4>📝 2. 3-Day Symptom Log</h4><p>Note thirst spikes, nighttime urination, and energy dips over 3 days to give your physician clear real-life context.</p></div>
          <div class="info-card"><h4>🥗 3. Everyday Habits</h4><p>Swap sugary drinks for water, favor fiber-rich meals, and take a relaxed 15-minute walk after meals to steady blood sugar.</p></div>
        </div>

        <div style="display:flex; flex-wrap:wrap; gap:0.7rem; align-items:center;">
          <button class="btn" onclick="downloadSummary()">📥 Download Doctor Summary (.txt)</button>
          <button class="btn btn-primary" onclick="switchTab('consult')">📅 Book Doctor Review</button>
          <span style="font-size:0.8rem; color:var(--muted);">Bring this summary sheet to discuss your symptoms with a physician.</span>
        </div>
      </section>

      <!-- Services Banner -->
      <section class="services-banner">
        <h2 style="font-size:1.85rem; font-weight:800; margin-bottom:0.35rem;">World-Class Diagnostic Intelligence for You &amp; Your Loved Ones</h2>
        <p style="font-size:0.94rem; color:#e6f0f5; max-width:720px;">Transparent model benchmarks, plain-language symptom guidance, and instant offline/online access in one portal.</p>
        <div class="cards-4">
          <div class="info-card"><h4>🖥️ Neural Risk AI</h4><p>Multi-Layer Perceptron (ANN) paired with SVM, Logistic Regression, and Decision Tree running live in your browser.</p></div>
          <div class="info-card"><h4>🧪 Laboratory Guidance</h4><p>Clear references for Fasting Plasma Glucose, HbA1c, and OGTT confirmation tests with your doctor.</p></div>
          <div class="info-card"><h4>⚠️ Early Warning Focus</h4><p>Highlights key signs like frequent urination, constant thirst, and unexplained weight loss.</p></div>
          <div class="info-card"><h4>🥗 Metabolic Care</h4><p>Practical everyday suggestions covering hydration, balanced meals, movement, and follow-up timing.</p></div>
        </div>
      </section>
    </main>

    <!-- PAGE 2: MODEL ACCURACY -->
    <main id="page-models" class="page">
      <section class="panel">
        <h2 style="font-size:1.5rem; font-weight:800; margin-bottom:0.35rem;">📊 Model Accuracy &amp; Comparative Benchmarks</h2>
        <p style="font-size:0.9rem; color:var(--muted); margin-bottom:1rem;">Evaluated across 520 UCI Early Stage Diabetes records using a grouped hold-out split (N=114) and Stratified Grouped 5-Fold Cross-Validation.</p>

        <div class="kpi-row">
          <div class="kpi-tile"><div class="kpi-num">520</div><div class="kpi-lbl">Total Records (251 Unique)</div></div>
          <div class="kpi-tile"><div class="kpi-num" id="kpi-best-acc">95.6%</div><div class="kpi-lbl">Top Hold-Out Accuracy</div></div>
          <div class="kpi-tile"><div class="kpi-num" id="kpi-best-rec">100.0%</div><div class="kpi-lbl">Top Sensitivity (Recall)</div></div>
          <div class="kpi-tile"><div class="kpi-num" id="kpi-best-auc">0.9940</div><div class="kpi-lbl">Top ROC-AUC (SVM)</div></div>
        </div>

        <div class="subtabs">
          <button class="subtab active" id="st-holdout" onclick="switchBenchTab('holdout')">Held-Out Test Split (N=114)</button>
          <button class="subtab" id="st-cv" onclick="switchBenchTab('cv')">Grouped 5-Fold CV</button>
        </div>

        <div id="bench-holdout">
          <div class="table-wrap"><table><thead><tr><th>Model</th><th>Accuracy</th><th>Precision</th><th>Sensitivity (Recall)</th><th>Specificity</th><th>F1-Score</th><th>ROC-AUC</th></tr></thead><tbody id="bench-tbody"></tbody></table></div>
          <div style="margin-top:1.1rem; display:flex; align-items:center; gap:0.7rem; flex-wrap:wrap;">
            <label for="bench-metric-sel" style="font-size:0.86rem; font-weight:700;">Visualize Metric:</label>
            <select id="bench-metric-sel" onchange="renderBenchChart()" style="padding:0.45rem 0.7rem; border-radius:9px; border:1px solid #cbd5e1; font-family:inherit; font-weight:600;">
              <option value="accuracy">Accuracy</option>
              <option value="recall_sensitivity">Sensitivity (Recall)</option>
              <option value="precision">Precision</option>
              <option value="specificity">Specificity</option>
              <option value="f1_score">F1-Score</option>
              <option value="roc_auc">ROC-AUC</option>
            </select>
          </div>
          <div class="viz-card" style="margin-top:0.8rem;" id="bench-bars"></div>
        </div>

        <div id="bench-cv" style="display:none;">
          <div class="table-wrap"><table><thead><tr><th>Model</th><th>Accuracy (Mean ± SD)</th><th>Precision</th><th>Recall</th><th>F1-Score</th><th>ROC-AUC</th></tr></thead><tbody id="cv-tbody"></tbody></table></div>
        </div>

        <div style="margin-top:1.4rem;">
          <button class="btn btn-primary" onclick="switchTab('home')">⬅️ Back to Home &amp; Screening</button>
        </div>
      </section>
    </main>

    <!-- PAGE 3: BATCH SCREENING -->
    <main id="page-batch" class="page">
      <section class="panel">
        <h2 style="font-size:1.5rem; font-weight:800; margin-bottom:0.35rem;">📁 Batch Patient Screening</h2>
        <p style="font-size:0.9rem; color:var(--muted); margin-bottom:1.1rem;">Upload a CSV file containing patient records or run a 10-patient demo cohort using any of the 4 live in-browser models.</p>

        <div style="display:flex; flex-wrap:wrap; gap:0.75rem; align-items:end; margin-bottom:1rem;">
          <div class="field" style="margin:0; min-width:220px;">
            <label for="batch-model-sel">Classifier</label>
            <select id="batch-model-sel">
              <option value="ann">Neural Network (ANN / MLP)</option>
              <option value="svm">Support Vector Machine (SVM)</option>
              <option value="lr">Logistic Regression</option>
              <option value="dt">Decision Tree Classifier</option>
            </select>
          </div>
          <div class="field" style="margin:0; min-width:230px;">
            <label for="csv-upload">Upload Patient CSV</label>
            <input type="file" id="csv-upload" accept=".csv" onchange="handleCsvUpload(event)" />
          </div>
          <button class="btn btn-primary" onclick="loadSampleCohort()">🧪 Run 10-Patient Demo</button>
          <button class="btn" onclick="downloadTemplateCsv()">📄 CSV Template</button>
          <button class="btn" id="btn-dl-scored" style="display:none;" onclick="downloadScoredCsv()">📥 Download Scored CSV</button>
        </div>

        <div class="toast" id="batch-msg"></div>

        <div id="batch-results" style="display:none;">
          <div class="kpi-row">
            <div class="kpi-tile"><div class="kpi-num" id="b-tot">0</div><div class="kpi-lbl">Total Screened</div></div>
            <div class="kpi-tile"><div class="kpi-num" id="b-pos" style="color:var(--rose);">0</div><div class="kpi-lbl">Elevated Risk</div></div>
            <div class="kpi-tile"><div class="kpi-num" id="b-neg" style="color:var(--emerald);">0</div><div class="kpi-lbl">Low / Normal</div></div>
            <div class="kpi-tile"><div class="kpi-num" id="b-rate" style="color:var(--primary);">0%</div><div class="kpi-lbl">Positive Share</div></div>
          </div>
          <div class="table-wrap"><table><thead><tr><th>#</th><th>Age</th><th>Sex</th><th>Frequent Urination</th><th>Excessive Thirst</th><th>Weight Loss</th><th>Risk %</th><th>Result</th></tr></thead><tbody id="batch-tbody"></tbody></table></div>
        </div>

        <div style="margin-top:1.4rem;">
          <button class="btn btn-primary" onclick="switchTab('home')">⬅️ Back to Home &amp; Screening</button>
        </div>
      </section>
    </main>

    <!-- PAGE 4: BOOK CONSULTATION -->
    <main id="page-consult" class="page">
      <div style="margin-bottom:0.85rem;">
        <h2 style="font-size:1.55rem; font-weight:800;">📅 Schedule a Specialist Consultation</h2>
        <p style="color:var(--muted); font-size:0.92rem;">Book an in-clinic or virtual follow-up to review your screening summary and plan confirmatory blood tests.</p>
      </div>
      <div class="book-grid">
        <section class="panel">
          <h3 style="font-size:1.15rem; font-weight:800; margin-bottom:1rem;">Patient &amp; Appointment Details</h3>
          <div class="field"><label for="app-name">Patient Full Name</label><input id="app-name" type="text" placeholder="e.g. Priya Sharma" /></div>
          <div class="field"><label for="app-contact">Phone Number or Email</label><input id="app-contact" type="text" placeholder="e.g. +91 98765 43210 or name@example.com" /></div>
          <div class="two-col">
            <div class="field">
              <label for="app-spec">Select Specialist</label>
              <select id="app-spec" onchange="renderSpecialistCard()">
                <option value="anbu">Dr. Anbu Chelvan, MD (Chief Endocrinologist)</option>
                <option value="marcus">Dr. Marcus Wright, MD (Preventive Diabetology)</option>
                <option value="elena">Dr. Elena Rostova, MD (Metabolic Health &amp; Nutrition)</option>
              </select>
            </div>
            <div class="field">
              <label for="app-mode">Consultation Mode</label>
              <select id="app-mode">
                <option>In-Clinic Visit</option>
                <option>Video Telehealth Consultation</option>
              </select>
            </div>
          </div>
          <div class="two-col">
            <div class="field"><label for="app-date">Preferred Date</label><input id="app-date" type="date" /></div>
            <div class="field">
              <label for="app-time">Preferred Time Slot</label>
              <select id="app-time">
                <option>09:00 AM – 10:00 AM</option>
                <option>11:30 AM – 12:30 PM</option>
                <option>02:00 PM – 03:00 PM</option>
                <option>04:30 PM – 05:30 PM</option>
              </select>
            </div>
          </div>
          <div class="field">
            <label style="display:inline-flex; align-items:center; gap:0.45rem; font-weight:600; cursor:pointer;">
              <input type="checkbox" id="app-attach" checked style="width:auto;" /> Attach my latest NeuroDiab symptom screening summary
            </label>
          </div>
          <div class="field"><label for="app-notes">Additional Notes (Optional)</label><textarea id="app-notes" rows="2" placeholder="Recent HbA1c/FPG readings, family history, etc."></textarea></div>
          <button class="btn btn-primary" style="width:100%; padding:0.8rem;" onclick="confirmBooking()">✅ Confirm Consultation Request</button>
          <div class="toast" id="book-toast"></div>
          <button class="btn" id="btn-book-dl" style="margin-top:0.7rem; display:none;" onclick="downloadSummary()">📥 Download Attached Screening Summary (.txt)</button>
        </section>

        <aside class="doctor-card" id="consult-doc-card"></aside>
      </div>
      <div style="margin-top:1rem;">
        <button class="btn btn-primary" onclick="switchTab('home')">⬅️ Back to Home &amp; Screening</button>
      </div>
    </main>

    <footer>
      <b>NeuroDiab Specialist AI Diagnostics</b> • Early Diabetes Risk Prediction System<br />
      <i>Preliminary screening prototype only — always confirm with a qualified doctor and laboratory blood tests (FPG / HbA1c).</i>
    </footer>
  </div>

  <script>
    const SITE_DATA = {bundle_json};

    const SYMPTOMS = [
      {{ key: 'Obesity', group: 'left-obesity', name: 'Significant Overweight (BMI ≥ 30)', domain: 'Metabolic & Heart', q: 'Has a doctor noted a BMI of 30 or above, or significant weight gain around the waist?' }},
      {{ key: 'Polyuria', group: 'left-symptoms', name: 'Frequent Urination', domain: 'Kidneys & Fluid', q: 'Do you need to pee much more often than usual, especially waking up at night?' }},
      {{ key: 'Polydipsia', group: 'left-symptoms', name: 'Excessive or Constant Thirst', domain: 'Metabolic & Heart', q: 'Do you feel thirsty even right after drinking water?' }},
      {{ key: 'sudden weight loss', group: 'left-symptoms', name: 'Sudden Unexplained Weight Loss', domain: 'Metabolic & Heart', q: 'Have you lost weight noticeably without changing your diet or exercise?' }},
      {{ key: 'Polyphagia', group: 'left-symptoms', name: 'Persistent Hunger', domain: 'Cellular Energy', q: 'Do you still feel very hungry shortly after eating a full meal?' }},
      {{ key: 'weakness', group: 'left-symptoms', name: 'Constant Fatigue & Weakness', domain: 'Cellular Energy', q: 'Do you feel drained or unusually tired even after resting well?' }},
      {{ key: 'visual blurring', group: 'right-nerves', name: 'Blurry Vision', domain: 'Vision & Sensory', q: 'Does your eyesight blur or shift in focus at times during the day?' }},
      {{ key: 'partial paresis', group: 'right-nerves', name: 'Numbness, Tingling or Weakness', domain: 'Nerves & Muscle', q: 'Do you notice pins-and-needles, numbness, or weak spots in your limbs?' }},
      {{ key: 'muscle stiffness', group: 'right-nerves', name: 'Stiff or Cramping Muscles', domain: 'Nerves & Muscle', q: 'Do your muscles feel tight, stiff, or prone to cramping during daily tasks?' }},
      {{ key: 'Irritability', group: 'right-nerves', name: 'Unusual Irritability or Mood Swings', domain: 'Vision & Sensory', q: 'Have you noticed quicker frustration or sudden shifts in mood?' }},
      {{ key: 'delayed healing', group: 'right-skin', name: 'Slow-Healing Cuts & Scratches', domain: 'Skin & Healing', q: 'Do small cuts or scrapes take much longer than usual to close up?' }},
      {{ key: 'Genital thrush', group: 'right-skin', name: 'Recurring Yeast / Thrush Infections', domain: 'Skin & Healing', q: 'Have you had recurring itching, soreness, or yeast infections?' }},
      {{ key: 'Itching', group: 'right-skin', name: 'Persistent Skin Itchiness', domain: 'Skin & Healing', q: 'Does your skin often feel dry, irritated, or persistently itchy?' }},
      {{ key: 'Alopecia', group: 'right-skin', name: 'Hair Thinning or Patchy Loss', domain: 'Skin & Healing', q: 'Have you noticed unusual hair shedding or thinning patches?' }},
    ];

    const FEATURE_ORDER = [
      'Polyuria', 'Polydipsia', 'sudden weight loss', 'weakness', 'Polyphagia',
      'Genital thrush', 'visual blurring', 'Itching', 'Irritability', 'delayed healing',
      'partial paresis', 'muscle stiffness', 'Alopecia', 'Obesity'
    ];

    const ORGANS = [
      ['Kidneys & Fluid', '💧', 'Frequent urination & fluid balance'],
      ['Metabolic & Heart', '🫀', 'Thirst, weight loss & BMI'],
      ['Cellular Energy', '🫁', 'Fatigue, weakness & hunger'],
      ['Vision & Sensory', '👁️', 'Blurry vision & mood shifts'],
      ['Nerves & Muscle', '🧠', 'Tingling, numbness & stiffness'],
      ['Skin & Healing', '🩹', 'Slow healing, itching & thrush'],
    ];

    const SPECIALISTS = {{
      anbu: {{
        name: 'Dr. Anbu Chelvan, MD',
        role: 'Chief Endocrinologist & Clinical AI Advisor',
        badge: 'Available Today',
        usePhoto: true,
        items: ['Early Glycemic Risk Assessment', 'Prediabetes Reversal & Prevention', 'Fasting Glucose & HbA1c Review', 'AI-Assisted Symptom Triage']
      }},
      marcus: {{
        name: 'Dr. Marcus Wright, MD',
        role: 'Senior Diabetologist & Clinical Lead',
        badge: 'Specialist On-Call',
        emoji: '👨‍⚕️',
        items: ['Metabolic Syndrome Management', 'Neuropathy & Early Nerve Screening', 'Long-Term Glucose Monitoring', 'Preventive Cardiac-Metabolic Care']
      }},
      elena: {{
        name: 'Dr. Elena Rostova, MD',
        role: 'Metabolic Health & Lifestyle Specialist',
        badge: 'Accepting Consults',
        emoji: '👩‍⚕️',
        items: ['Low-Glycemic Nutrition Planning', 'Insulin Sensitivity Coaching', 'Sustainable Weight Management', 'Post-Meal Exercise Protocols']
      }}
    }};

    let activeDomain = 'All Symptom Domains';
    let lastBatchRows = [];

    // Build Organ Cards
    const organGrid = document.getElementById('organ-grid');
    ORGANS.forEach(([name, icon, desc]) => {{
      const el = document.createElement('div');
      el.className = 'organ-card';
      el.dataset.domain = name;
      el.onclick = () => {{ setDomain(name); document.getElementById('questionnaire-panel').scrollIntoView({{ behavior: 'smooth' }}); }};
      el.innerHTML = `<div class="organ-icon">${{icon}}</div><div class="organ-name">${{name}}</div><div class="organ-desc">${{desc}}</div><button class="btn" style="width:100%; padding:0.35rem 0.6rem; font-size:0.78rem;">Explore</button>`;
      organGrid.appendChild(el);
    }});

    // Build Symptom Inputs
    SYMPTOMS.forEach(s => {{
      const wrap = document.createElement('div');
      wrap.className = 'symptom-item';
      wrap.dataset.domain = s.domain;
      wrap.innerHTML = `
        <div class="sym-top"><span>${{s.name}}</span><span class="tag">${{s.domain}}</span></div>
        <div class="sym-q">${{s.q}}</div>
        <div class="pill-group">
          <label class="pill-opt"><input type="radio" name="${{s.key}}" value="No" checked onchange="evaluatePatient()" /> No</label>
          <label class="pill-opt"><input type="radio" name="${{s.key}}" value="Yes" onchange="evaluatePatient()" /> Yes</label>
        </div>`;
      document.getElementById(s.group).appendChild(wrap);
    }});

    // Tab Navigation
    function switchTab(id) {{
      document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
      document.querySelectorAll('.nav-tab').forEach(t => t.classList.toggle('active', t.dataset.tab === id));
      document.getElementById('page-' + id).classList.add('active');
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    function setDomain(domain) {{
      activeDomain = domain;
      document.getElementById('flt-domain').value = domain;
      document.querySelectorAll('.organ-card').forEach(c => {{
        const on = c.dataset.domain === domain;
        c.classList.toggle('active', on);
        c.querySelector('button').innerText = on ? 'Active ✓' : 'Explore';
        c.querySelector('button').className = on ? 'btn btn-primary' : 'btn';
      }});
      const banner = document.getElementById('domain-banner');
      if (domain === 'All Symptom Domains') {{
        banner.classList.remove('show');
        document.getElementById('only-domain-chk').checked = false;
      }} else {{
        banner.classList.add('show');
        document.getElementById('domain-banner-name').innerText = domain;
      }}
      renderDomainFilter();
    }}

    function renderDomainFilter() {{
      const only = document.getElementById('only-domain-chk').checked && activeDomain !== 'All Symptom Domains';
      document.querySelectorAll('.symptom-item[data-domain]').forEach(el => {{
        const match = el.dataset.domain === activeDomain;
        el.classList.toggle('highlighted', activeDomain !== 'All Symptom Domains' && match);
        el.classList.toggle('hidden', only && !match);
      }});
    }}

    function applyFilters() {{
      const age = document.getElementById('flt-age').value;
      const gender = document.getElementById('flt-gender').value;
      if (age) {{
        document.getElementById('inp-age').value = age;
        document.getElementById('age-display').innerText = age;
      }}
      if (gender) {{
        const r = document.querySelector(`input[name="Gender"][value="${{gender}}"]`);
        if (r) r.checked = true;
      }}
      evaluatePatient(true);
    }}

    // Feature Encoding (exact sklearn ColumnTransformer order)
    function encodePatient(p) {{
      const normAge = (Number(p.Age) - SITE_DATA.scaler.mean) / SITE_DATA.scaler.scale;
      const x = [normAge];
      const g = String(p.Gender || 'Male').trim().toLowerCase();
      x.push(g === 'female' ? 1 : 0, g === 'female' ? 0 : 1);
      FEATURE_ORDER.forEach(k => {{
        const raw = String(p[k] ?? 'No').trim().toLowerCase();
        const isYes = ['yes', '1', 'true', 'y', 'positive'].includes(raw);
        x.push(isYes ? 0 : 1, isYes ? 1 : 0);
      }});
      return x;
    }}

    function sigmoid(z) {{
      return 1 / (1 + Math.exp(-Math.max(-500, Math.min(500, z))));
    }}

    function predictModel(modelKey, x) {{
      if (modelKey === 'ann') {{
        let h = x;
        const layers = SITE_DATA.models.ann.layers;
        for (let l = 0; l < layers.length; l++) {{
          const {{ w, b }} = layers[l];
          const next = new Array(b.length);
          for (let j = 0; j < b.length; j++) {{
            let sum = b[j];
            for (let i = 0; i < h.length; i++) sum += h[i] * w[i][j];
            next[j] = l < layers.length - 1 ? Math.max(0, sum) : sigmoid(sum);
          }}
          h = next;
        }}
        return h[0];
      }}
      if (modelKey === 'lr') {{
        const m = SITE_DATA.models.lr;
        let z = m.intercept;
        for (let i = 0; i < x.length; i++) z += x[i] * m.coef[i];
        return sigmoid(z);
      }}
      if (modelKey === 'dt') {{
        const nodes = SITE_DATA.models.dt.nodes;
        let cur = 0;
        while (nodes[cur].l !== -1) {{
          cur = x[nodes[cur].f] <= nodes[cur].t ? nodes[cur].l : nodes[cur].r;
        }}
        return nodes[cur].p;
      }}
      if (modelKey === 'svm') {{
        const m = SITE_DATA.models.svm;
        let dec = m.intercept;
        for (let s = 0; s < m.sv.length; s++) {{
          let sq = 0;
          const sv = m.sv[s];
          for (let i = 0; i < x.length; i++) {{
            const d = sv[i] - x[i];
            sq += d * d;
          }}
          dec += m.dual_coef[s] * Math.exp(-m.gamma * sq);
        }}
        return sigmoid(-(m.probA * dec + m.probB));
      }}
      return 0.5;
    }}

    function getCurrentPatient() {{
      const p = {{ Age: Number(document.getElementById('inp-age').value) }};
      const g = document.querySelector('input[name="Gender"]:checked');
      p.Gender = g ? g.value : 'Male';
      FEATURE_ORDER.forEach(k => {{
        const el = document.querySelector(`input[name="${{k}}"]:checked`);
        p[k] = el ? el.value : 'No';
      }});
      return p;
    }}

    function setGauge(pct) {{
      const angle = Math.PI * (1 - Math.max(0, Math.min(100, pct)) / 100);
      const r = 100, cx = 130, cy = 130;
      const ex = cx + r * Math.cos(angle);
      const ey = cy - r * Math.sin(angle);
      const arc = document.getElementById('gauge-arc');
      const color = pct >= 65 ? '#e11d48' : pct >= 35 ? '#d97706' : '#059669';
      arc.setAttribute('d', `M 30 130 A 100 100 0 0 1 ${{ex.toFixed(1)}} ${{ey.toFixed(1)}}`);
      arc.setAttribute('stroke', color);
      const txt = document.getElementById('gauge-text');
      txt.textContent = pct.toFixed(1) + '%';
      txt.setAttribute('fill', color);
    }}

    let latestState = null;

    function evaluatePatient(shouldScroll = false) {{
      const p = getCurrentPatient();
      const yesCount = FEATURE_ORDER.filter(k => p[k] === 'Yes').length;
      document.getElementById('yes-count').innerText = `${{yesCount}} of ${{FEATURE_ORDER.length}}`;

      const x = encodePatient(p);
      const activeKey = document.getElementById('flt-model').value;
      const modelName = SITE_DATA.models[activeKey].name;
      const prob = predictModel(activeKey, x);
      const pct = prob * 100;
      const isPos = prob >= 0.5;
      latestState = {{ p, modelName, prob, pct, isPos, time: new Date().toLocaleString() }};

      document.getElementById('fairness-note').classList.toggle('show', p.Gender === 'Female' && yesCount === 0);

      const box = document.getElementById('alert-box');
      const pill = document.getElementById('score-pill');
      box.className = 'alert-box ' + (isPos ? 'alert-high' : 'alert-low');
      pill.className = 'score-pill ' + (isPos ? 'high' : 'low');

      if (isPos) {{
        document.getElementById('res-kicker').innerText = '⚠️ Elevated Risk Flagged';
        document.getElementById('res-title').innerText = 'Positive Screening — Follow-Up Recommended';
        document.getElementById('res-body').innerHTML = `<b>${{modelName}}</b> detected a symptom pattern linked with early-stage diabetes. This is a screening estimate — not a diagnosis. A quick fasting blood sugar or HbA1c test with a doctor can confirm your actual status.`;
        document.getElementById('score-pill-top').innerText = 'Risk Probability';
        document.getElementById('score-pill-val').innerText = pct.toFixed(1) + '%';
        document.getElementById('score-pill-sub').innerText = 'Positive Likelihood';
      }} else {{
        document.getElementById('res-kicker').innerText = '✅ Low / Normal Risk Profile';
        document.getElementById('res-title').innerText = 'Negative Screening — Few Warning Signs';
        document.getElementById('res-body').innerHTML = `Your answers show low overlap with classic early diabetes patterns according to <b>${{modelName}}</b>. Keep up balanced nutrition, daily movement, and routine annual checkups.`;
        document.getElementById('score-pill-top').innerText = 'Low-Risk Score';
        document.getElementById('score-pill-val').innerText = (100 - pct).toFixed(1) + '%';
        document.getElementById('score-pill-sub').innerText = `(${{pct.toFixed(1)}}% risk)`;
      }}

      document.getElementById('gauge-model-lbl').innerText = modelName;
      setGauge(pct);

      // 4-Model Consensus Bars
      const keys = ['ann', 'svm', 'lr', 'dt'];
      let posVotes = 0;
      const barsEl = document.getElementById('consensus-bars');
      barsEl.innerHTML = '';
      keys.forEach(k => {{
        const mp = predictModel(k, x);
        const mpos = mp >= 0.5;
        if (mpos) posVotes++;
        const col = mpos ? '#e11d48' : '#059669';
        const row = document.createElement('div');
        row.className = 'consensus-row';
        row.innerHTML = `
          <span style="font-weight:700;">${{SITE_DATA.models[k].name.replace(' Classifier', '')}}</span>
          <div class="bar-track"><div class="bar-fill" style="width:${{(mp*100).toFixed(1)}}%; background:${{col}};"></div></div>
          <span style="font-weight:800; color:${{col}}; text-align:right;">${{(mp*100).toFixed(0)}}%</span>`;
        barsEl.appendChild(row);
      }});
      const majPos = posVotes >= 2;
      const badge = document.getElementById('consensus-badge');
      badge.innerText = `${{majPos ? posVotes : 4 - posVotes}} of 4 agree: ${{majPos ? 'Elevated Risk' : 'Normal'}}`;
      badge.style.background = majPos ? '#ffe4e6' : '#dcfce7';
      badge.style.color = majPos ? '#9f1239' : '#14532d';

      if (shouldScroll) document.getElementById('results-panel').scrollIntoView({{ behavior: 'smooth' }});
    }}

    function setFormValues(vals) {{
      document.getElementById('inp-age').value = vals.Age;
      document.getElementById('age-display').innerText = vals.Age;
      const g = document.querySelector(`input[name="Gender"][value="${{vals.Gender}}"]`);
      if (g) g.checked = true;
      FEATURE_ORDER.forEach(k => {{
        const v = vals[k] || 'No';
        const r = document.querySelector(`input[name="${{k}}"][value="${{v}}"]`);
        if (r) r.checked = true;
      }});
    }}

    function loadPreset(type, scrollToResults = false) {{
      if (type === 'high') {{
        setFormValues({{ Age: 52, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'Yes', 'sudden weight loss': 'Yes', weakness: 'Yes', Polyphagia: 'Yes', 'visual blurring': 'Yes', Irritability: 'Yes', 'delayed healing': 'Yes', 'partial paresis': 'Yes', Obesity: 'Yes' }});
      }} else if (type === 'healthy') {{
        setFormValues({{ Age: 32, Gender: 'Male' }});
      }} else if (type === 'female') {{
        setFormValues({{ Age: 44, Gender: 'Female', Polyuria: 'Yes', Polydipsia: 'Yes', weakness: 'Yes', 'Genital thrush': 'Yes', 'visual blurring': 'Yes', Itching: 'Yes', 'delayed healing': 'Yes', 'muscle stiffness': 'Yes', Alopecia: 'Yes' }});
      }} else if (type === 'senior') {{
        setFormValues({{ Age: 68, Gender: 'Male', Polyuria: 'Yes', 'sudden weight loss': 'Yes', weakness: 'Yes', 'visual blurring': 'Yes', Itching: 'Yes', 'delayed healing': 'Yes', 'partial paresis': 'Yes', 'muscle stiffness': 'Yes' }});
      }} else if (type === 'random') {{
        const vals = {{ Age: Math.floor(20 + Math.random() * 58), Gender: Math.random() > 0.5 ? 'Male' : 'Female' }};
        FEATURE_ORDER.forEach(k => vals[k] = Math.random() > 0.6 ? 'Yes' : 'No');
        setFormValues(vals);
      }} else {{
        setDomain('All Symptom Domains');
        setFormValues({{ Age: 35, Gender: 'Male' }});
      }}
      evaluatePatient(scrollToResults);
    }}

    function downloadSummary() {{
      if (!latestState) evaluatePatient();
      const s = latestState;
      const lines = FEATURE_ORDER.map(k => `- ${{k}}: ${{s.p[k]}}`).join('\\n');
      const txt = `NEURODIAB PATIENT SCREENING SUMMARY\\nDate: ${{s.time}}\\nReviewing Specialist: Dr. Anbu Chelvan, MD\\n\\nPATIENT PROFILE:\\n- Age: ${{s.p.Age}}\\n- Biological Sex: ${{s.p.Gender}}\\n\\nREPORTED SYMPTOMS:\\n${{lines}}\\n\\nAI ASSESSMENT RESULT:\\n- Model Used: ${{s.modelName}}\\n- Result: ${{s.isPos ? 'Elevated Diabetes Risk (Positive)' : 'Low / Normal Risk (Negative)'}}\\n- Estimated Risk Probability: ${{s.pct.toFixed(1)}}%\\n\\nQUESTIONS FOR YOUR DOCTOR:\\n1. Could these symptoms suggest prediabetes or early-stage diabetes?\\n2. Would you recommend a Fasting Plasma Glucose (FPG) or HbA1c test?\\n3. What diet, hydration, or activity changes make the most sense right now?\\n\\nDISCLAIMER: Preliminary screening tool only. Not a medical diagnosis.\\n`;
      triggerDownload(txt, `neurodiab_summary_${{Date.now()}}.txt`, 'text/plain');
    }}

    function triggerDownload(content, filename, mime) {{
      const blob = new Blob([content], {{ type: mime }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = filename; a.click();
      URL.revokeObjectURL(url);
    }}

    // Benchmarks
    const benchBody = document.getElementById('bench-tbody');
    SITE_DATA.metrics.forEach(m => {{
      const tr = document.createElement('tr');
      tr.innerHTML = `<td style="font-weight:800;">${{m.model}}</td><td>${{(m.accuracy*100).toFixed(2)}}%</td><td>${{(m.precision*100).toFixed(2)}}%</td><td style="color:#e11d48; font-weight:800;">${{(m.recall_sensitivity*100).toFixed(2)}}%</td><td>${{(m.specificity*100).toFixed(2)}}%</td><td>${{(m.f1_score*100).toFixed(2)}}%</td><td>${{m.roc_auc.toFixed(4)}}</td>`;
      benchBody.appendChild(tr);
    }});

    const cvBody = document.getElementById('cv-tbody');
    SITE_DATA.cv_metrics.forEach(m => {{
      const tr = document.createElement('tr');
      tr.innerHTML = `<td style="font-weight:800;">${{m.model}}</td><td>${{(m.accuracy_mean*100).toFixed(2)}}% ± ${{(m.accuracy_std*100).toFixed(1)}}%</td><td>${{(m.precision_mean*100).toFixed(2)}}%</td><td>${{(m.recall_mean*100).toFixed(2)}}%</td><td>${{(m.f1_mean*100).toFixed(2)}}%</td><td>${{m.roc_auc_mean.toFixed(4)}} ± ${{m.roc_auc_std.toFixed(4)}}</td>`;
      cvBody.appendChild(tr);
    }});

    function switchBenchTab(tab) {{
      document.getElementById('st-holdout').classList.toggle('active', tab === 'holdout');
      document.getElementById('st-cv').classList.toggle('active', tab === 'cv');
      document.getElementById('bench-holdout').style.display = tab === 'holdout' ? 'block' : 'none';
      document.getElementById('bench-cv').style.display = tab === 'cv' ? 'block' : 'none';
    }}

    function renderBenchChart() {{
      const metric = document.getElementById('bench-metric-sel').value;
      const sorted = [...SITE_DATA.metrics].sort((a, b) => b[metric] - a[metric]);
      const colors = ['#275a75', '#487996', '#6096b4', '#059669', '#d97706', '#e11d48'];
      const host = document.getElementById('bench-bars');
      host.innerHTML = '';
      sorted.forEach((m, i) => {{
        const val = m[metric];
        const label = metric === 'roc_auc' ? val.toFixed(4) : (val * 100).toFixed(1) + '%';
        const row = document.createElement('div');
        row.className = 'consensus-row';
        row.innerHTML = `<span style="font-weight:700;">${{m.model}}</span><div class="bar-track"><div class="bar-fill" style="width:${{(val*100).toFixed(1)}}%; background:${{colors[i % colors.length]}};"></div></div><span style="font-weight:800; text-align:right;">${{label}}</span>`;
        host.appendChild(row);
      }});
    }}

    // Batch Screening (real CSV upload + demo cohort)
    function parseCsv(text) {{
      const lines = text.trim().split(/\\r?\\n/).filter(l => l.trim());
      if (lines.length < 2) return [];
      const headers = lines[0].split(',').map(h => h.trim().replace(/^"|"$/g, ''));
      return lines.slice(1).map(line => {{
        const cols = line.split(',').map(v => v.trim().replace(/^"|"$/g, ''));
        const obj = {{}};
        headers.forEach((h, i) => obj[h] = cols[i] ?? '');
        return obj;
      }});
    }}

    function showBatchToast(msg, cls = '') {{
      const el = document.getElementById('batch-msg');
      el.className = 'toast show ' + cls;
      el.innerText = msg;
    }}

    function runBatch(rows, label) {{
      if (!rows.length) {{ showBatchToast('No valid rows found in CSV.', 'err'); return; }}
      const modelKey = document.getElementById('batch-model-sel').value;
      const lowerMap = {{}};
      Object.keys(rows[0]).forEach(k => lowerMap[k.trim().toLowerCase()] = k);
      const required = ['Age', 'Gender', ...FEATURE_ORDER];
      const missing = required.filter(c => !(c.toLowerCase() in lowerMap));
      if (missing.length) {{
        showBatchToast(`Missing required columns: ${{missing.join(', ')}}. Download the CSV Template to check column names.`, 'err');
        return;
      }}

      const tbody = document.getElementById('batch-tbody');
      tbody.innerHTML = '';
      let pos = 0;
      lastBatchRows = rows.map((r, idx) => {{
        const norm = {{ Age: Number(r[lowerMap['age']]) || 45, Gender: r[lowerMap['gender']] || 'Male' }};
        FEATURE_ORDER.forEach(k => norm[k] = r[lowerMap[k.toLowerCase()]] || 'No');
        const prob = predictModel(modelKey, encodePatient(norm));
        const isPos = prob >= 0.5;
        if (isPos) pos++;
        if (idx < 100) {{
          const tr = document.createElement('tr');
          tr.innerHTML = `<td>${{idx+1}}</td><td>${{norm.Age}}</td><td>${{norm.Gender}}</td><td>${{norm.Polyuria}}</td><td>${{norm.Polydipsia}}</td><td>${{norm['sudden weight loss']}}</td><td>${{(prob*100).toFixed(1)}}%</td><td style="font-weight:800; color:${{isPos?'#e11d48':'#059669'}}">${{isPos?'Elevated Risk':'Normal'}}</td>`;
          tbody.appendChild(tr);
        }}
        return {{ ...r, AI_Risk_Class: isPos ? 'Positive (Elevated Risk)' : 'Negative (Normal)', AI_Risk_Probability_Pct: (prob * 100).toFixed(1) }};
      }});

      document.getElementById('b-tot').innerText = rows.length;
      document.getElementById('b-pos').innerText = pos;
      document.getElementById('b-neg').innerText = rows.length - pos;
      document.getElementById('b-rate').innerText = ((pos / rows.length) * 100).toFixed(1) + '%';
      document.getElementById('batch-results').style.display = 'block';
      document.getElementById('btn-dl-scored').style.display = 'inline-flex';
      showBatchToast(`Scored ${{rows.length}} records using ${{SITE_DATA.models[modelKey].name}} (${{label}}).`);
    }}

    function handleCsvUpload(e) {{
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = ev => runBatch(parseCsv(ev.target.result), file.name);
      reader.readAsText(file);
    }}

    function loadSampleCohort() {{
      const sample = [
        {{ Age: 52, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'Yes', 'sudden weight loss': 'Yes', weakness: 'Yes', Polyphagia: 'Yes', 'Genital thrush': 'No', 'visual blurring': 'Yes', Itching: 'No', Irritability: 'Yes', 'delayed healing': 'Yes', 'partial paresis': 'Yes', 'muscle stiffness': 'No', Alopecia: 'No', Obesity: 'Yes' }},
        {{ Age: 32, Gender: 'Male', Polyuria: 'No', Polydipsia: 'No', 'sudden weight loss': 'No', weakness: 'No', Polyphagia: 'No', 'Genital thrush': 'No', 'visual blurring': 'No', Itching: 'No', Irritability: 'No', 'delayed healing': 'No', 'partial paresis': 'No', 'muscle stiffness': 'No', Alopecia: 'No', Obesity: 'No' }},
        {{ Age: 60, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'Yes', 'sudden weight loss': 'No', weakness: 'Yes', Polyphagia: 'Yes', 'Genital thrush': 'No', 'visual blurring': 'Yes', Itching: 'No', Irritability: 'No', 'delayed healing': 'Yes', 'partial paresis': 'Yes', 'muscle stiffness': 'Yes', Alopecia: 'No', Obesity: 'No' }},
        {{ Age: 34, Gender: 'Male', Polyuria: 'No', Polydipsia: 'No', 'sudden weight loss': 'No', weakness: 'No', Polyphagia: 'No', 'Genital thrush': 'No', 'visual blurring': 'No', Itching: 'No', Irritability: 'No', 'delayed healing': 'No', 'partial paresis': 'No', 'muscle stiffness': 'No', Alopecia: 'No', Obesity: 'No' }},
        {{ Age: 44, Gender: 'Female', Polyuria: 'Yes', Polydipsia: 'Yes', 'sudden weight loss': 'No', weakness: 'Yes', Polyphagia: 'No', 'Genital thrush': 'Yes', 'visual blurring': 'Yes', Itching: 'Yes', Irritability: 'No', 'delayed healing': 'Yes', 'partial paresis': 'No', 'muscle stiffness': 'Yes', Alopecia: 'Yes', Obesity: 'No' }},
        {{ Age: 58, Gender: 'Female', Polyuria: 'Yes', Polydipsia: 'Yes', 'sudden weight loss': 'Yes', weakness: 'Yes', Polyphagia: 'Yes', 'Genital thrush': 'No', 'visual blurring': 'Yes', Itching: 'Yes', Irritability: 'Yes', 'delayed healing': 'Yes', 'partial paresis': 'Yes', 'muscle stiffness': 'Yes', Alopecia: 'No', Obesity: 'Yes' }},
        {{ Age: 29, Gender: 'Male', Polyuria: 'No', Polydipsia: 'No', 'sudden weight loss': 'No', weakness: 'No', Polyphagia: 'No', 'Genital thrush': 'No', 'visual blurring': 'No', Itching: 'Yes', Irritability: 'No', 'delayed healing': 'No', 'partial paresis': 'No', 'muscle stiffness': 'No', Alopecia: 'No', Obesity: 'No' }},
        {{ Age: 68, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'No', 'sudden weight loss': 'Yes', weakness: 'Yes', Polyphagia: 'No', 'Genital thrush': 'No', 'visual blurring': 'Yes', Itching: 'Yes', Irritability: 'No', 'delayed healing': 'Yes', 'partial paresis': 'Yes', 'muscle stiffness': 'Yes', Alopecia: 'No', Obesity: 'No' }},
        {{ Age: 24, Gender: 'Male', Polyuria: 'No', Polydipsia: 'No', 'sudden weight loss': 'No', weakness: 'No', Polyphagia: 'No', 'Genital thrush': 'No', 'visual blurring': 'No', Itching: 'No', Irritability: 'No', 'delayed healing': 'No', 'partial paresis': 'No', 'muscle stiffness': 'No', Alopecia: 'No', Obesity: 'No' }},
        {{ Age: 49, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'No', 'sudden weight loss': 'Yes', weakness: 'Yes', Polyphagia: 'No', 'Genital thrush': 'No', 'visual blurring': 'No', Itching: 'No', Irritability: 'No', 'delayed healing': 'No', 'partial paresis': 'No', 'muscle stiffness': 'No', Alopecia: 'No', Obesity: 'No' }},
      ];
      runBatch(sample, 'Demo Cohort');
    }}

    function downloadTemplateCsv() {{
      const cols = ['Age', 'Gender', ...FEATURE_ORDER];
      const r1 = [52, 'Male', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'No', 'Yes', 'Yes', 'Yes', 'No', 'No', 'Yes'];
      const r2 = [32, 'Male', ...FEATURE_ORDER.map(() => 'No')];
      triggerDownload([cols.join(','), r1.join(','), r2.join(',')].join('\\n'), 'neurodiab_batch_template.csv', 'text/csv');
    }}

    function downloadScoredCsv() {{
      if (!lastBatchRows.length) return;
      const cols = Object.keys(lastBatchRows[0]);
      const csv = [cols.join(','), ...lastBatchRows.map(r => cols.map(c => `"${{String(r[c] ?? '').replace(/"/g, '""')}}"`).join(','))].join('\\n');
      triggerDownload(csv, `neurodiab_batch_scored_${{Date.now()}}.csv`, 'text/csv');
    }}

    // Consultation Page
    function renderSpecialistCard() {{
      const key = document.getElementById('app-spec').value;
      const sp = SPECIALISTS[key];
      const avatar = sp.usePhoto
        ? `<img src="data:image/jpeg;base64,{doctor_b64}" alt="${{sp.name}}" />`
        : sp.emoji;
      const items = sp.items.map(i => `• ${{i}}`).join('<br/>');
      document.getElementById('consult-doc-card').innerHTML = `
        <div class="online-pill">● ${{sp.badge}}</div>
        <div class="avatar-circle">${{avatar}}</div>
        <div class="doc-name">${{sp.name}}</div>
        <div class="doc-role">${{sp.role}}</div>
        <div class="doc-quote" style="text-align:left; margin-bottom:0;"><b>Focus Areas</b><br/>${{items}}</div>`;
    }}

    function confirmBooking() {{
      const name = document.getElementById('app-name').value.trim();
      const contact = document.getElementById('app-contact').value.trim();
      const toast = document.getElementById('book-toast');
      if (!name || !contact) {{
        toast.className = 'toast show warn';
        toast.innerText = 'Please enter both your name and a phone number or email before submitting.';
        return;
      }}
      const spec = SPECIALISTS[document.getElementById('app-spec').value].name;
      const mode = document.getElementById('app-mode').value;
      const date = document.getElementById('app-date').value;
      const time = document.getElementById('app-time').value;
      toast.className = 'toast show';
      toast.innerText = `✅ Consultation request saved (demo mode) for ${{name}} with ${{spec}} on ${{date}} (${{time}}, ${{mode}}).`;
      document.getElementById('btn-book-dl').style.display = document.getElementById('app-attach').checked ? 'inline-flex' : 'none';
    }}

    // Init
    const tomorrow = new Date();
    tomorrow.setDate(tomorrow.getDate() + 1);
    document.getElementById('app-date').value = tomorrow.toISOString().split('T')[0];
    renderSpecialistCard();
    renderBenchChart();
    evaluatePatient(false);
  </script>
</body>
</html>
"""

for target in [REPO / "index.html", REPO / "NeuroDiab_Portal.html"]:
    target.write_text(html_content, encoding="utf-8")
    print(f"Wrote {target.name}: {target.stat().st_size / 1024:.1f} KB")
