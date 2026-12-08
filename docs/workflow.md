# InboxPilot AI — Workflow

## 1. Overview

InboxPilot AI automates customer support message processing. It classifies incoming messages into predefined support categories and generates policy-based draft replies for selected messages.

The current implementation uses Python keyword rules and predefined response templates. It does not call an external LLM API.

## 2. Input

- `data/input/support_messages_200.csv` — customer support messages.
- `config/reply_policy.txt` — company support and response policies.

## 3. Processing Steps

1. Load the CSV file using Pandas.
2. Validate required columns, missing messages and duplicate message IDs.
3. Normalize message text.
4. Classify each message into exactly one of eight predefined intents.
5. Detect English or Hinglish using keyword-based language detection.
6. Generate draft replies using predefined policy-based templates.
7. Validate reply length, allowed intents, STOP handling and prohibited job guarantees.
8. Export results to CSV and Excel.

## 4. Supported Intents

- `payment_failed`
- `refund_request`
- `certificate_not_received`
- `login_issue`
- `course_access`
- `price_question`
- `job_guarantee_question`
- `stop_messages`

## 5. Output

- `data/output/inboxpilot_results.csv`
- `data/output/inboxpilot_results.xlsx`

The Excel workbook contains three sheets:

- `All_Classifications`
- `10_Draft_Replies`
- `Intent_Counts`

The CSV contains exactly these columns:

`message_id,intent,draft_reply`

Only 10 selected messages receive draft replies.

## 6. Execution

Run the workflow from the project root:

```powershell
uv run --active python -m inboxpilot.main
```

Run automated tests:

```powershell
uv run --active pytest -v
```

## 7. Implementation Notes

- The current implementation is deterministic and rule-based.
- No API key or external LLM service is required.
- Prompt files are reference artifacts and are not executed by the current Python pipeline.
- The workflow can be rerun locally using the supplied input data and Python environment.
