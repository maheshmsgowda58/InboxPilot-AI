# InboxPilot AI — System Architecture

## 1. Architecture Overview

InboxPilot AI follows a modular Python architecture. Each module performs a specific task in the customer support automation pipeline.

The current implementation uses deterministic keyword-based classification and predefined response templates. No external LLM API is called.

## 2. Project Components

### Input Layer

- `data/input/support_messages_200.csv`: Contains customer support messages.
- `config/reply_policy.txt`: Contains company support policies.

### Processing Layer

The application is organized into the following modules:

- `main.py`: Coordinates the complete workflow.
- `classifier.py`: Classifies messages into one of eight predefined intents using keyword matching.
- `language_detector.py`: Detects English or Hinglish messages using keyword rules.
- `policy_loader.py`: Loads the support policy configuration.
- `reply_generator.py`: Generates replies using predefined policy-based templates.
- `validator.py`: Checks reply length, intent validity and policy compliance.
- `exporter.py`: Exports the processed results into CSV and Excel files.

### Output Layer

- `data/output/inboxpilot_results.csv`
- `data/output/inboxpilot_results.xlsx`

## 3. Processing Flow

1. The main application reads the input CSV.
2. Input data is validated.
3. Each message is normalized.
4. The classifier assigns one intent to each message.
5. The language detector identifies English or Hinglish.
6. The reply generator creates drafts for the selected 10 messages.
7. The validator checks generated replies.
8. The exporter saves the final results.

## 4. Supported Intent Categories

1. payment_failed
2. refund_request
3. certificate_not_received
4. login_issue
5. course_access
6. price_question
7. job_guarantee_question
8. stop_messages

## 5. Technology Stack

- Python 3.12+
- Pandas
- OpenPyXL
- pytest
- uv

## 6. Design Principles

- Modular and maintainable code.
- Deterministic classification.
- Policy-based response generation.
- Local execution without API credentials.
- Automated validation and testing.
- Reproducible output generation.

## 7. Future Improvements

The architecture can be extended with an LLM-based classifier, human review interface, multilingual language models and integration with support platforms. These are future enhancements and are not part of the current implementation.
