from pathlib import Path
import pandas as pd

from evidently import Report
from evidently.presets import DataDriftPreset


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DRIFT_DIR = ROOT / "drift"

FEATURE_COLUMNS = [
    "tenure_months",
    "monthly_charges",
    "contract",
    "internet_service",
    "support_calls",
]


def main():
    # Load original datasets
    reference_raw = pd.read_csv(DATA_DIR / "churn_v1.csv")
    current_raw = pd.read_csv(DATA_DIR / "churn_v2.csv")

    # Normalize the different column name
    current_raw = current_raw.rename(
        columns={"monthly_fee": "monthly_charges"}
    )

    # Keep only model input features
    reference = reference_raw[FEATURE_COLUMNS].copy()
    current = current_raw[FEATURE_COLUMNS].copy()

    # Deliberately introduce data drift
    current["monthly_charges"] = (
        current["monthly_charges"] * 1.25
    ).round(2)

    current["support_calls"] = current["support_calls"] + 2

    # Shift part of the contract distribution
    contract_indices = current.index[
        current["contract"].isin(["one-year", "two-year"])
    ][::2]

    current.loc[contract_indices, "contract"] = "month-to-month"

    # Save the deliberately shifted requests
    DRIFT_DIR.mkdir(parents=True, exist_ok=True)

    current.to_csv(
        DRIFT_DIR / "drifted_requests.csv",
        index=False
    )

    # Generate Evidently Data Drift Report
    report = Report(
        metrics=[
            DataDriftPreset(columns=FEATURE_COLUMNS)
        ],
        include_tests=True,
    )

    snapshot = report.run(
        reference_data=reference,
        current_data=current,
    )

    # Export reports
    snapshot.save_html(
        str(DRIFT_DIR / "drift_report.html")
    )

    snapshot.save_json(
        str(DRIFT_DIR / "drift_report.json")
    )

    print("\n========== DATA DRIFT REPORT ==========")
    print(f"Reference records: {len(reference)}")
    print(f"Current records: {len(current)}")
    print(f"Features analyzed: {len(FEATURE_COLUMNS)}")

    print("\nGenerated files:")
    print("drift/drifted_requests.csv")
    print("drift/drift_report.html")
    print("drift/drift_report.json")

    print("\nData Drift Report generated successfully!")


if __name__ == "__main__":
    main()
