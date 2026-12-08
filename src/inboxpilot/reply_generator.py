
from inboxpilot.language_detector import detect_language


def generate_reply(intent: str, message: str) -> str:
    """Generate a policy-based support reply in English or Hinglish."""

    language = detect_language(message)

    replies = {
        "payment_failed": {
            "english": (
                "If your amount was debited, it should be automatically "
                "reversed within 5–7 working days. Please share your UPI "
                "transaction ID so we can help check the payment."
            ),
            "hinglish": (
                "Agar paise debit hue hain, toh 5–7 working days mein "
                "automatically reverse ho jayenge. Kripya apna UPI "
                "transaction ID share karein."
            ),
        },
        "refund_request": {
            "english": (
                "A full refund is available within 7 days of purchase "
                "if you have watched less than 30% of the course. "
                "Otherwise, we can help you switch to another course."
            ),
            "hinglish": (
                "Purchase ke 7 din ke andar aur 30% se kam course "
                "watch kiya hai toh full refund mil sakta hai. "
                "Otherwise, hum aapko doosre course mein switch karne "
                "mein help kar sakte hain."
            ),
        },
        "certificate_not_received": {
            "english": (
                "Your certificate is issued within 24 hours of passing "
                "the final test. If you need a name correction, it may "
                "take 48 hours."
            ),
            "hinglish": (
                "Final test pass karne ke 24 hours ke andar certificate "
                "issue hota hai. Name correction ke liye 48 hours lag "
                "sakte hain."
            ),
        },
        "login_issue": {
            "english": (
                "Please check your registered email and password. "
                "If you still cannot log in, share the registered email "
                "address so we can help."
            ),
            "hinglish": (
                "Kripya apna registered email aur password check karein. "
                "Agar login nahi ho raha, toh registered email share "
                "karein."
            ),
        },
        "course_access": {
            "english": (
                "Please log in using the account registered at purchase "
                "and check your My Courses section. If access is still "
                "missing, share your registered email and course name."
            ),
            "hinglish": (
                "Purchase ke time wale account se login karke My Courses "
                "section check karein. Access nahi mil raha toh apna "
                "registered email aur course name share karein."
            ),
        },
        "price_question": {
            "english": (
                "Individual courses cost ₹249. Data Analytics Pro costs "
                "₹1,499. We currently do not offer discount codes or EMI."
            ),
            "hinglish": (
                "Individual course ki price ₹249 hai aur Data Analytics "
                "Pro ₹1,499 ka hai. Filhaal discount codes ya EMI "
                "available nahi hain."
            ),
        },
        "job_guarantee_question": {
            "english": (
                "We do not guarantee jobs, placements, or internships. "
                "Our courses help you build practical skills through "
                "learning and practice."
            ),
            "hinglish": (
                "Hum job, placement ya internship guarantee nahi karte. "
                "Hamare courses practical skills aur practice ke through "
                "aapki learning mein help karte hain."
            ),
        },
        "stop_messages": {
            "english": "You have been unsubscribed.",
            "hinglish": "Aapko unsubscribe kar diya gaya hai.",
        },
    }

    if intent not in replies:
        return "Thank you for contacting us. Our support team will help you."

    return replies[intent][language]


if __name__ == "__main__":
    examples = [
        ("payment_failed", "My payment failed but money was deducted."),
        ("refund_request", "Mujhe refund chahiye, paise wapas karo."),
        ("stop_messages", "Please stop sending messages."),
        ("job_guarantee_question", "Do you guarantee a job?"),
    ]

    for intent, message in examples:
        print(f"\nIntent: {intent}")
        print(f"Message: {message}")
        print(f"Reply: {generate_reply(intent, message)}")

