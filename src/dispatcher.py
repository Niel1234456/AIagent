from .handlers.account_handler import AccountHandler
from .handlers.billing_handler import BillingHandler
from .handlers.security_handler import SecurityHandler
from .handlers.privacy_handler import PrivacyHandler

class Dispatcher:
    """Routes queries to specific logic handlers based on intent."""
    
    def __init__(self):
        self.handlers = {
            "account_access": AccountHandler(),
            "billing_issue": BillingHandler(),
            "security_config": SecurityHandler(),
            "privacy_request": PrivacyHandler(),
        }

    def route(self, intent: str, user_input: str) -> str:
        handler = self.handlers.get(intent)
        if handler:
            return handler.handle(user_input)
        return "I understand your intent, but I'm specialized in Account, Billing, Security, or Privacy. Could you clarify your request?"
