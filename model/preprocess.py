import pandas as pd
def build_input(age, experience, education, job_title, country):
    return pd.DataFrame([{
        "Age": age,
        "Years of Experience": experience,
        "Education Level": education,
        "Job Title": job_title,
        "Country": country,
    }])
