def analyze_url(url):
    url = url.lower()

    suspicious_words = [
        "login",
        "verify",
        "update",
        "secure",
        "bank",
        "paypal",
        "amazon",
        "free",
        "gift",
        "bonus"
    ]

    score = 0
    reasons = []

    if url.startswith("http://"):
        score += 30
        reasons.append("Uses HTTP instead of HTTPS")

    if len(url) > 50:
        score += 20
        reasons.append("Very long URL")

    for word in suspicious_words:
        if word in url:
            score += 15
            reasons.append(f"Contains suspicious word: {word}")

    if score >= 50:
        result = "Phishing 🔴"
    else:
        result = "Safe 🟢"

    return score, result, reasons