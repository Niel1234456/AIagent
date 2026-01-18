from .base_handler import BaseHandler

class BillingHandler(BaseHandler):
    def handle(self, user_input: str) -> str:
        # Mock logic for billing
        return "Your last payment was processed on the 1st of this month. You can view the full history at company.com/dashboard/billing."
