"""
Task 2: CSV-Based Student Data Analysis
Run: python student_analysis.py
Install: pip install -r requirements.txt
"""
from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).with_name("student_data.csv")
SUBJECTS = ["Python", "Java", "Mathematics"]

def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    students = pd.read_csv(DATA_FILE)

    required = ["Student", "Python", "Java", "Mathematics", "Attendance"]
    missing = [column for column in required if column not in students.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Basic data cleaning
    students = students.drop_duplicates()
    for column in SUBJECTS + ["Attendance"]:
        students[column] = pd.to_numeric(students[column], errors="coerce")
    students = students.dropna(subset=required)

    students["Average"] = students[SUBJECTS].mean(axis=1).round(2)
    students["Result"] = students["Average"].apply(
        lambda score: "Needs Support" if score < 70 else "Satisfactory"
    )

    print("\nSTUDENT PERFORMANCE REPORT")
    print(students.to_string(index=False))

    print("\nSUBJECT-WISE AVERAGES")
    print(students[SUBJECTS].mean().round(2).to_string())

    topper = students.loc[students["Average"].idxmax()]
    print(f"\nTop-performing student: {topper['Student']} "
          f"({topper['Average']:.2f} average)")

    print("\nStudents below 70 average:")
    below_threshold = students[students["Average"] < 70]
    if below_threshold.empty:
        print("None")
    else:
        print(below_threshold[["Student", "Average"]].to_string(index=False))

    output_file = Path(__file__).with_name("student_analysis_results.csv")
    students.to_csv(output_file, index=False)
    print(f"\nSaved detailed results to: {output_file.name}")

if __name__ == "__main__":
    main()
