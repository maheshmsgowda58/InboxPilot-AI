# InboxPilot AI — Limitations and Future Improvements

## 1. Current Implementation Limitations

### Rule-Based Classification

The classifier uses predefined keywords to identify customer intent. It may fail to understand messages that use unexpected wording, spelling variations or complex sentence structures.

### Default Intent

Messages that do not match any configured keyword are assigned the default intent `course_access`. This can result in incorrect classifications and should be reviewed.

### Language Detection

Language detection uses a predefined list of Hinglish keywords. It may not reliably identify all regional languages, mixed-language sentences or unusual spellings.

### Template-Based Reply Generation

Replies are generated using predefined templates rather than an LLM. Therefore, replies may not fully reflect the context or specific details of every customer message.

### Limited Context Understanding

The current implementation does not maintain conversation history or understand previous messages in a support conversation.

### Manual Policy Maintenance

Keyword lists and response templates need to be updated when company policies or customer language patterns change.

## 2. Validation Limitations

Automated validation checks basic conditions such as allowed intent categories, reply length, STOP-message handling and prohibited job guarantees.

These checks cannot guarantee that every classification or reply is contextually correct. Human review is recommended before sending replies to customers.

## 3. Future Improvements

Possible future enhancements include:

- Integrating an LLM for improved intent classification.
- Adding semantic understanding for ambiguous messages.
- Supporting more Indian languages.
- Adding confidence scores to classifications.
- Introducing human approval before sending replies.
- Connecting the system to a real support inbox.
- Tracking classification accuracy using a labelled evaluation dataset.
- Adding monitoring and error reporting.

## 4. Transparency

The current project is a local, deterministic, rule-based automation baseline. It does not make external LLM API calls. The prompt files are reference artifacts for a possible future LLM integration and are not executed by the current Python workflow.
