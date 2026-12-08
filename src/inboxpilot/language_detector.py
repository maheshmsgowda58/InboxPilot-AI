
def detect_language(message: str) -> str:
    """
    Detect whether a support message is English or Hinglish.
    Returns: 'hinglish' or 'english'.
    """
    text = message.lower()

    hinglish_words = [
        "hai", "hain", "nahi", "nhi", "mera", "meri",
        "mujhe", "chahiye", "kaise", "kab", "kyu",
        "paise", "paisa", "mil", "karo", "karna",
        "bhejo", "batao", "aap", "kripya", "ho gaya",
        "nahi mila", "job milega", "refund chahiye",
    ]

    if any(word in text for word in hinglish_words):
        return "hinglish"

    return "english"


if __name__ == "__main__":
    samples = [
        "I want a refund for my course.",
        "Mujhe refund chahiye, paise wapas karo.",
        "Mera certificate nahi mila.",
    ]

    for sample in samples:
        print(f"{sample} -> {detect_language(sample)}")
