# Student Performance Prediction System

An end-to-end Machine Learning web application built with **Python**, **Scikit-learn**, **Pandas**, **Plotly**, **Seaborn**, and **Streamlit** to predict student final exam scores based on study habits, attendance, and academic background.

## Project Structure

- `app.py` — Interactive Streamlit web application (Single Prediction, Dataset & Analytics, Model Evaluation, Batch CSV Prediction)
- `train_model.py` — Data preprocessing, model training, evaluation, and model persistence (`model.joblib`, `metrics.json`)
- `generate_data.py` — Reproducible synthetic dataset generator (`student_performance.csv`)
- `student_performance.csv` — Dataset of 1,000 student records
- `requirements.txt` — Python package dependencies
- `Project_Report.pdf` — Project overview, methodology, evaluation results, and UI screenshots

## Quick Start

```bash
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```
