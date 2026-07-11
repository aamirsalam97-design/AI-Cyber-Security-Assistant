def analyze_email(email):

    email = email.lower()

    suspicious_words = [
        "urgent",
        "verify",
        "bank",
        "password",
        "click here",
        "login",
        "gift",
        "free",
        "winner",
        "account suspended",
        "update account",
        "confirm"
    ]

    score = 0
    reasons = []

    for word in suspicious_words:
        if word in email:
            score += 10
            reasons.append(f"Found suspicious keyword: {word}")

    if score >= 40:
        result = "🔴 Phishing Email"
    elif score >= 20:
        result = "🟡 Suspicious Email"
    else:
        result = "🟢 Safe Email"

    return score, result, reasons