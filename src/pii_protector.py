import re

class PIIProtector:
    """Detects and redacts sensitive information for GDPR/CCPA compliance."""
    
    def __init__(self):
        # Patterns for common PII
        self.patterns = {
            "email": r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
            "credit_card": r'\b(?:\d[ -]*?){13,16}\b',
            "ssn": r'\b\d{3}-\d{2}-\d{4}\b',
            "phone": r'\b\d{3}[-.\s]??\d{3}[-.\s]??\d{4}\b'
        }

    def redact(self, text: str) -> str:
        """Replaces PII with placeholders."""
        redacted_text = text
        for label, pattern in self.patterns.items():
            redacted_text = re.sub(pattern, f"[{label.upper()}_REDACTED]", redacted_text)
        return redacted_text

    def contains_sensitive_data(self, text: str) -> bool:
        """Checks if the text contains any PII."""
        for pattern in self.patterns.values():
            if re.search(pattern, text):
                return True
        return False
