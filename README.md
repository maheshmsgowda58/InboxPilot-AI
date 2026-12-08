# InboxPilot AI

### Intelligent Support Inbox Automation System

InboxPilot AI is a Python-based support inbox automation workflow developed for the Beep technical assessment.

It processes customer support messages, classifies each message into one of eight predefined intents, generates policy-based draft replies for ten selected messages, validates the replies, and exports the results to CSV and Excel.

## Features

- Classifies all 200 support messages.
- Supports eight predefined customer support intents.
- Generates ten policy-based draft replies.
- Supports English and basic Hinglish keyword detection.
- Validates reply length and policy restrictions.
- Exports results to CSV and Excel.
- Includes automated tests.

## Technology Stack

- Python 3.12+
- pandas
- openpyxl
- pytest
- uv

## Project Structure

```text
InboxPilot-AI/
├── config/
│   └── reply_policy.txt
├── data/
│   ├── input/
│   │   └── support_messages_200.csv
│   └── output/
├── docs/
│   ├── architecture.md
│   ├── cost_analysis.md
│   ├── limitations.md
│   └── workflow.md
├── prompts/
│   ├── classification_prompt.txt
│   └── reply_generation_prompt.txt
├── src/
│   └── inboxpilot/
│       ├── __init__.py
│       ├── classifier.py
│       ├── exporter.py
│       ├── language_detector.py
│       ├── main.py
│       ├── policy_loader.py
│       ├── reply_generator.py
│       └── validator.py
├── tests/
│   ├── test_classifier.py
│   └── test_policy_compliance.py
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## Setup

### Prerequisites

- Python 3.12 or later.
- uv (recommended) or pip.

### Option 1: Install Using uv (Recommended)

Install uv if it is not already installed:

https://docs.astral.sh/uv/

From the project root directory, run:

```powershell
uv sync
```

### Option 2: Install Using pip

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Run the Workflow

Using uv:

```powershell
uv run --active python -m inboxpilot.main
```

Using pip after activating the virtual environment:

```powershell
python -m inboxpilot.main
```

The workflow reads the input CSV and policy configuration, classifies messages, generates ten draft replies, validates the results, and exports the output files.

## Run Tests

Using uv:

```powershell
uv run --active pytest -v
```

Using pip:

```powershell
pytest -v
```

## Output Files

The workflow generates:

- `data/output/inboxpilot_results.csv`
- `data/output/inboxpilot_results.xlsx`

Both output files contain exactly three columns:

- `message_id`
- `intent`
- `draft_reply`

Draft replies are populated only for the ten selected messages.

## Supported Intents

1. `payment_failed`
2. `refund_request`
3. `certificate_not_received`
4. `login_issue`
5. `course_access`
6. `price_question`
7. `job_guarantee_question`
8. `stop_messages`

## Implementation Approach

The current implementation uses deterministic Python keyword-based classification and predefined policy-based reply templates.

It does not call an external LLM or generative AI API. The prompt files are included as reference artifacts for a possible future LLM-based implementation; they are not executed by the current Python workflow.

This approach avoids external AI API charges and makes the workflow reproducible.

## Cost Analysis

External AI API cost: ₹0 per 1,000 messages.

The current workflow uses local Python processing and does not make paid AI API calls. This estimate excludes electricity, hardware, hosting, and human review costs.

See `docs/cost_analysis.md` for detailed assumptions.

## Limitations

- Keyword-based classification may miss messages with unfamiliar wording.
- Unmatched messages use the configured fallback intent.
- Basic language detection may not identify every Hinglish variation.
- Fixed reply templates do not use conversational context.
- Human review is recommended before sending replies to customers.

See `docs/limitations.md` for details.

## Future Improvements

- Integrate an LLM for more flexible intent classification and reply generation.
- Add confidence scoring and human review for uncertain classifications.
- Improve multilingual language detection.
- Add monitoring and reporting.

## Assessment Deliverables

- Python source code.
- Input dataset and policy configuration.
- CSV and Excel classification outputs.
- Ten policy-based draft replies.
- Automated tests.
- Workflow, architecture, cost, and limitations documentation.
- Dependency management files (`pyproject.toml`, `uv.lock`, and `requirements.txt`).

## Author

Developed as part of the Beep technical assessment.

GitHub Repository: https://github.com/maheshmsgowda58/InboxPilot-AI