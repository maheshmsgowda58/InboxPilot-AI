
from pathlib import Path

import pandas as pd

from inboxpilot.classifier import classify_message
from inboxpilot.reply_generator import generate_reply
from inboxpilot.validator import validate_reply
from inboxpilot.exporter import export_results


INPUT_FILE = Path("data/input/support_messages_200.csv")

SAMPLE_MESSAGE_IDS = [
    "M001",
    "M002",
    "M004",
    "M005",
    "M006",
    "M010",
    "M012",
    "M016",
    "M017",
    "M031",
]


def main():
    print("=" * 60)
    print("       INBOXPILOT AI - SUPPORT INBOX AUTOMATION")
    print("=" * 60)

    # 1. Check and load input data.
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input dataset not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    required_columns = {"message_id", "received_at", "message"}

    if not required_columns.issubset(df.columns):
        raise ValueError(
            f"Dataset must contain columns: {required_columns}"
        )

    if df["message_id"].duplicated().any():
        raise ValueError("Duplicate message IDs found in the dataset.")

    if df["message"].isna().any():
        raise ValueError("Some messages are empty.")

    print(f"\nLoaded messages: {len(df)}")

    # 2. Classify every message.
    df["intent"] = df["message"].apply(classify_message)

    print("Intent classification completed.")

    # 3. Generate replies for exactly 10 selected messages.
    missing_ids = set(SAMPLE_MESSAGE_IDS) - set(df["message_id"])

    if missing_ids:
        raise ValueError(
            f"Selected sample IDs not found: {sorted(missing_ids)}"
        )

    df["draft_reply"] = ""

    sample_mask = df["message_id"].isin(SAMPLE_MESSAGE_IDS)

    for index, row in df.loc[sample_mask].iterrows():
        intent = row["intent"]
        message = row["message"]

        reply = generate_reply(intent, message)

        # 4. Validate each generated reply.
        errors = validate_reply(intent, reply)

        if errors:
            error_details = "; ".join(errors)
            raise ValueError(
                f"Validation failed for {row['message_id']}: "
                f"{error_details}"
            )

        df.at[index, "draft_reply"] = reply

    # 5. Confirm exactly 10 replies were generated.
    populated_replies = (
        df["draft_reply"].fillna("").str.strip() != ""
    ).sum()

    if populated_replies != 10:
        raise ValueError(
            f"Expected exactly 10 drafts, got {populated_replies}."
        )

    print(f"Draft replies generated: {populated_replies}")
    print("All generated replies passed validation.")

    # 6. Prepare required submission columns.
    results = df[["message_id", "intent", "draft_reply"]].copy()

    # 7. Export CSV and Excel.
    csv_path, excel_path = export_results(results)

    # 8. Display summary.
    print("\nIntent distribution:")
    print(results["intent"].value_counts().to_string())

    print("\nOutput files created:")
    print(f"CSV:   {csv_path}")
    print(f"Excel: {excel_path}")

    print("\n" + "=" * 60)
    print("       WORKFLOW COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    main()
