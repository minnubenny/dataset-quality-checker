from src.load_data import load_dataset
from src.missing_values import analyze_missing_values
from src.class_imbalance import analyze_class_imbalance
from src.duplicates import analyze_duplicates
from src.leakage_check import check_data_leakage

DATA_PATH = "heart/heart.csv"
LABEL_COL = "target"
REPORT_PATH = "reports/quality_report.txt"

df = load_dataset(DATA_PATH)

with open(REPORT_PATH, "w") as report:
    report.write("===== DATASET QUALITY REPORT =====\n\n")

    # Missing values
    missing_count, missing_percent = analyze_missing_values(df)
    report.write("Missing Values (count):\n")
    report.write(str(missing_count) + "\n\n")

    # Duplicates
    dup_count, dup_percent = analyze_duplicates(df)
    report.write(f"Duplicate Rows: {dup_count} ({dup_percent:.2f}%)\n\n")

    # Class imbalance
    class_counts, imbalance_ratio = analyze_class_imbalance(df, LABEL_COL)
    report.write("Class Distribution:\n")
    report.write(str(class_counts) + "\n")
    report.write(f"\nImbalance Ratio: {imbalance_ratio:.2f}\n\n")

    # Leakage
    leakage = check_data_leakage(df, LABEL_COL)
    report.write(f"Data Leakage Detected: {leakage}\n")

print("✅ Quality report saved to reports/quality_report.txt")

