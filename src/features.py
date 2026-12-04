import re
from urllib.parse import urlparse

def extract_features(url: str) -> dict:
    p = urlparse(url if "://" in url else "http://" + url)
    host = p.netloc.split(":")[0]
    return {
        "url_length": len(url),
        "host_length": len(host),
        "path_length": len(p.path),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_digits": sum(c.isdigit() for c in url),
        "num_at": url.count("@"),
        "num_question": url.count("?"),
        "num_equals": url.count("="),
        "num_ampersand": url.count("&"),
        "num_subdomains": max(host.count(".") - 1, 0),
        "is_ip": int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host))),
        "is_https": int(p.scheme == "https"),
        "has_suspicious_word": int(bool(re.search(
            r"login|verify|secure|account|update|bank|signin|confirm", url.lower()))),
    }

