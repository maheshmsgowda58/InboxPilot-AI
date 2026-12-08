
from pathlib import Path

import pandas as pd


def export_results(
    results: pd.DataFrame,
    output_dir: str = "data/output",
) -> tuple[Path, Path]:
    """
    Export support classification results to CSV and Excel.

    Required columns:
    message_id, intent, draft_reply
    """
    required_columns = ["message_id", "intent", "draft_reply"]

    missing_columns = [
        column for column in required_columns
        if column not in results.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Keep only the required submission columns.
    submission = results[required_columns].copy()

    # Save CSV.
    csv_path = output_path / "inboxpilot_results.csv"
    submission.to_csv(csv_path, index=False, encoding="utf-8-sig")

    # Save Excel workbook.
    excel_path = output_path / "inboxpilot_results.xlsx"

    intent_counts = (
        submission["intent"]
        .value_counts()
        .rename_axis("intent")
        .reset_index(name="message_count")
    )

    draft_samples = submission[
        submission["draft_reply"].fillna("").str.strip() != ""
    ]

    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        submission.to_excel(
            writer,
            sheet_name="All_Classifications",
            index=False,
        )

        draft_samples.to_excel(
            writer,
            sheet_name="10_Draft_Replies",
            index=False,
        )

        intent_counts.to_excel(
            writer,
            sheet_name="Intent_Counts",
            index=False,
        )

    return csv_path, excel_path


if __name__ == "__main__":
    print("Exporter module loaded successfully.")
