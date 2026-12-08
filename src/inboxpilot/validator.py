
ALLOWED_INTENTS = {
    "payment_failed",
    "refund_request",
    "certificate_not_received",
    "login_issue",
    "course_access",
    "price_question",
    "job_guarantee_question",
    "stop_messages",
}

APPROVED_STOP_REPLIES = {
    "You have been unsubscribed.",
    "Aapko unsubscribe kar diya gaya hai.",
}

# These phrases indicate an impermissible positive promise.


FORBIDDEN_PROMISES = [
    "we guarantee you a job",
    "we guarantee a job",
    "we guarantee jobs",
    "we guarantee placement",
    "we guarantee placements",
    "we guarantee an internship",
    "we guarantee internships",
    "you are guaranteed a job",
    "your job is guaranteed",
    "job is assured",
    "placement is assured",
    "internship is assured",
]




def validate_reply(intent: str, reply: str) -> list[str]:
    """Return a list of policy validation errors."""

    errors = []

    if intent not in ALLOWED_INTENTS:
        errors.append(f"Invalid intent: {intent}")

    if not isinstance(reply, str) or not reply.strip():
        errors.append("Reply cannot be empty.")
        return errors

    word_count = len(reply.split())

    if word_count >= 60:
        errors.append(
            f"Reply exceeds the 60-word limit: {word_count} words."
        )

    if intent == "stop_messages":
        if reply.strip() not in APPROVED_STOP_REPLIES:
            errors.append(
                "STOP messages must receive only an approved "
                "unsubscribe confirmation."
            )

    if intent == "job_guarantee_question":
        normalized_reply = reply.lower()

        for phrase in FORBIDDEN_PROMISES:
            if phrase in normalized_reply:
                errors.append(
                    f"Reply contains a prohibited job promise: {phrase}"
                )

    return errors


if __name__ == "__main__":
    test_cases = [
        (
            "payment_failed",
            "Your payment should be reversed within 5–7 working days.",
        ),
        (
            "stop_messages",
            "You have been unsubscribed.",
        ),
        (
            "stop_messages",
            "You have been unsubscribed. Please contact us again.",
        ),
        (
            "job_guarantee_question",
            "We guarantee you a job after this course.",
        ),
        (
            "invalid_intent",
            "Thank you for contacting us.",
        ),
    ]

    for intent, reply in test_cases:
        errors = validate_reply(intent, reply)

        print(f"\nIntent: {intent}")
        print(f"Reply: {reply}")
        print("Result:", "PASS" if not errors else "FAIL")

        for error in errors:
            print(" -", error)
