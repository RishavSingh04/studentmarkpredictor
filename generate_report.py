"""
Generate Project_Report.pdf using a clean, academic booktabs-style technical report template.

Avoids generic decorative banners and heavy boxed tables in favor of
left-aligned editorial typography, horizontal-rule tables, natural prose,
and framed UI figures with captions.
"""

import json
from pathlib import Path

from fpdf import FPDF

BASE_DIR = Path(__file__).parent
METRICS_PATH = BASE_DIR / "metrics.json"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
OUTPUT_PDF = BASE_DIR / "Project_Report.pdf"

# Understated editorial palette
INK = (17, 24, 39)        # #111827
BODY = (55, 65, 81)       # #374151
MUTED = (107, 114, 128)   # #6B7280
RULE = (209, 213, 219)    # #D1D5DB
RULE_DARK = (31, 41, 55)  # #1F2937
ROW_ALT = (249, 250, 251) # #F9FAFB


class TechnicalReportPDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "", 8.5)
        self.set_text_color(*MUTED)
        self.cell(0, 6, "Student Performance Prediction System  |  Technical Project Report", align="L")
        self.ln(4)
        self.set_draw_color(*RULE)
        self.set_line_width(0.2)
        self.line(15, self.get_y(), 195, self.get_y())
        self.ln(6)

    def footer(self):
        self.set_y(-14)
        self.set_draw_color(*RULE)
        self.set_line_width(0.2)
        self.line(15, self.get_y() - 2, 195, self.get_y() - 2)
        self.set_font("Helvetica", "", 8.5)
        self.set_text_color(*MUTED)
        self.cell(0, 8, f"Page {self.page_no()}", align="R")

    def heading(self, label: str):
        self.ln(3)
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(*INK)
        self.cell(0, 7, label, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*RULE)
        self.set_line_width(0.25)
        self.line(15, self.get_y(), 195, self.get_y())
        self.ln(3.5)

    def paragraph(self, text: str):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*BODY)
        self.multi_cell(0, 5.4, text)
        self.ln(2.5)

    def booktabs_table(self, headers: list[str], rows: list[list[str]], widths: list[int], aligns: list[str], bold_row_idx: int | None = None):
        # Top heavy rule
        self.set_draw_color(*RULE_DARK)
        self.set_line_width(0.5)
        self.line(15, self.get_y(), 15 + sum(widths), self.get_y())
        self.ln(1)

        # Header row
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*INK)
        for h, w, a in zip(headers, widths, aligns):
            self.cell(w, 7, h, align=a)
        self.ln(7)

        # Mid rule
        self.set_line_width(0.3)
        self.line(15, self.get_y(), 15 + sum(widths), self.get_y())
        self.ln(1)

        # Data rows
        for idx, row in enumerate(rows):
            is_bold = bold_row_idx is not None and idx == bold_row_idx
            self.set_font("Helvetica", "B" if is_bold else "", 9)
            self.set_text_color(*(INK if is_bold else BODY))
            if idx % 2 == 1:
                self.set_fill_color(*ROW_ALT)
                fill = True
            else:
                fill = False
            for val, w, a in zip(row, widths, aligns):
                self.cell(w, 6.8, val, align=a, fill=fill)
            self.ln(6.8)

        # Bottom heavy rule
        self.set_draw_color(*RULE_DARK)
        self.set_line_width(0.5)
        self.line(15, self.get_y(), 15 + sum(widths), self.get_y())
        self.ln(4)

    def framed_figure(self, image_path: Path, caption: str, note: str, img_w: float = 178):
        if not image_path.exists():
            return
        # Compute proportional height from image dimensions using fpdf2's internal info or fixed box
        y_start = self.get_y()
        self.image(str(image_path), x=16, w=img_w)
        y_end = self.get_y()
        # Subtle hairline border around screenshot
        self.set_draw_color(*RULE)
        self.set_line_width(0.3)
        self.rect(16, y_start, img_w, y_end - y_start)
        self.set_xy(15, y_end + 3)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*INK)
        self.multi_cell(0, 4.8, caption)
        self.set_x(15)
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*MUTED)
        self.multi_cell(0, 4.6, note)
        self.ln(4)


