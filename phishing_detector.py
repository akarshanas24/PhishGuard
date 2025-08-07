import re

class PhishDetector:
    def __init__(self):
        self.patterns = [
            r"@",
            r"https?://\d{1,3}(?:\.\d{1,3}){3}",             # IP address in URL
            r"([a-zA-Z0-9\-]+\.)+(tk|ml|ga|cf|gq)",          # Free suspicious TLDs
            r"(login|verify|update|secure)[\-]?[a-z]*\.",    # "login", "secure", etc.
            r"(paypal|google|amazon|apple)[\-\.][a-z]*\.",   # brand name in subdomain
            r"[a-z]*-[a-z]*\.(com|net|org)",                 # domain with hyphen
            r"https?://.*(secure|account|update).*",         # suspicious keywords in URL
        ]

    def is_phishing(self, url):
        for pattern in self.patterns:
            if re.search(pattern, url, re.IGNORECASE):
                return True
        return False
