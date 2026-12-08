
import pytest

from inboxpilot.classifier import classify_message
from inboxpilot.language_detector import detect_language
from inboxpilot.reply_generator import generate_reply
from inboxpilot.validator import validate_reply


@pytest.mark.parametrize(
    "message, expected_intent",
    [
        ("My payment failed but money was deducted.", "payment_failed"),
        ("I want a refund.", "refund_request"),
        (
            "I passed the test but did not get my certificate.",
            "certificate_not_received",
        ),
        ("I cannot login to my account.", "login_issue"),
        ("I cannot access my purchased course.", "course_access"),
        ("What is the course price?", "price_question"),
        ("Do you give placement guarantee?", "job_guarantee_question"),
        ("Please stop sending messages.", "stop_messages"),
        (
            "Please help. mat bhejo message baar baar",
            "stop_messages",
        ),
    ],
)
def test_classification(message, expected_intent):
    assert classify_message(message) == expected_intent


def test_english_detection():
    assert detect_language("I want a refund.") == "english"


def test_hinglish_detection():
    assert detect_language("Mujhe refund chahiye.") == "hinglish"


def test_stop_reply_is_exact():
    reply = generate_reply(
        "stop_messages",
        "Please stop sending messages.",
    )
    assert reply == "You have been unsubscribed."


def test_hinglish_stop_reply_is_exact():
    reply = generate_reply(
        "stop_messages",
        "Mujhe message mat bhejo.",
    )
    assert reply == "Aapko unsubscribe kar diya gaya hai."


def test_valid_job_policy_reply():
    reply = generate_reply(
        "job_guarantee_question",
        "Do you guarantee a job?",
    )
    assert validate_reply("job_guarantee_question", reply) == []


def test_false_job_promise_is_rejected():
    errors = validate_reply(
        "job_guarantee_question",
        "We guarantee you a job after this course.",
    )
    assert errors


def test_extended_stop_reply_is_rejected():
    errors = validate_reply(
        "stop_messages",
        "You have been unsubscribed. Contact us again.",
    )
    assert errors


def test_invalid_intent_is_rejected():
    errors = validate_reply(
        "invalid_intent",
        "Thank you for contacting us.",
    )
    assert any("Invalid intent" in error for error in errors)


def test_generated_replies_are_under_60_words():
    examples = [
        ("payment_failed", "My payment failed but money was deducted."),
        ("refund_request", "I want a refund."),
        ("certificate_not_received", "I passed but did not get my certificate."),
        ("login_issue", "I cannot login."),
        ("course_access", "I cannot access my course."),
        ("price_question", "What is the course price?"),
        ("job_guarantee_question", "Do you guarantee a job?"),
        ("stop_messages", "Please stop messaging me."),
    ]

    for intent, message in examples:
        reply = generate_reply(intent, message)
        assert len(reply.split()) < 60
