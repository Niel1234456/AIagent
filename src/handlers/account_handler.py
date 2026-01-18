from .base_handler import BaseHandler

class AccountHandler(BaseHandler):
    def handle(self, user_input: str) -> str:
        # Mock logic for account management
        if "password" in user_input.lower():
            return "I've sent a password reset link to your registered email. Please check your inbox."
        return "I can help with account locking, profile updates, or role assignments. What do you need specifically?"
