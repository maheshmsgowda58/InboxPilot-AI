
import re


INTENT_KEYWORDS = {

    "stop_messages": [
        "stop",
        "unsubscribe",
        "remove me",
        "don't message",
        "dont message",
        "no more messages",
        "opt out",
        "band karo",
        "message mat karo",
        "msg mat karo",
        "mat bhejo",
        "message mat bhejo",
        "msg mat bhejo",
        "mat bhejo message",
        "message band karo",
    ],

    "payment_failed": [
        "payment failed", "payment failure", "amount deducted",
        "money deducted", "debited", "debit ho gaya",
        "paisa kat", "payment pending", "upi transaction",
        "transaction failed", "paid but",
    ],
    "refund_request": [
        "refund", "money back", "return my money",
        "paise wapas", "paisa refund",
    ],
    "certificate_not_received": [
        "certificate", "certification", "certificate not received",
        "certificate nahi", "cert nahi", "passed the test",
    ],
    "login_issue": [
        "login", "log in", "password", "otp",
        "unable to sign in", "can't sign in",
        "cannot sign in", "forgot password",
    ],
    "course_access": [
        "course access", "access course", "open course",
        "course not opening", "video not playing",
        "lessons not showing", "course locked",
        "access nahi", "course nahi dikh",
    ],

    "job_guarantee_question": [
        "job guarantee",
        "guarantee a job",
        "guarantee job",
        "guaranteed job",
        "guarantee employment",
        "placement guarantee",
        "placement",
        "job assured",
        "internship",
        "job milega",
        "naukri",
        "100% job",
    ],

    "price_question": [
        "price", "pricing", "cost", "fee", "fees",
        "discount", "coupon", "emi", "kitne ka",
        "kitna price", "249", "1499",
    ],
}


INTENT_PRIORITY = [
    "stop_messages",
    "payment_failed",
    "refund_request",
    "certificate_not_received",
    "login_issue",
    "course_access",
    "job_guarantee_question",
    "price_question",
]


def normalize_text(message: str) -> str:
    """Normalize text for keyword matching."""
    message = str(message).lower()
    message = re.sub(r"[^a-z0-9\s]", " ", message)
    return re.sub(r"\s+", " ", message).strip()


def classify_message(message: str) -> str:
    """
    Classify one customer message into exactly one supported intent.

    This is a transparent keyword-based baseline, not an LLM classifier.
    """
    normalized = normalize_text(message)

    for intent in INTENT_PRIORITY:
        keywords = INTENT_KEYWORDS[intent]

        for keyword in keywords:
            if keyword in normalized:
                return intent

    # Safe fallback: every message must receive exactly one intent.
    return "course_access"


if __name__ == "__main__":
    examples = [
        "My payment failed but money was deducted.",
        "I want a refund.",
        "I passed the test but did not get my certificate.",
        "I cannot login to my account.",
        "I cannot access my purchased course.",
        "What is the course price?",
        "Do you guarantee a job?",
        "Please stop sending messages.",
    ]

    for message in examples:
        print(f"{message} -> {classify_message(message)}")

