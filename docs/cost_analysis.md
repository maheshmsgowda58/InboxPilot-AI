# InboxPilot AI — Cost Analysis

## 1. Cost Estimation for 1,000 Messages

The current InboxPilot AI implementation uses local Python keyword matching, language detection and predefined response templates.

It does not use an external LLM API or paid AI service.

## 2. Estimated Cost

| Cost Component | Estimated Cost |
|---|---:|
| LLM API usage | Rs. 0 |
| External AI API calls | Rs. 0 |
| Local Python processing | Rs. 0 in API charges |
| Total external AI API cost | Rs. 0 per 1,000 messages |

## 3. Assumptions

- All 1,000 messages are processed locally.
- Classification uses predefined keyword rules.
- Reply generation uses predefined templates.
- No external API requests are made.
- No paid cloud infrastructure is included in this estimate.

## 4. Costs Not Included

The estimate does not include:

- Electricity and computer usage.
- Internet connectivity.
- Cloud hosting, if deployed.
- Software development and maintenance time.
- Human review and support operations.

These costs depend on the deployment environment and business requirements.

## 5. Comparison with an LLM-Based Version

An LLM-based implementation could provide more flexible language understanding and response generation. However, its cost would depend on the selected model, input and output token usage, and number of API calls.

No LLM pricing estimate is included because the current implementation does not use an LLM provider.

## 6. Conclusion

For the current local rule-based implementation, the estimated external AI API cost is Rs. 0 per 1,000 messages. This does not mean the overall operational cost is zero; infrastructure and human effort are excluded.
