# Salary Predictor

This is my final project for the AI/ML course. It's a small web app that predicts a person's yearly salary from five things: age, years of experience, education level, job title and country. I trained a Random Forest model and built the interface with Streamlit.

## Demo
https://salary-predictor-fdxhts7ldzcxv6ddt8zojp.streamlit.app/

## Dataset
I used the "Salary by Job Title and Country" dataset from Kaggle:
https://www.kaggle.com/datasets/amirmahdiabbootalebi/salary-by-job-title-and-country

It had 6,704 rows at the start. After cleaning, 3,475 rows were left.

## What I did
1. Removed rows with missing values and 4 salaries that were clearly wrong (less than 1,000).
2. Fixed the education labels so each level has one name only.
3. Grouped job titles that appeared fewer than 20 times into "Other".
4. Removed duplicate rows. At first my results looked too good, and I found that many rows were repeated, so the same row could end up in both the training and test sets. After removing them the score dropped a little, but it's a more honest result.
5. I did not use gender and race as inputs, because I don't think a salary prediction should depend on them.
6. Compared three models, then tuned the best one with GridSearchCV.

## Results
| Model | MAE | R² |
|---|---|---|
| Linear Regression | 15,663 | 0.840 |
| Gradient Boosting | 12,002 | 0.914 |
| Random Forest | 6,290 | 0.955 |

After tuning, the Random Forest got a MAE of about 6,269 dollars and an R² of 0.954 on the test set. Tuning didn't change much, so the default settings were already good.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Files
- `salary_prediction.ipynb`: the full notebook (exploration, cleaning, training, evaluation)
- `app.py`: the Streamlit app
- `model/`: the saved model, the dropdown options and the code that loads it

## Limitations
The data only covers some job titles and countries, so the app can't be trusted for jobs outside of them. The dataset is also fairly small.

## Team
- Elsayed Khattab Elsayed Ibrahim: did the whole project (data cleaning, analysis, model training, the app and deployment)
