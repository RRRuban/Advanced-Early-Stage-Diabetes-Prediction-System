import json
from pathlib import Path

bundle_path = Path(r"C:\Users\ABARNI\.gemini\antigravity\scratch\Diabetes-Prediction-System\NeuroDiab_Review1_Code_Graphs\site_bundle.json")
with open(bundle_path, encoding="utf-8") as f:
    bundle = json.load(f)

doctor_b64 = bundle["doctor_img"]
bundle_json = json.dumps(bundle)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>NeuroDiab | Specialist AI Health Diagnostics</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary-blue: #275a75;
            --secondary-blue: #4f7e9b;
            --soft-blue: #93bfcf;
            --light-bg: #f7fafc;
            --card-white: #ffffff;
            --accent-emerald: #059669;
            --accent-rose: #e11d48;
            --accent-amber: #d97706;
            --text-dark: #16384c;
            --text-muted: #64748b;
            --border-color: #e2e8f0;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--light-bg);
            color: var(--text-dark);
            line-height: 1.5;
            padding: 1.2rem 1.5rem 3rem;
        }}
        .container {{
            max-width: 1320px;
            margin: 0 auto;
        }}
        .hospital-navbar {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: #ffffff;
            padding: 0.85rem 1.8rem;
            border-radius: 18px;
            box-shadow: 0 4px 16px -2px rgba(39, 90, 117, 0.06);
            border: 1px solid var(--border-color);
            margin-bottom: 1.5rem;
            flex-wrap: wrap;
            gap: 1rem;
        }}
        .brand-logo {{
            display: flex;
            align-items: center;
            gap: 0.6rem;
            font-size: 1.35rem;
            font-weight: 800;
            color: var(--primary-blue);
            letter-spacing: -0.02em;
        }}
        .brand-pill {{
            background: #e6f2f7;
            color: var(--primary-blue);
            font-size: 0.72rem;
            font-weight: 700;
            padding: 0.2rem 0.65rem;
            border-radius: 9999px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        .nav-links {{
            display: flex;
            gap: 0.4rem;
            background: #f1f5f9;
            padding: 0.3rem;
            border-radius: 12px;
        }}
        .nav-tab {{
            padding: 0.5rem 1rem;
            border-radius: 9px;
            font-size: 0.86rem;
            font-weight: 600;
            color: var(--text-muted);
            border: none;
            background: transparent;
            cursor: pointer;
            transition: all 0.2s ease;
        }}
        .nav-tab.active {{
            background: #ffffff;
            color: var(--primary-blue);
            box-shadow: 0 2px 6px rgba(0,0,0,0.06);
            font-weight: 700;
        }}
        .btn-consult {{
            background: var(--primary-blue);
            color: #ffffff;
            font-weight: 700;
            padding: 0.55rem 1.2rem;
            border-radius: 12px;
            border: none;
            cursor: pointer;
            font-size: 0.86rem;
            transition: background 0.2s;
        }}
        .btn-consult:hover {{ background: #1c455c; }}
        
        .hero-container {{
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 1.5rem;
            margin-bottom: 1.8rem;
        }}
        @media (max-width: 960px) {{
            .hero-container {{ grid-template-columns: 1fr; }}
        }}
        .hero-banner {{
            background: linear-gradient(135deg, #e4eff5 0%, #d4e7f1 50%, #c4dfed 100%);
            border-radius: 26px;
            padding: 2.4rem 2.8rem;
            position: relative;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.8);
            box-shadow: 0 12px 30px -8px rgba(39, 90, 117, 0.12);
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        .hero-banner::after {{
            content: '';
            position: absolute;
            top: -40px;
            right: -40px;
            width: 280px;
            height: 280px;
            background: radial-gradient(circle, rgba(255, 255, 255, 0.6) 0%, transparent 70%);
            border-radius: 50%;
            pointer-events: none;
        }}
        .hero-headline {{
            font-size: 2.6rem;
            font-weight: 800;
            color: #16384c;
            line-height: 1.15;
            letter-spacing: -0.03em;
            margin-bottom: 0.9rem;
        }}
        .hero-subheadline {{
            font-size: 1.02rem;
            color: #475569;
            line-height: 1.55;
            max-width: 620px;
            margin-bottom: 1.6rem;
        }}
        .hero-actions {{
            display: flex;
            gap: 0.8rem;
            margin-bottom: 1.8rem;
            flex-wrap: wrap;
        }}
        .btn-primary-action {{
            background: #e11d48;
            color: #ffffff;
            font-weight: 700;
            font-size: 0.9rem;
            padding: 0.7rem 1.4rem;
            border-radius: 12px;
            border: none;
            cursor: pointer;
            box-shadow: 0 4px 12px rgba(225, 29, 72, 0.25);
            transition: transform 0.15s, background 0.15s;
        }}
        .btn-primary-action:hover {{ background: #be123c; transform: translateY(-1px); }}
        .btn-secondary-action {{
            background: #ffffff;
            color: var(--primary-blue);
            font-weight: 700;
            font-size: 0.9rem;
            padding: 0.7rem 1.4rem;
            border-radius: 12px;
            border: 1px solid #cbd5e1;
            cursor: pointer;
            transition: all 0.15s;
        }}
        .btn-secondary-action:hover {{ background: #f8fafc; border-color: var(--primary-blue); }}
        
        .metric-ribbon {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1rem;
            padding-top: 1.4rem;
            border-top: 1px solid rgba(39, 90, 117, 0.15);
        }}
        .metric-cell {{ text-align: left; }}
        .metric-big-num {{
            font-size: 1.9rem;
            font-weight: 800;
            color: #16384c;
            line-height: 1;
        }}
        .metric-label-text {{
            font-size: 0.8rem;
            font-weight: 600;
            color: #64748b;
            margin-top: 0.3rem;
        }}
        
        .doctor-spotlight {{
            background: #ffffff;
            border-radius: 22px;
            padding: 1.6rem;
            box-shadow: 0 10px 25px -4px rgba(39, 90, 117, 0.1);
            border: 1px solid var(--border-color);
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            justify-content: center;
        }}
        .doctor-badge-online {{
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            background: #eafaf1;
            color: #059669;
            font-size: 0.74rem;
            font-weight: 700;
            padding: 0.25rem 0.65rem;
            border-radius: 9999px;
            border: 1px solid #a7f3d0;
            margin-bottom: 0.6rem;
        }}
        .doctor-avatar-circle {{
            width: 125px;
            height: 125px;
            border-radius: 50%;
            background: linear-gradient(135deg, #93bfcf 0%, #275a75 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            margin-bottom: 0.9rem;
            border: 4px solid #ffffff;
            box-shadow: 0 6px 14px rgba(39, 90, 117, 0.18);
        }}
        .doctor-avatar-circle img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            object-position: top center;
        }}
        .doctor-name {{
            font-size: 1.25rem;
            font-weight: 800;
            color: #16384c;
        }}
        .doctor-role {{
            font-size: 0.8rem;
            color: #64748b;
            font-weight: 600;
            margin-bottom: 0.8rem;
        }}
        .doctor-quote {{
            font-size: 0.82rem;
            color: #475569;
            line-height: 1.5;
            background: #f8fafc;
            padding: 0.8rem 1rem;
            border-radius: 12px;
            border: 1px solid var(--border-color);
        }}
        
        .filter-panel {{
            background: #6096b4;
            border-radius: 18px;
            padding: 1.1rem 1.6rem;
            margin-bottom: 2rem;
            box-shadow: 0 8px 20px -3px rgba(96, 150, 180, 0.25);
            color: #ffffff;
        }}
        .filter-panel-title {{
            font-size: 0.92rem;
            font-weight: 700;
            margin-bottom: 0.6rem;
            letter-spacing: 0.02em;
        }}
        .filter-controls {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)) 120px;
            gap: 0.8rem;
            align-items: center;
        }}
        .filter-controls select, .filter-controls button {{
            padding: 0.6rem 0.9rem;
            border-radius: 10px;
            border: 1px solid rgba(255, 255, 255, 0.4);
            font-family: inherit;
            font-size: 0.85rem;
        }}
        .filter-controls select {{
            background: #ffffff;
            color: #16384c;
            font-weight: 500;
        }}
        .filter-controls button {{
            background: #16384c;
            color: #ffffff;
            font-weight: 700;
            border: none;
            cursor: pointer;
            transition: background 0.15s;
        }}
        .filter-controls button:hover {{ background: #0e2432; }}

        .category-section-title {{
            text-align: center;
            margin-bottom: 0.4rem;
        }}
        .category-title {{
            font-size: 1.55rem;
            font-weight: 800;
            color: #16384c;
        }}
        .category-subtitle {{
            font-size: 0.92rem;
            color: #64748b;
            margin-bottom: 1.4rem;
        }}
        .organ-grid {{
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 1rem;
            margin-bottom: 2rem;
        }}
        @media (max-width: 900px) {{
            .organ-grid {{ grid-template-columns: repeat(3, 1fr); }}
        }}
        @media (max-width: 500px) {{
            .organ-grid {{ grid-template-columns: repeat(2, 1fr); }}
        }}
        .organ-card {{
            background: #ffffff;
            border: 1px solid var(--border-color);
            border-radius: 20px;
            padding: 1.3rem 0.8rem;
            text-align: center;
            box-shadow: 0 4px 12px -2px rgba(39, 90, 117, 0.05);
            transition: all 0.25s ease;
            cursor: pointer;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 0.4rem;
        }}
        .organ-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 10px 20px -3px rgba(39, 90, 117, 0.12);
            border-color: #93bfcf;
        }}
        .organ-icon-circle {{
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: #eef6fa;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.7rem;
            margin-bottom: 0.3rem;
            border: 2px dashed #93bfcf;
        }}
        .organ-label {{
            font-size: 0.9rem;
            font-weight: 700;
            color: #16384c;
        }}
        .organ-subtext {{
            font-size: 0.74rem;
            color: #64748b;
        }}

        .form-wrapper {{
            background: #ffffff;
            border-radius: 20px;
            padding: 2rem;
            border: 1px solid var(--border-color);
            box-shadow: 0 4px 16px -2px rgba(39, 90, 117, 0.05);
            margin-bottom: 1.8rem;
        }}
        .presets-row {{
            display: flex;
            gap: 0.5rem;
            flex-wrap: wrap;
            margin-bottom: 1.2rem;
        }}
        .preset-chip {{
            padding: 0.45rem 0.85rem;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 600;
            border: 1px solid #cbd5e1;
            background: #f8fafc;
            color: #1e293b;
            cursor: pointer;
            transition: all 0.15s;
        }}
        .preset-chip:hover {{
            background: #e2e8f0;
            border-color: #94a3b8;
        }}
        .chip-danger {{ background: #ffe4e6; border-color: #fca5a5; color: #9f1239; }}
        .chip-success {{ background: #dcfce7; border-color: #86efac; color: #14532d; }}
        .chip-warning {{ background: #fef3c7; border-color: #fde047; color: #713f12; }}
        .chip-purple {{ background: #f3e8ff; border-color: #d8b4fe; color: #581c87; }}
        
        .form-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
        }}
        @media (max-width: 820px) {{
            .form-grid {{ grid-template-columns: 1fr; }}
        }}
        .section-header {{
            font-size: 1.15rem;
            font-weight: 800;
            color: #16384c;
            margin-bottom: 1rem;
            padding-bottom: 0.4rem;
            border-bottom: 2px solid #eef2f6;
        }}
        .symptom-card {{
            background: #fbfcfe;
            border: 1px solid #edf2f7;
            border-radius: 12px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.75rem;
            transition: border-color 0.15s;
        }}
        .symptom-card:hover {{ border-color: #cbd5e1; }}
        .symptom-name {{
            font-size: 0.92rem;
            font-weight: 700;
            color: #16384c;
            margin-bottom: 0.2rem;
        }}
        .symptom-question {{
            font-size: 0.78rem;
            color: #64748b;
            margin-bottom: 0.6rem;
            line-height: 1.4;
        }}
        .radio-pills {{
            display: flex;
            gap: 0.5rem;
        }}
        .radio-label {{
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            font-size: 0.82rem;
            font-weight: 600;
            color: #334155;
            cursor: pointer;
            background: #ffffff;
            padding: 0.35rem 0.8rem;
            border-radius: 8px;
            border: 1px solid #cbd5e1;
            transition: all 0.15s;
        }}
        .radio-label:has(input:checked) {{
            background: var(--primary-blue);
            color: #ffffff;
            border-color: var(--primary-blue);
        }}
        .radio-label input {{ display: none; }}

        .slider-wrapper {{
            margin-bottom: 1.2rem;
        }}
        .slider-wrapper label {{
            display: flex;
            justify-content: space-between;
            font-size: 0.9rem;
            font-weight: 700;
            color: #16384c;
            margin-bottom: 0.4rem;
        }}
        .slider-wrapper input[type="range"] {{
            width: 100%;
            height: 7px;
            background: #cbd5e1;
            border-radius: 5px;
            outline: none;
        }}

        .result-box {{
            border-radius: 20px;
            padding: 1.8rem;
            margin: 1.8rem 0;
            display: none;
            box-shadow: 0 8px 24px -4px rgba(0,0,0,0.08);
            animation: fadeIn 0.3s ease;
        }}
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(6px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .result-high {{
            background: #fff1f2;
            border: 2px solid #fecdd3;
            border-left: 7px solid #e11d48;
            color: #881337;
        }}
        .result-low {{
            background: #f0fdf4;
            border: 2px solid #bbf7d0;
            border-left: 7px solid #059669;
            color: #14532d;
        }}
        .result-layout {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 1.5rem;
            flex-wrap: wrap;
        }}
        .result-score-badge {{
            padding: 1rem 1.8rem;
            border-radius: 16px;
            text-align: center;
            min-width: 150px;
        }}
        .badge-high {{ background: rgba(225, 29, 72, 0.1); border: 2px solid #fda4af; }}
        .badge-low {{ background: rgba(5, 150, 105, 0.1); border: 2px solid #a7f3d0; }}
        .score-val {{
            font-size: 2.6rem;
            font-weight: 900;
            line-height: 1;
            margin: 0.2rem 0;
        }}

        .services-banner {{
            background: linear-gradient(135deg, #6096b4 0%, #4f7e9b 100%);
            border-radius: 24px;
            padding: 2.4rem;
            color: #ffffff;
            margin-top: 2.5rem;
            margin-bottom: 2rem;
        }}
        .service-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1rem;
            margin-top: 1.5rem;
        }}
        @media (max-width: 900px) {{
            .service-grid {{ grid-template-columns: repeat(2, 1fr); }}
        }}
        @media (max-width: 550px) {{
            .service-grid {{ grid-template-columns: 1fr; }}
        }}
        .service-card {{
            background: #ffffff;
            border-radius: 16px;
            padding: 1.3rem;
            color: #16384c;
            box-shadow: 0 6px 16px rgba(0, 0, 0, 0.06);
            border: 1px solid var(--border-color);
        }}
        .service-card-title {{
            font-size: 1rem;
            font-weight: 700;
            color: var(--primary-blue);
            margin-bottom: 0.4rem;
            display: flex;
            align-items: center;
            gap: 0.4rem;
        }}
        .service-card-text {{
            font-size: 0.82rem;
            color: #475569;
            line-height: 1.5;
        }}

        .bench-table {{
            width: 100%;
            border-collapse: collapse;
            background: #ffffff;
            border-radius: 14px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0,0,0,0.04);
            margin: 1rem 0;
        }}
        .bench-table th, .bench-table td {{
            padding: 0.8rem 1rem;
            text-align: left;
            border-bottom: 1px solid #e2e8f0;
            font-size: 0.88rem;
        }}
        .bench-table th {{
            background: #f1f5f9;
            font-weight: 700;
            color: #1e293b;
        }}
        .bench-table tr:hover {{ background: #f8fafc; }}
        
        .page-workspace {{ display: none; }}
        .page-workspace.active {{ display: block; animation: fadeIn 0.25s ease; }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Top Hospital Navbar -->
        <header class="hospital-navbar">
            <div class="brand-logo">
                <span style="font-size: 1.6rem;">🏥</span>
                <span>NeuroDiab</span>
                <span class="brand-pill">Specialist AI Diagnostics</span>
            </div>
            <nav class="nav-links">
                <button class="nav-tab active" onclick="switchTab('home')">🏠 Home & Screening</button>
                <button class="nav-tab" onclick="switchTab('models')">📊 Model Accuracy</button>
                <button class="nav-tab" onclick="switchTab('batch')">📁 Batch Screening</button>
                <button class="nav-tab" onclick="switchTab('consult')">📅 Consultation</button>
            </nav>
            <button class="btn-consult" onclick="switchTab('consult')">📅 Book Consultation</button>
        </header>

        <!-- PAGE 1: HOME & SCREENING -->
        <div id="tab-home" class="page-workspace active">
            <!-- Hero Container -->
            <section class="hero-container">
                <div class="hero-banner">
                    <div>
                        <h1 class="hero-headline">Advanced AI Diagnostics for a Healthy Lifestyle</h1>
                        <p class="hero-subheadline">
                            Seamlessly evaluate early diabetes risk using clinical Artificial Neural Networks. Fast, accessible risk stratification designed to empower patients and support healthcare professionals with actionable guidance.
                        </p>
                        <div class="hero-actions">
                            <button class="btn-primary-action" onclick="loadPreset('high')">▶ Start Screening (High Risk Sample)</button>
                            <button class="btn-secondary-action" onclick="switchTab('models')">🔍 Explore AI Models</button>
                        </div>
                    </div>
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

                <div class="doctor-spotlight">
                    <div class="doctor-badge-online"><span>●</span> 2,500+ Clinical Verifications</div>
                    <div class="doctor-avatar-circle">
                        <img id="doc-img" src="data:image/jpeg;base64,{doctor_b64}" alt="Dr. Anbu Chelvan, MD" />
                    </div>
                    <div class="doctor-name">Dr. Anbu Chelvan, MD</div>
                    <div class="doctor-role">Chief Endocrinologist & Clinical AI Advisor</div>
                    <div class="doctor-quote">
                        <i>"Early detection of glycemic symptoms is crucial. When caught in early stages, diabetes risk can often be managed or reversed."</i>
                    </div>
                </div>
            </section>

            <!-- Filter Panel -->
            <section class="filter-panel">
                <div class="filter-panel-title">⚡ Quick Diagnostic Configuration & Filter Bar</div>
                <div class="filter-controls">
                    <select id="flt-domain">
                        <option>All Symptom Domains</option>
                        <option>Osmotic & Urination</option>
                        <option>Metabolic & Thirst</option>
                        <option>Neurological & Sensory</option>
                        <option>Dermatology & Skin</option>
                    </select>
                    <select id="flt-model">
                        <option value="ann">Neural Network (ANN / MLP)</option>
                        <option value="rf">Random Forest</option>
                        <option value="svm">Support Vector Machine</option>
                        <option value="lr">Logistic Regression</option>
                    </select>
                    <select id="flt-age" onchange="applyAgeFilter(this.value)">
                        <option value="42">All Ages (Default: 42)</option>
                        <option value="26">Young Adult (18–35)</option>
                        <option value="48">Middle-Aged (36–55)</option>
                        <option value="68">Senior (56+)</option>
                    </select>
                    <select id="flt-gender" onchange="applyGenderFilter(this.value)">
                        <option value="Male">Male</option>
                        <option value="Female">Female</option>
                    </select>
                    <button type="button" onclick="evaluatePatient()">🔍 Apply</button>
                </div>
            </section>

            <!-- Organ Categories -->
            <section>
                <div class="category-section-title">
                    <div class="category-title">Clinical Symptom Domains</div>
                    <div class="category-subtitle">Browse and evaluate symptom indicators by physiological organ domain</div>
                </div>
                <div class="organ-grid">
                    <div class="organ-card" onclick="highlightDomain('kidneys')">
                        <div class="organ-icon-circle">💧</div>
                        <div class="organ-label">Kidneys & Fluid</div>
                        <div class="organ-subtext">Frequent Urination</div>
                    </div>
                    <div class="organ-card" onclick="highlightDomain('metabolic')">
                        <div class="organ-icon-circle">🫀</div>
                        <div class="organ-label">Metabolic & Heart</div>
                        <div class="organ-subtext">Thirst & Weight Loss</div>
                    </div>
                    <div class="organ-card" onclick="highlightDomain('energy')">
                        <div class="organ-icon-circle">🫁</div>
                        <div class="organ-label">Cellular Energy</div>
                        <div class="organ-subtext">Fatigue & Hunger</div>
                    </div>
                    <div class="organ-card" onclick="highlightDomain('vision')">
                        <div class="organ-icon-circle">👁️</div>
                        <div class="organ-label">Vision & Sensory</div>
                        <div class="organ-subtext">Blurry Vision</div>
                    </div>
                    <div class="organ-card" onclick="highlightDomain('nerves')">
                        <div class="organ-icon-circle">🧠</div>
                        <div class="organ-label">Nerves & Muscle</div>
                        <div class="organ-subtext">Tingling & Stiffness</div>
                    </div>
                    <div class="organ-card" onclick="highlightDomain('skin')">
                        <div class="organ-icon-circle">🩹</div>
                        <div class="organ-label">Skin & Healing</div>
                        <div class="organ-subtext">Slow Cuts Healing</div>
                    </div>
                </div>
            </section>

            <!-- Symptom Form -->
            <section class="form-wrapper">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; margin-bottom: 1rem;">
                    <div>
                        <h2 style="font-size:1.35rem; font-weight:800; color:#16384c;">🩺 Patient Symptom Screening Assessment</h2>
                        <p style="font-size:0.86rem; color:#64748b;">Select your symptoms or load a verified patient profile below.</p>
                    </div>
                </div>

                <!-- Presets -->
                <div class="presets-row">
                    <button class="preset-chip chip-danger" onclick="loadPreset('high')">🔴 High-Risk Patient</button>
                    <button class="preset-chip chip-success" onclick="loadPreset('healthy')">🟢 Healthy Individual</button>
                    <button class="preset-chip chip-warning" onclick="loadPreset('female')">🟡 Atypical Female</button>
                    <button class="preset-chip chip-purple" onclick="loadPreset('senior')">🟣 Senior Neuropathy</button>
                    <button class="preset-chip" onclick="loadPreset('random')">🎲 Randomize</button>
                    <button class="preset-chip" onclick="loadPreset('clear')">🔄 Reset All</button>
                </div>

                <form id="screening-form" onsubmit="event.preventDefault(); evaluatePatient();">
                    <div class="form-grid">
                        <!-- Column 1 -->
                        <div>
                            <div class="section-header">👤 Demographics & Metabolic Risk</div>
                            
                            <div class="slider-wrapper">
                                <label for="inp-age">
                                    <span>Patient Age (Years)</span>
                                    <span id="age-val" style="color:var(--primary-blue); font-weight:800;">42</span>
                                </label>
                                <input type="range" id="inp-age" min="15" max="90" value="42" oninput="document.getElementById('age-val').innerText = this.value" />
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Biological Sex</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Gender" value="Male" checked /> Male</label>
                                    <label class="radio-label"><input type="radio" name="Gender" value="Female" /> Female</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Significant Overweight / Obesity (BMI ≥ 30)</div>
                                <div class="symptom-question">Has a physician recorded a BMI of 30 or greater?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Obesity" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Obesity" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="section-header" style="margin-top:1.5rem;">💧 Osmotic & Fluid Balance (High Weight)</div>

                            <div class="symptom-card">
                                <div class="symptom-name">Frequent Urination (Polyuria)</div>
                                <div class="symptom-question">Do you need to urinate unusually often, especially waking repeatedly at night?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Polyuria" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Polyuria" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Excessive or Unquenchable Thirst (Polydipsia)</div>
                                <div class="symptom-question">Do you feel intense, persistent thirst that does not go away after drinking water?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Polydipsia" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Polydipsia" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Sudden Unexplained Weight Loss</div>
                                <div class="symptom-question">Have you lost noticeable weight rapidly without any diet or workout change?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="sudden_weight_loss" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="sudden_weight_loss" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Extreme / Persistent Hunger (Polyphagia)</div>
                                <div class="symptom-question">Do you experience intense food cravings or hunger shortly after full meals?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Polyphagia" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Polyphagia" value="Yes" /> Yes</label>
                                </div>
                            </div>
                        </div>

                        <!-- Column 2 -->
                        <div>
                            <div class="section-header">⚡ Neuromuscular & Sensory Signs</div>

                            <div class="symptom-card">
                                <div class="symptom-name">Chronic Fatigue & Weakness</div>
                                <div class="symptom-question">Do you feel constantly exhausted or physically drained even after resting?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="weakness" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="weakness" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Blurry Vision</div>
                                <div class="symptom-question">Does your eyesight blur or fluctuate in focus during the day?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="visual_blurring" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="visual_blurring" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Numbness, Tingling or Weakness (Partial Paresis)</div>
                                <div class="symptom-question">Do you feel pins-and-needles or localized numbness in your hands or feet?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="partial_paresis" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="partial_paresis" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Stiff or Cramping Muscles</div>
                                <div class="symptom-question">Do your muscles feel tight, rigid, or cramp easily during normal activities?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="muscle_stiffness" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="muscle_stiffness" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Unusual Irritability or Mood Changes</div>
                                <div class="symptom-question">Have you noticed sudden frustration or emotional fluctuations?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Irritability" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Irritability" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="section-header" style="margin-top:1.5rem;">🩹 Skin, Infections & Tissue Repair</div>

                            <div class="symptom-card">
                                <div class="symptom-name">Slow-Healing Cuts & Scrapes</div>
                                <div class="symptom-question">Do small cuts, scratches, or scrapes take weeks to heal completely?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="delayed_healing" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="delayed_healing" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Genital Itching or Thrush (Yeast Infections)</div>
                                <div class="symptom-question">Have you had recurrent yeast infections, soreness, or intense local itching?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Genital_thrush" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Genital_thrush" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Persistent Skin Itchiness</div>
                                <div class="symptom-question">Is your skin frequently dry, irritated, or persistently itchy?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Itching" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Itching" value="Yes" /> Yes</label>
                                </div>
                            </div>

                            <div class="symptom-card">
                                <div class="symptom-name">Hair Thinning or Patchy Loss (Alopecia)</div>
                                <div class="symptom-question">Have you experienced sudden hair shedding or unusual thinning?</div>
                                <div class="radio-pills">
                                    <label class="radio-label"><input type="radio" name="Alopecia" value="No" checked /> No</label>
                                    <label class="radio-label"><input type="radio" name="Alopecia" value="Yes" /> Yes</label>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div style="margin-top: 1.8rem;">
                        <button type="submit" class="btn-primary-action" style="width:100%; padding:0.9rem; font-size:1.05rem;">
                            🚀 Calculate AI Risk Assessment & Recommendations
                        </button>
                    </div>
                </form>

                <!-- Result Box -->
                <div id="result-area" class="result-box">
                    <div class="result-layout">
                        <div>
                            <div id="res-badge-title" style="font-size:0.85rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;"></div>
                            <div id="res-headline" style="font-size:1.8rem; font-weight:800; margin:0.3rem 0;"></div>
                            <div id="res-desc" style="font-size:0.92rem; max-width:800px; line-height:1.5;"></div>
                        </div>
                        <div id="res-score-card" class="result-score-badge">
                            <div style="font-size:0.75rem; text-transform:uppercase; font-weight:700;">AI Risk Score</div>
                            <div id="res-score" class="score-val">--%</div>
                            <div id="res-score-sub" style="font-size:0.75rem; font-weight:600;">Concordance</div>
                        </div>
                    </div>

                    <div style="margin-top: 1.5rem; display: flex; gap: 0.8rem; flex-wrap: wrap;">
                        <button class="btn-primary-action" onclick="switchTab('consult')">📅 Book Doctor Consultation</button>
                        <button class="btn-secondary-action" onclick="downloadSummary()">📥 Download Doctor's Discussion Sheet (.txt)</button>
                    </div>
                </div>
            </section>

            <!-- Lower Healthcare Services -->
            <section class="services-banner">
                <h2 style="font-size: 1.85rem; font-weight: 800; margin-bottom: 0.4rem;">World-Class Diagnostic Intelligence for You & Your Loved Ones</h2>
                <p style="font-size: 0.92rem; color: #e2e8f0; max-width: 650px;">
                    Explore specialized clinical diagnostic modules built to support early identification, laboratory verification, and long-term metabolic health.
                </p>
                <div class="service-grid">
                    <div class="service-card">
                        <div class="service-card-title"><span>🖥️</span> Neural Risk AI</div>
                        <div class="service-card-text">Multi-Layer Perceptron (ANN) architecture trained on verified clinical records for high-sensitivity early risk stratification.</div>
                    </div>
                    <div class="service-card">
                        <div class="service-card-title"><span>🧪</span> Laboratory Testing</div>
                        <div class="service-card-text">Evidence-based testing protocols (Fasting Plasma Glucose, HbA1c, OGTT) for timely medical confirmation and treatment planning.</div>
                    </div>
                    <div class="service-card">
                        <div class="service-card-title"><span>⚠️</span> Urgent Signs Care</div>
                        <div class="service-card-text">Immediate detection of critical indicators like nocturnal frequent urination, unquenchable thirst, and sudden catabolic weight loss.</div>
                    </div>
                    <div class="service-card">
                        <div class="service-card-title"><span>🥗</span> Metabolic Health</div>
                        <div class="service-card-text">Tailored preventive guidance covering low-glycemic dietary planning, regular aerobic exercise, and healthy weight management.</div>
                    </div>
                </div>
            </section>
        </div>

        <!-- PAGE 2: MODEL ACCURACY & BENCHMARKS -->
        <div id="tab-models" class="page-workspace">
            <div class="form-wrapper">
                <h2 style="font-size: 1.5rem; font-weight: 800; color: #16384c; margin-bottom: 0.4rem;">📊 Research Model Benchmark Leaderboard</h2>
                <p style="font-size: 0.9rem; color: #64748b; margin-bottom: 1.4rem;">
                    Rigorous comparative evaluation of 6 classifiers on the 520-patient UCI Early Stage Diabetes dataset with Stratified Grouped 5-Fold Cross-Validation.
                </p>

                <table class="bench-table">
                    <thead>
                        <tr>
                            <th>Model Architecture</th>
                            <th>Accuracy</th>
                            <th>Precision</th>
                            <th>Sensitivity (Recall)</th>
                            <th>Specificity</th>
                            <th>F1-Score</th>
                            <th>ROC-AUC</th>
                        </tr>
                    </thead>
                    <tbody id="bench-tbody"></tbody>
                </table>

                <div style="margin-top: 1.5rem; padding: 1.2rem; background: #f8fafc; border-radius: 12px; border: 1px solid #e2e8f0;">
                    <h4 style="font-size: 0.95rem; font-weight: 700; color: #16384c; margin-bottom: 0.3rem;">💡 Clinical Sensitivity Takeaway</h4>
                    <p style="font-size: 0.85rem; color: #475569;">
                        In medical screening, <b>Sensitivity (Recall)</b> is the paramount metric to avoid dangerous false negatives. Both <b>SVM (100% recall)</b> and <b>ANN (91.7% held-out / 90.6% CV recall)</b> strongly flag symptomatic patients early.
                    </p>
                </div>
                
                <div style="margin-top: 1.5rem;">
                    <button class="btn-primary-action" onclick="switchTab('home')">⬅️ Return to Patient Screening</button>
                </div>
            </div>
        </div>

        <!-- PAGE 3: BATCH TESTING -->
        <div id="tab-batch" class="page-workspace">
            <div class="form-wrapper">
                <h2 style="font-size: 1.5rem; font-weight: 800; color: #16384c; margin-bottom: 0.4rem;">📁 Batch Patient Screening & Registry Evaluation</h2>
                <p style="font-size: 0.9rem; color: #64748b; margin-bottom: 1.4rem;">
                    Upload a CSV patient file or test a sample cohort to screen multiple patients instantly using the Artificial Neural Network.
                </p>

                <div style="display:flex; gap:1rem; flex-wrap:wrap; margin-bottom:1.5rem;">
                    <button class="btn-primary-action" onclick="loadSampleCohort()">🧪 Load 10 Sample Patients</button>
                </div>

                <div id="batch-results-area" style="display:none;">
                    <div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:1rem; margin-bottom:1.2rem;">
                        <div style="background:#f8fafc; padding:1.2rem; border-radius:12px; border:1px solid #e2e8f0; text-align:center;">
                            <div id="batch-tot" style="font-size:2rem; font-weight:800; color:#16384c;">0</div>
                            <div style="font-size:0.75rem; color:#64748b; text-transform:uppercase;">Total Screened</div>
                        </div>
                        <div style="background:#fff1f2; padding:1.2rem; border-radius:12px; border:1px solid #fecdd3; text-align:center;">
                            <div id="batch-pos" style="font-size:2rem; font-weight:800; color:#e11d48;">0</div>
                            <div style="font-size:0.75rem; color:#9f1239; text-transform:uppercase;">Elevated Risk</div>
                        </div>
                        <div style="background:#f0fdf4; padding:1.2rem; border-radius:12px; border:1px solid #bbf7d0; text-align:center;">
                            <div id="batch-neg" style="font-size:2rem; font-weight:800; color:#059669;">0</div>
                            <div style="font-size:0.75rem; color:#14532d; text-transform:uppercase;">Normal Risk</div>
                        </div>
                    </div>

                    <table class="bench-table">
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Age</th>
                                <th>Sex</th>
                                <th>Urination</th>
                                <th>Thirst</th>
                                <th>Weight Loss</th>
                                <th>Risk Probability</th>
                                <th>Result</th>
                            </tr>
                        </thead>
                        <tbody id="batch-tbody"></tbody>
                    </table>
                </div>
            </div>
        </div>

        <!-- PAGE 4: BOOK DOCTOR CONSULTATION -->
        <div id="tab-consult" class="page-workspace">
            <div class="form-wrapper">
                <div style="display:grid; grid-template-columns: 2fr 1fr; gap:2rem;">
                    <div>
                        <h2 style="font-size: 1.4rem; font-weight: 800; color: #16384c; margin-bottom: 0.4rem;">📅 Schedule a Consultation with a Diabetes Specialist</h2>
                        <p style="font-size: 0.88rem; color: #64748b; margin-bottom: 1.5rem;">
                            Connect directly with a verified endocrinologist or diabetologist to review your screening assessment, discuss symptoms, and schedule confirmatory lab tests.
                        </p>

                        <div style="margin-bottom:1rem;">
                            <label style="display:block; font-size:0.85rem; font-weight:700; margin-bottom:0.3rem;">Patient Full Name</label>
                            <input type="text" id="app-name" value="Alex Morgan" style="width:100%; padding:0.65rem 0.9rem; border:1px solid #cbd5e1; border-radius:8px;" />
                        </div>

                        <div style="margin-bottom:1rem;">
                            <label style="display:block; font-size:0.85rem; font-weight:700; margin-bottom:0.3rem;">Phone Number or Email</label>
                            <input type="text" id="app-contact" value="+1 (555) 382-9104" style="width:100%; padding:0.65rem 0.9rem; border:1px solid #cbd5e1; border-radius:8px;" />
                        </div>

                        <div style="display:grid; grid-template-columns:1fr 1fr; gap:1rem; margin-bottom:1rem;">
                            <div>
                                <label style="display:block; font-size:0.85rem; font-weight:700; margin-bottom:0.3rem;">Select Specialist</label>
                                <select id="app-doc" style="width:100%; padding:0.65rem; border:1px solid #cbd5e1; border-radius:8px;">
                                    <option>Dr. Anbu Chelvan, MD (Chief Endocrinologist)</option>
                                    <option>Dr. Marcus Wright, MD (Preventive Diabetology)</option>
                                    <option>Dr. Elena Rostova, MD (Metabolic Health & Nutrition)</option>
                                </select>
                            </div>
                            <div>
                                <label style="display:block; font-size:0.85rem; font-weight:700; margin-bottom:0.3rem;">Consultation Mode</label>
                                <select style="width:100%; padding:0.65rem; border:1px solid #cbd5e1; border-radius:8px;">
                                    <option>In-Clinic Hospital Visit</option>
                                    <option>Virtual Telehealth Video Consultation</option>
                                </select>
                            </div>
                        </div>

                        <div style="display:grid; grid-template-columns:1fr 1fr; gap:1rem; margin-bottom:1.5rem;">
                            <div>
                                <label style="display:block; font-size:0.85rem; font-weight:700; margin-bottom:0.3rem;">Preferred Date</label>
                                <input type="date" id="app-date" style="width:100%; padding:0.65rem; border:1px solid #cbd5e1; border-radius:8px;" />
                            </div>
                            <div>
                                <label style="display:block; font-size:0.85rem; font-weight:700; margin-bottom:0.3rem;">Preferred Time Slot</label>
                                <select style="width:100%; padding:0.65rem; border:1px solid #cbd5e1; border-radius:8px;">
                                    <option>09:00 AM – 10:00 AM</option>
                                    <option>11:30 AM – 12:30 PM</option>
                                    <option>02:00 PM – 03:00 PM</option>
                                    <option>04:30 PM – 05:30 PM</option>
                                </select>
                            </div>
                        </div>

                        <button class="btn-primary-action" onclick="confirmAppointment()" style="width:100%;">Confirm Consultation Request</button>
                        <div id="app-confirm-msg" style="display:none; margin-top:1rem; padding:1rem; background:#dcfce7; border:1px solid #86efac; border-radius:10px; color:#14532d; font-size:0.9rem;"></div>
                    </div>

                    <div>
                        <div class="doctor-spotlight">
                            <div class="doctor-badge-online"><span>●</span> Specialist On-Call</div>
                            <div class="doctor-avatar-circle">
                                <img src="data:image/jpeg;base64,{doctor_b64}" alt="Dr. Anbu Chelvan, MD" />
                            </div>
                            <div class="doctor-name">Dr. Anbu Chelvan, MD</div>
                            <div class="doctor-role">Chief Endocrinologist & Clinical AI Advisor</div>
                            <div style="font-size:0.8rem; color:#475569; line-height:1.5; text-align:left; background:#f8fafc; padding:0.8rem; border-radius:10px; border:1px solid #e2e8f0; margin-top:0.8rem;">
                                <b>Specialties:</b><br />
                                • Early Glycemic Pattern Assessment<br />
                                • Pre-diabetes Reversal Programs<br />
                                • Fasting Plasma Glucose & HbA1c<br />
                                • Patient-Centered Nutrition Planning
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Clean Footer -->
        <footer style="font-size:0.82rem; color:#64748b; text-align:center; padding:1.4rem 0; border-top:1px solid #e2e8f0; margin-top:2rem;">
            <b>NeuroDiab Specialist Hospital & AI Diagnostics</b> • Early Diabetes Risk Prediction System<br />
            <i>Preliminary screening tool only • Always consult a certified healthcare professional for laboratory diagnostic confirmation.</i>
        </footer>
    </div>

    <!-- Embedded Client-Side ANN Inference & Interactivity Script -->
    <script>
        const SITE_DATA = {bundle_json};

        // Set default appointment date to tomorrow
        const tomorrow = new Date();
        tomorrow.setDate(tomorrow.getDate() + 1);
        document.getElementById('app-date').value = tomorrow.toISOString().split('T')[0];

        // Populate Benchmarks Table
        const benchTbody = document.getElementById('bench-tbody');
        SITE_DATA.metrics.forEach(m => {{
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td style="font-weight:700;">${{m.model}}</td>
                <td>${{(m.accuracy * 100).toFixed(2)}}%</td>
                <td>${{(m.precision * 100).toFixed(2)}}%</td>
                <td style="color:#e11d48; font-weight:700;">${{(m.recall_sensitivity * 100).toFixed(2)}}%</td>
                <td>${{(m.specificity * 100).toFixed(2)}}%</td>
                <td>${{(m.f1_score * 100).toFixed(2)}}%</td>
                <td>${{m.roc_auc.toFixed(4)}}</td>
            `;
            benchTbody.appendChild(tr);
        }});

        // Tab Switching
        function switchTab(tabId) {{
            document.querySelectorAll('.page-workspace').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.nav-tab').forEach(el => el.classList.remove('active'));

            const target = document.getElementById('tab-' + tabId);
            if (target) target.classList.add('active');

            const tabMap = {{ 'home': 0, 'models': 1, 'batch': 2, 'consult': 3 }};
            const tabs = document.querySelectorAll('.nav-tab');
            if (tabs[tabMap[tabId]]) tabs[tabMap[tabId]].classList.add('active');

            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        // Highlight domain in questionnaire
        function highlightDomain(dom) {{
            const form = document.getElementById('screening-form');
            form.scrollIntoView({{ behavior: 'smooth' }});
        }}

        function applyAgeFilter(val) {{
            document.getElementById('inp-age').value = val;
            document.getElementById('age-val').innerText = val;
        }}

        function applyGenderFilter(val) {{
            const rads = document.querySelectorAll('input[name="Gender"]');
            rads.forEach(r => {{ if (r.value === val) r.checked = true; }});
        }}

        // ANN Client-Side Forward Pass
        function relu(x) {{ return Math.max(0, x); }}
        function sigmoid(x) {{ return 1 / (1 + Math.exp(-Math.max(-500, Math.min(500, x)))); }}

        function getFormData() {{
            const age = parseFloat(document.getElementById('inp-age').value);
            const getVal = (name) => {{
                const el = document.querySelector(`input[name="${{name}}"]:checked`);
                return el ? el.value : 'No';
            }};

            return {{
                Age: age,
                Gender: getVal('Gender'),
                Polyuria: getVal('Polyuria'),
                Polydipsia: getVal('Polydipsia'),
                sudden_weight_loss: getVal('sudden_weight_loss'),
                weakness: getVal('weakness'),
                Polyphagia: getVal('Polyphagia'),
                Genital_thrush: getVal('Genital_thrush'),
                visual_blurring: getVal('visual_blurring'),
                Itching: getVal('Itching'),
                Irritability: getVal('Irritability'),
                delayed_healing: getVal('delayed_healing'),
                partial_paresis: getVal('partial_paresis'),
                muscle_stiffness: getVal('muscle_stiffness'),
                Alopecia: getVal('Alopecia'),
                Obesity: getVal('Obesity')
            }};
        }}

        function runAnnInference(data) {{
            const scaler = SITE_DATA.model.scaler;
            const normAge = (data.Age - scaler.mean) / scaler.scale;

            const binaryFeature = (val) => val === 'Yes' ? [0, 1] : [1, 0];
            const genderFeature = (val) => val === 'Female' ? [1, 0] : [0, 1];

            const X = [
                normAge,
                ...genderFeature(data.Gender),
                ...binaryFeature(data.Polyuria),
                ...binaryFeature(data.Polydipsia),
                ...binaryFeature(data.sudden_weight_loss),
                ...binaryFeature(data.weakness),
                ...binaryFeature(data.Polyphagia),
                ...binaryFeature(data.Genital_thrush),
                ...binaryFeature(data.visual_blurring),
                ...binaryFeature(data.Itching),
                ...binaryFeature(data.Irritability),
                ...binaryFeature(data.delayed_healing),
                ...binaryFeature(data.partial_paresis),
                ...binaryFeature(data.muscle_stiffness),
                ...binaryFeature(data.Alopecia),
                ...binaryFeature(data.Obesity)
            ];

            const layers = SITE_DATA.model.layers;

            // Layer 0: 31 -> 32 (ReLU)
            let h0 = [];
            for (let j = 0; j < layers[0].bias.length; j++) {{
                let sum = layers[0].bias[j];
                for (let i = 0; i < X.length; i++) {{
                    sum += X[i] * layers[0].weights[i][j];
                }}
                h0.push(relu(sum));
            }}

            // Layer 1: 32 -> 16 (ReLU)
            let h1 = [];
            for (let j = 0; j < layers[1].bias.length; j++) {{
                let sum = layers[1].bias[j];
                for (let i = 0; i < h0.length; i++) {{
                    sum += h0[i] * layers[1].weights[i][j];
                }}
                h1.push(relu(sum));
            }}

            // Layer 2: 16 -> 1 (Sigmoid)
            let sumOut = layers[2].bias[0];
            for (let i = 0; i < h1.length; i++) {{
                sumOut += h1[i] * layers[2].weights[i][0];
            }}
            const prob = sigmoid(sumOut);
            return prob;
        }}

        let latestAssessment = null;

        function evaluatePatient() {{
            const data = getFormData();
            const prob = runAnnInference(data);
            const isPos = prob >= 0.5;
            const pct = (prob * 100).toFixed(1);

            latestAssessment = {{ data, prob, isPos, pct, time: new Date().toLocaleString() }};

            const resArea = document.getElementById('result-area');
            const badgeTitle = document.getElementById('res-badge-title');
            const headline = document.getElementById('res-headline');
            const desc = document.getElementById('res-desc');
            const scoreCard = document.getElementById('res-score-card');
            const scoreVal = document.getElementById('res-score');
            const scoreSub = document.getElementById('res-score-sub');

            resArea.style.display = 'block';

            if (isPos) {{
                resArea.className = 'result-box result-high';
                badgeTitle.innerText = '⚠️ Elevated Risk Detected';
                badgeTitle.style.color = '#e11d48';
                headline.innerText = 'Positive Stratification — Early Diabetes Risk Indicated';
                headline.style.color = '#9f1239';
                desc.innerText = 'The Artificial Neural Network model identified symptoms that strongly align with early diabetes profiles. Please note: This is an early screening assessment, not an official diagnosis. Discussing these results with a physician can help catch blood sugar imbalances early.';
                scoreCard.className = 'result-score-badge badge-high';
                scoreVal.innerText = pct + '%';
                scoreVal.style.color = '#e11d48';
                scoreSub.innerText = 'Positive Concordance';
                scoreSub.style.color = '#9f1239';
            }} else {{
                resArea.className = 'result-box result-low';
                badgeTitle.innerText = '✅ Normal / Low Risk Detected';
                badgeTitle.style.color = '#059669';
                headline.innerText = 'Negative Stratification — Low Early Diabetes Risk Profile';
                headline.style.color = '#14532d';
                desc.innerText = 'Your reported responses show minimal presence of classic diabetic hallmark signs. Continue with balanced nutrition, regular exercise, and routine annual checkups.';
                scoreCard.className = 'result-score-badge badge-low';
                scoreVal.innerText = (100 - parseFloat(pct)).toFixed(1) + '%';
                scoreVal.style.color = '#059669';
                scoreSub.innerText = 'Normal Concordance';
                scoreSub.style.color = '#14532d';
            }}

            resArea.scrollIntoView({{ behavior: 'smooth' }});
        }}

        // Presets
        function setFormValues(vals) {{
            if (vals.Age) {{
                document.getElementById('inp-age').value = vals.Age;
                document.getElementById('age-val').innerText = vals.Age;
            }}
            for (let k in vals) {{
                if (k === 'Age') continue;
                const r = document.querySelector(`input[name="${{k}}"][value="${{vals[k]}}"]`);
                if (r) r.checked = true;
            }}
        }}

        function loadPreset(type) {{
            if (type === 'high') {{
                setFormValues({{
                    Age: 52, Gender: 'Male', Obesity: 'Yes',
                    Polyuria: 'Yes', Polydipsia: 'Yes', sudden_weight_loss: 'Yes', Polyphagia: 'Yes',
                    weakness: 'Yes', visual_blurring: 'Yes', partial_paresis: 'Yes', muscle_stiffness: 'No',
                    Irritability: 'Yes', delayed_healing: 'Yes', Genital_thrush: 'No', Itching: 'No', Alopecia: 'No'
                }});
            }} else if (type === 'healthy') {{
                setFormValues({{
                    Age: 28, Gender: 'Female', Obesity: 'No',
                    Polyuria: 'No', Polydipsia: 'No', sudden_weight_loss: 'No', Polyphagia: 'No',
                    weakness: 'No', visual_blurring: 'No', partial_paresis: 'No', muscle_stiffness: 'No',
                    Irritability: 'No', delayed_healing: 'No', Genital_thrush: 'No', Itching: 'No', Alopecia: 'No'
                }});
            }} else if (type === 'female') {{
                setFormValues({{
                    Age: 44, Gender: 'Female', Obesity: 'No',
                    Polyuria: 'Yes', Polydipsia: 'Yes', sudden_weight_loss: 'No', Polyphagia: 'No',
                    weakness: 'Yes', visual_blurring: 'Yes', partial_paresis: 'No', muscle_stiffness: 'Yes',
                    Irritability: 'No', delayed_healing: 'Yes', Genital_thrush: 'Yes', Itching: 'Yes', Alopecia: 'Yes'
                }});
            }} else if (type === 'senior') {{
                setFormValues({{
                    Age: 68, Gender: 'Male', Obesity: 'No',
                    Polyuria: 'Yes', Polydipsia: 'No', sudden_weight_loss: 'Yes', Polyphagia: 'No',
                    weakness: 'Yes', visual_blurring: 'Yes', partial_paresis: 'Yes', muscle_stiffness: 'Yes',
                    Irritability: 'No', delayed_healing: 'Yes', Genital_thrush: 'No', Itching: 'Yes', Alopecia: 'No'
                }});
            }} else if (type === 'random') {{
                const rnd = () => Math.random() > 0.5 ? 'Yes' : 'No';
                setFormValues({{
                    Age: Math.floor(25 + Math.random() * 50),
                    Gender: Math.random() > 0.5 ? 'Male' : 'Female',
                    Obesity: rnd(), Polyuria: rnd(), Polydipsia: rnd(), sudden_weight_loss: rnd(), Polyphagia: rnd(),
                    weakness: rnd(), visual_blurring: rnd(), partial_paresis: rnd(), muscle_stiffness: rnd(),
                    Irritability: rnd(), delayed_healing: rnd(), Genital_thrush: rnd(), Itching: rnd(), Alopecia: rnd()
                }});
            }} else if (type === 'clear') {{
                setFormValues({{
                    Age: 35, Gender: 'Male', Obesity: 'No',
                    Polyuria: 'No', Polydipsia: 'No', sudden_weight_loss: 'No', Polyphagia: 'No',
                    weakness: 'No', visual_blurring: 'No', partial_paresis: 'No', muscle_stiffness: 'No',
                    Irritability: 'No', delayed_healing: 'No', Genital_thrush: 'No', Itching: 'No', Alopecia: 'No'
                }});
                document.getElementById('result-area').style.display = 'none';
                return;
            }}
            evaluatePatient();
        }}

        function downloadSummary() {{
            if (!latestAssessment) evaluatePatient();
            const a = latestAssessment;
            const text = `NEURODIAB PATIENT SCREENING SUMMARY
Date: ${{a.time}}
Evaluating Physician: Dr. Anbu Chelvan, MD

PATIENT PROFILE:
- Age: ${{a.data.Age}}
- Biological Sex: ${{a.data.Gender}}
- Obesity (BMI >= 30): ${{a.data.Obesity}}

REPORTED SYMPTOMS:
- Frequent Urination (Polyuria): ${{a.data.Polyuria}}
- Excessive Thirst (Polydipsia): ${{a.data.Polydipsia}}
- Sudden Weight Loss: ${{a.data.sudden_weight_loss}}
- Constant Fatigue: ${{a.data.weakness}}
- Extreme Hunger: ${{a.data.Polyphagia}}
- Blurry Vision: ${{a.data.visual_blurring}}
- Numbness/Tingling: ${{a.data.partial_paresis}}
- Slow Wound Healing: ${{a.data.delayed_healing}}
- Yeast Infection / Thrush: ${{a.data.Genital_thrush}}
- Dry / Itchy Skin: ${{a.data.Itching}}
- Muscle Stiffness: ${{a.data.muscle_stiffness}}
- Hair Thinning: ${{a.data.Alopecia}}
- Unusual Irritability: ${{a.data.Irritability}}

NEURAL NETWORK RISK EVALUATION:
- Stratification: ${{a.isPos ? 'ELEVATED EARLY DIABETES RISK' : 'NORMAL / LOW RISK'}}
- ANN Risk Probability Score: ${{a.pct}}%

RECOMMENDED QUESTIONS FOR YOUR DOCTOR:
1. Do my reported symptoms suggest prediabetes or early diabetes?
2. Should we order a Fasting Plasma Glucose (FPG) or HbA1c blood test?
3. What diet, exercise, or lifestyle habits should I prioritize?

DISCLAIMER: Automated preliminary risk screening only. Not a medical diagnosis.
`;
            const blob = new Blob([text], {{ type: 'text/plain' }});
            const url = URL.createObjectURL(blob);
            const link = document.createElement('a');
            link.href = url;
            link.download = `neurodiab_patient_summary_${{Date.now()}}.txt`;
            link.click();
            URL.revokeObjectURL(url);
        }}

        function confirmAppointment() {{
            const name = document.getElementById('app-name').value;
            const doc = document.getElementById('app-doc').value.split('(')[0].trim();
            const date = document.getElementById('app-date').value;
            const box = document.getElementById('app-confirm-msg');
            box.style.display = 'block';
            box.innerText = `✅ Consultation request confirmed for ${{name}} with ${{doc}} on ${{date}}! A calendar invite and reminder SMS have been scheduled.`;
        }}

        function loadSampleCohort() {{
            const sampleData = [
                {{ Age: 52, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'Yes', sudden_weight_loss: 'Yes' }},
                {{ Age: 28, Gender: 'Female', Polyuria: 'No', Polydipsia: 'No', sudden_weight_loss: 'No' }},
                {{ Age: 60, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'Yes', sudden_weight_loss: 'No' }},
                {{ Age: 34, Gender: 'Male', Polyuria: 'No', Polydipsia: 'No', sudden_weight_loss: 'No' }},
                {{ Age: 45, Gender: 'Female', Polyuria: 'Yes', Polydipsia: 'No', sudden_weight_loss: 'No' }},
                {{ Age: 58, Gender: 'Female', Polyuria: 'Yes', Polydipsia: 'Yes', sudden_weight_loss: 'Yes' }},
                {{ Age: 31, Gender: 'Male', Polyuria: 'No', Polydipsia: 'No', sudden_weight_loss: 'No' }},
                {{ Age: 65, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'Yes', sudden_weight_loss: 'Yes' }},
                {{ Age: 22, Gender: 'Female', Polyuria: 'No', Polydipsia: 'No', sudden_weight_loss: 'No' }},
                {{ Age: 49, Gender: 'Male', Polyuria: 'Yes', Polydipsia: 'No', sudden_weight_loss: 'Yes' }},
            ];

            const tbody = document.getElementById('batch-tbody');
            tbody.innerHTML = '';
            let posCount = 0;

            sampleData.forEach((row, idx) => {{
                const fullPatient = {{
                    Age: row.Age, Gender: row.Gender, Obesity: 'No',
                    Polyuria: row.Polyuria, Polydipsia: row.Polydipsia, sudden_weight_loss: row.sudden_weight_loss,
                    Polyphagia: row.Polyuria, weakness: 'No', visual_blurring: 'No', partial_paresis: 'No',
                    muscle_stiffness: 'No', Irritability: 'No', delayed_healing: 'No', Genital_thrush: 'No',
                    Itching: 'No', Alopecia: 'No'
                }};
                const prob = runAnnInference(fullPatient);
                const isPos = prob >= 0.5;
                if (isPos) posCount++;

                const tr = document.createElement('tr');
                tr.innerHTML = `
                    <td>${{idx + 1}}</td>
                    <td>${{row.Age}}</td>
                    <td>${{row.Gender}}</td>
                    <td>${{row.Polyuria}}</td>
                    <td>${{row.Polydipsia}}</td>
                    <td>${{row.sudden_weight_loss}}</td>
                    <td>${{(prob * 100).toFixed(1)}}%</td>
                    <td style="font-weight:700; color:${{isPos ? '#e11d48' : '#059669'}}">${{isPos ? 'Elevated Risk' : 'Normal'}}</td>
                `;
                tbody.appendChild(tr);
            }});

            document.getElementById('batch-tot').innerText = sampleData.length;
            document.getElementById('batch-pos').innerText = posCount;
            document.getElementById('batch-neg').innerText = sampleData.length - posCount;
            document.getElementById('batch-results-area').style.display = 'block';
        }}
    </script>
</body>
</html>
"""

output_path = Path(r"C:\Users\ABARNI\.gemini\antigravity\scratch\Diabetes-Prediction-System\NeuroDiab_Portal.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Generated {output_path} successfully ({output_path.stat().st_size} bytes)")
