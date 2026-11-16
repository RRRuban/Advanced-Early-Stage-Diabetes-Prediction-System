"""NeuroDiab Pro Root Entry Point.
Executes the advanced application located in NeuroDiab_Review1_Code_Graphs/app.py.
"""
from pathlib import Path
import runpy

app_path = Path(__file__).resolve().parent / "NeuroDiab_Review1_Code_Graphs" / "app.py"
runpy.run_path(str(app_path), run_name="__main__")
