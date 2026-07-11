from urllib.parse import urlparse


def extract_features(url):
    url = url.strip()

    parsed = urlparse(url)

    domain = parsed.netloc.lower()

    features = {
        "Have_IP": 1 if any(ch.isdigit() for ch in domain) else 0,
        "Have_At": 1 if "@" in url else 0,
        "URL_Length": 1 if len(url) > 54 else 0,
        "URL_Depth": parsed.path.count("/"),
        "Redirection": 1 if url.rfind("//") > 7 else 0,
        "https_Domain": 1 if parsed.scheme == "https" else 0,
        "TinyURL": 1 if any(short in domain for short in [
            "bit.ly", "tinyurl.com", "goo.gl", "t.co", "is.gd"
        ]) else 0,
        "Prefix/Suffix": 1 if "-" in domain else 0,
        "DNS_Record": 1,
        "Web_Traffic": 1,
        "Domain_Age": 1,
        "Domain_End": 1,
        "iFrame": 0,
        "Mouse_Over": 0,
        "Right_Click": 0,
        "Web_Forwards": 0,
    }

    return features