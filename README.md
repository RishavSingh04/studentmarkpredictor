# Student Performance Prediction System

An end-to-end Machine Learning application that predicts student final exam scores (`0–100`) from study habits, attendance, prior academic performance, sleep, and support factors. Built with **Python**, **Scikit-learn**, **Pandas**, **Plotly**, **Seaborn**, and **Streamlit**, plus a static browser-ready **GitHub Pages** version (`index.html`) powered by the exact exported Scikit-learn model weights.

---

## Live Links

- **GitHub Repository**: https://github.com/RishavSingh04/studentmarkpredictor
- **GitHub Pages (Runs Directly in Browser)**: https://rishavsingh04.github.io/studentmarkpredictor/

---

## Project Submission Guidelines Checklist

| Requirement | File(s) | Description |
| :--- | :--- | :--- |
| **1. Code File** | `app.py`, `train_model.py`, `generate_data.py`, `ui_theme.py` | Complete Python source code for data generation, ML training/evaluation, and the interactive Streamlit UI |
| **2. Dataset** | `student_performance.csv` | 1,000 student records across 11 columns (numeric + categorical predictors and `final_score` target) |
| **3. Requirements File** | `requirements.txt` | All Python dependencies (`pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`, `plotly`, `streamlit`, `joblib`, `fpdf2`) |
| **4. Project Report** | `Project_Report.pdf` | Technical report covering overview, dataset schema, methodology, evaluation results, and UI screenshots |

---

## Dataset & Feature Schema

`student_performance.csv` contains **1,000 student records** with the following columns:

| Column | Type | Range / Values | Description |
| :--- | :--- | :--- | :--- |
| `student_id` | String | `STU1001` – `STU2000` | Unique student identifier |
| `hours_studied` | Numeric | `1.0` – `10.0` | Average daily study hours |
| `attendance_pct` | Numeric | `50.0` – `100.0` | Class attendance percentage |
| `previous_score` | Numeric | `35.0` – `98.0` | Previous exam score |
| `sleep_hours` | Numeric | `4.0` – `9.5` | Average nightly sleep duration |
| `practice_tests_completed` | Integer | `0` – `10` | Number of practice tests completed |
| `tutoring_sessions` | Integer | `0` – `5` | Monthly tutoring sessions attended |
| `extracurricular` | Categorical | `Yes`, `No` | Participation in extracurricular activities |
| `internet_access` | Categorical | `Yes`, `No` | Home internet availability |
| `parental_support` | Categorical | `Low`, `Medium`, `High` | Level of parental academic support |
| `final_score` | Numeric (Target) | `0.0` – `100.0` | Final exam score |

---

## Machine Learning Pipeline & Model Evaluation

1. **Preprocessing (`ColumnTransformer`)**:
   - Numeric features standardized with `StandardScaler`.
   - Categorical features encoded with `OneHotEncoder(handle_unknown="ignore")`.
2. **Train–Test Split**: 80% training (`800` rows) / 20% testing (`200` rows), `random_state=42`.
3. **Model Comparison**:

| Algorithm | R² Score | MAE (pts) | RMSE (pts) | Status |
| :--- | :---: | :---: | :---: | :--- |
| **Linear Regression** | **0.9028** | **2.5316** | **3.0993** | **Selected** |
| Gradient Boosting Regressor | 0.8886 | 2.6671 | 3.3182 | Evaluated |
| Random Forest Regressor | 0.8775 | 2.7816 | 3.4794 | Evaluated |

---

## Application Features

- **Predict**: Interactive sliders and dropdowns for a student's profile, real-time predicted score, grade tier (`A`/`B`/`C`/`D`), expected `±MAE` error band, cohort benchmark chart, and personalized study recommendations.
- **Analytics**: Dynamic cohort filters (`Parental Support`, `Extracurricular`), KPI summary cards, scatter plot (`Hours Studied vs. Final Score`), score histogram, correlation matrix heatmap, and sample records table.
- **Model Evaluation**: Side-by-side regressor comparison table, top feature weights chart, and Actual vs. Predicted scatter plot.
- **Batch CSV**: Sample CSV download, bulk CSV upload, in-app inference, and downloadable predictions with assigned grades.

---

## Project Structure

```text
student-performance-prediction/
├── .streamlit/
│   └── config.toml                # Streamlit light SaaS theme configuration
├── screenshots/
│   ├── 01_predict_performance.png # Predict workspace UI screenshot
│   ├── 02_dataset_analytics.png   # Analytics & correlation UI screenshot
│   └── 03_model_evaluation.png    # Model evaluation UI screenshot
├── app.py                         # Main Streamlit web application
├── ui_theme.py                    # Modular CSS & reusable UI components
├── train_model.py                 # Preprocessing, training & evaluation script
├── generate_data.py               # Reproducible synthetic dataset generator
├── generate_report.py             # Generates Project_Report.pdf
├── index.html                     # Static browser app for GitHub Pages
├── web_data.js                    # Exported Scikit-learn weights, metrics & records
├── student_performance.csv        # 1,000-record dataset
├── model.joblib                   # Persisted best Scikit-learn pipeline
├── metrics.json                   # Saved evaluation metrics & feature weights
├── requirements.txt               # Python package dependencies
├── Project_Report.pdf             # Final submission report PDF
└── README.md                      # Project documentation
```

---

## How to Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Regenerate dataset and retrain models
python generate_data.py
python train_model.py

# 3. Launch the Streamlit application
streamlit run app.py
```
