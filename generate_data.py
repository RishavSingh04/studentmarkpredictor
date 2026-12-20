"""
Dataset Generator for Student Performance Prediction System.

Generates a realistic synthetic dataset of 1,000 student records
and saves it to `student_performance.csv`.
"""

import numpy as np
import pandas as pd


def generate_student_dataset(n_samples: int = 1000, seed: int = 42) -> pd.DataFrame:
    """Generate a synthetic student performance dataset with realistic correlations."""
    rng = np.random.default_rng(seed)

    student_ids = [f"STU{1001 + i}" for i in range(n_samples)]
    hours_studied = np.round(rng.uniform(1.0, 10.0, n_samples), 1)
    attendance_pct = np.round(np.clip(rng.normal(82.0, 11.0, n_samples), 50.0, 100.0), 1)
    previous_score = np.round(np.clip(rng.normal(70.0, 14.0, n_samples), 35.0, 98.0), 1)
    sleep_hours = np.round(np.clip(rng.normal(7.0, 1.1, n_samples), 4.0, 9.5), 1)
    practice_tests = rng.integers(0, 11, n_samples)
    tutoring_sessions = rng.integers(0, 6, n_samples)

    extracurricular = rng.choice(["Yes", "No"], size=n_samples, p=[0.45, 0.55])
    internet_access = rng.choice(["Yes", "No"], size=n_samples, p=[0.85, 0.15])
    parental_support = rng.choice(
        ["Low", "Medium", "High"], size=n_samples, p=[0.2, 0.5, 0.3]
    )

    support_bonus = np.where(
        parental_support == "High", 3.5, np.where(parental_support == "Medium", 1.5, 0.0)
    )
    extra_bonus = np.where(extracurricular == "Yes", 1.2, 0.0)
    internet_bonus = np.where(internet_access == "Yes", 1.8, 0.0)
    sleep_effect = -1.2 * np.abs(sleep_hours - 7.5)

    noise = rng.normal(0, 3.2, n_samples)

    raw_score = (
        10.0
        + 2.6 * hours_studied
        + 0.22 * attendance_pct
        + 0.48 * previous_score
        + 1.1 * practice_tests
        + 0.9 * tutoring_sessions
        + support_bonus
        + extra_bonus
        + internet_bonus
        + sleep_effect
        + noise
    )
    final_score = np.round(np.clip(raw_score, 0.0, 100.0), 1)

    df = pd.DataFrame(
        {
            "student_id": student_ids,
            "hours_studied": hours_studied,
            "attendance_pct": attendance_pct,
            "previous_score": previous_score,
            "sleep_hours": sleep_hours,
            "practice_tests_completed": practice_tests,
            "tutoring_sessions": tutoring_sessions,
            "extracurricular": extracurricular,
            "internet_access": internet_access,
            "parental_support": parental_support,
            "final_score": final_score,
        }
    )
    return df


if __name__ == "__main__":
    df = generate_student_dataset()
    output_path = "student_performance.csv"
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} records and saved to {output_path}")