def build_report():
    metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))

    pdf = TechnicalReportPDF()
    pdf.set_margins(15, 16, 15)
    pdf.set_auto_page_break(auto=True, margin=18)

    # --- Page 1: Editorial Header, Overview, Dataset, Methodology, Results ---
    pdf.add_page()

    # Clean editorial title block
    pdf.set_font("Helvetica", "B", 8.5)
    pdf.set_text_color(*MUTED)
    pdf.cell(0, 5, "TECHNICAL PROJECT REPORT", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)

    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(*INK)
    pdf.cell(0, 10, "Student Performance Prediction System", new_x="LMARGIN", new_y="NEXT")

    pdf.set_font("Helvetica", "", 10.5)
    pdf.set_text_color(*BODY)
    pdf.cell(0, 6, "Supervised Regression Modeling and Interactive Academic Analytics Application", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Metadata bar
    pdf.set_draw_color(*RULE_DARK)
    pdf.set_line_width(0.6)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(2.5)
    pdf.set_font("Helvetica", "", 8.8)
    pdf.set_text_color(*MUTED)
    pdf.cell(60, 5, "Stack: Python 3.12, Scikit-learn, Streamlit")
    pdf.cell(60, 5, f"Dataset: {metrics['dataset_rows']} Student Records")
    pdf.cell(60, 5, f"Best Model: {metrics['best_model']} (R2 = {metrics['models'][metrics['best_model']]['r2']:.4f})", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1.5)
    pdf.set_draw_color(*RULE)
    pdf.set_line_width(0.2)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(4)

    # Overview
    pdf.heading("1. Overview & Problem Statement")
    pdf.paragraph(
        "Early identification of academic risk allows educators and students to adjust study habits before final "
        "examinations. This project implements a supervised machine learning pipeline and web interface that "
        "estimates a student's final exam score (0-100) from nine behavioral, academic, and support indicators. "
        "Beyond single-student prediction, the application provides cohort-level exploratory analytics, model "
        "diagnostics, and batch CSV inference."
    )

    # Dataset Schema Table
    pdf.heading("2. Dataset & Feature Schema")
    pdf.paragraph(
        "The dataset (student_performance.csv) contains 1,000 synthetic student records across 11 columns: "
        "a unique identifier, six numeric predictors, three categorical predictors, and the continuous target final_score."
    )
    pdf.booktabs_table(
        headers=["Feature Group", "Columns", "Type / Range"],
        rows=[
            ["Study & Attendance", "hours_studied, attendance_pct", "Numeric (1.0-10.0 hrs; 50-100%)"],
            ["Prior Preparation", "previous_score, practice_tests_completed", "Numeric (35-98 pts; 0-10 tests)"],
            ["Support & Routine", "sleep_hours, tutoring_sessions", "Numeric (4.0-9.5 hrs; 0-5/month)"],
            ["Background", "extracurricular, internet_access, parental_support", "Categorical (Yes/No; Low/Med/High)"],
            ["Target Variable", "final_score", "Numeric (0.0-100.0)"],
        ],
        widths=[42, 78, 60],
        aligns=["L", "L", "L"],
    )

    # Methodology
    pdf.heading("3. Preprocessing & Modeling Pipeline")
    pdf.paragraph(
        "Input features are processed through a Scikit-learn ColumnTransformer that standardizes numeric attributes "
        "(StandardScaler) and one-hot encodes categorical attributes (OneHotEncoder). Using an 80/20 train-test split "
        f"({metrics['train_rows']} training, {metrics['test_rows']} test samples), three regression algorithms were "
        "evaluated: Linear Regression, Gradient Boosting Regressor, and Random Forest Regressor."
    )

    # Evaluation Table
    pdf.heading("4. Model Evaluation Results")
    sorted_models = sorted(metrics["models"].items(), key=lambda x: x[1]["r2"], reverse=True)
    eval_rows = []
    for name, stats in sorted_models:
        status = "Selected" if name == metrics["best_model"] else "Baseline"
        eval_rows.append([name, f"{stats['r2']:.4f}", f"{stats['mae']:.4f}", f"{stats['rmse']:.4f}", status])

    pdf.booktabs_table(
        headers=["Algorithm", "R2 Score", "MAE (pts)", "RMSE (pts)", "Status"],
        rows=eval_rows,
        widths=[58, 30, 30, 32, 30],
        aligns=["L", "R", "R", "R", "R"],
        bold_row_idx=0,
    )
    pdf.paragraph(
        "Linear Regression achieved the highest test accuracy (R2 = 0.9028, MAE = 2.53 pts), outperforming ensemble "
        "tree models because the underlying relationship between study effort, attendance, prior scores, and final "
        "outcomes is predominantly additive."
    )

    # --- Page 2: Prediction UI ---
    pdf.add_page()
    pdf.heading("5. Application Interface & Output")
    pdf.framed_figure(
        SCREENSHOTS_DIR / "01_predict_performance.png",
        "Figure 1: Interactive Prediction Workspace",
        "Users adjust study, attendance, and support parameters on the left to view the predicted final score, "
        "expected MAE error band, cohort benchmark comparison, and tailored study recommendations.",
    )

    # --- Page 3: Dataset & Analytics UI ---
    pdf.add_page()
    pdf.framed_figure(
        SCREENSHOTS_DIR / "02_dataset_analytics.png",
        "Figure 2: Cohort Analytics & Correlation Diagnostics",
        "Interactive cohort filtering paired with distribution histograms, scatter plots, a numeric feature "
        "correlation matrix, and a live preview of student records.",
    )

    # --- Page 4: Model Evaluation UI ---
    pdf.add_page()
    pdf.framed_figure(
        SCREENSHOTS_DIR / "03_model_evaluation.png",
        "Figure 3: Model Comparison & Residual Diagnostics",
        "Side-by-side comparison of candidate regressors alongside top feature weights and an actual-versus-predicted "
        "scatter plot against the ideal fit line.",
    )

    pdf.output(str(OUTPUT_PDF))
    print(f"Generated {OUTPUT_PDF}")


if __name__ == "__main__":
    build_report()
