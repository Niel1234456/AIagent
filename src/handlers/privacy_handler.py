from .base_handler import BaseHandler

class PrivacyHandler(BaseHandler):
    def handle(self, user_input: str) -> str:
        if "delete" in user_input.lower() or "export" in user_input.lower():
            return "Under GDPR/CCPA, you have the right to data portability and erasure. Your request has been logged with our DPO."
        return "You can manage your data preferences and cookie settings in the Privacy Center."
