import json
from pathlib import Path
import joblib
from model.preprocess import build_input
BASE = Path(__file__).parent
model = joblib.load(BASE / "salary_model (1).pkl")
options = json.loads((BASE / "options.json").read_text())
def inference(age, experience, education, job_title, country):
   
    data = build_input(age, experience, education, job_title, country)
    return float(model.predict(data)[0])
