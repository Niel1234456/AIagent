from .base_handler import BaseHandler

class SecurityHandler(BaseHandler):
    def handle(self, user_input: str) -> str:
        if "2fa" in user_input.lower() or "factor" in user_input.lower():
            return "To set up Two-Factor Authentication (2FA), go to Security Settings and scan the QR code with your authenticator app."
        return "Protecting your account is our priority. I can help set up 2FA, IP whitelisting, or review login logs."
