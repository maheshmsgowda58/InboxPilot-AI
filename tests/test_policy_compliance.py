import pytest

from inboxpilot.reply_generator import generate_reply
from inboxpilot.validator import validate_reply, ALLOWED_INTENTS


@pytest.mark.parametrize("intent", sorted(ALLOWED_INTENTS))
def test_generated_reply_passes_validation(intent):
    """Every supported intent should produce a valid reply."""
    message = "Please help me with my course."
    reply = generate_reply(intent, message)

    errors = validate_reply(intent, reply)

    assert errors == []


@pytest.mark.parametrize("intent", sorted(ALLOWED_INTENTS))
def test_generated_reply_is_under_60_words(intent):
    """Generated replies must remain below 60 words."""
    reply = generate_reply(intent, "Please help me.")

    assert len(reply.split()) < 60


def test_stop_message_uses_approved_confirmation():
    reply = generate_reply("stop_messages", "Please stop sending messages.")

    assert reply == "You have been unsubscribed."
    assert validate_reply("stop_messages", reply) == []


def test_hinglish_stop_message_uses_approved_confirmation():
    reply = generate_reply("stop_messages", "Mujhe message mat bhejo.")

    assert reply == "Aapko unsubscribe kar diya gaya hai."
    assert validate_reply("stop_messages", reply) == []


def test_stop_message_rejects_extra_content():
    reply = "You have been unsubscribed. Contact us again anytime."

    errors = validate_reply("stop_messages", reply)

    assert any("unsubscribe confirmation" in error for error in errors)


def test_job_reply_does_not_guarantee_employment():
    reply = generate_reply(
        "job_guarantee_question",
        "Do you guarantee a job after this course?"
    )

    assert validate_reply("job_guarantee_question", reply) == []
    assert "do not guarantee" in reply.lower()


def test_validator_rejects_prohibited_job_promise():
    reply = "We guarantee you a job after this course."

    errors = validate_reply("job_guarantee_question", reply)

    assert any("prohibited job promise" in error for error in errors)


def test_validator_rejects_invalid_intent():
    errors = validate_reply("unknown_intent", "Thank you for contacting us.")

    assert any("Invalid intent" in error for error in errors)


def test_validator_rejects_empty_reply():
    errors = validate_reply("course_access", "")

    assert "Reply cannot be empty." in errors


def test_validator_rejects_reply_of_60_words_or_more():
    reply = " ".join(["support"] * 60)

    errors = validate_reply("course_access", reply)

    assert any("60-word limit" in error for error in errors)
