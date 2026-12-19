"""Customer Agent: drafts replies and follow-ups (MVP, template based)."""

from .base import BaseAgent, Result, Task


class CustomerAgent(BaseAgent):
    name = "customer"
    keywords = ("customer", "client", "inquiry", "reply", "follow-up", "follow up", "complaint", "support")

    def handle(self, task: Task) -> Result:
        customer = task.data.get("customer_name", "there")
        draft = (
            f"Hello {customer},\n\n"
            "Thank you for contacting us. We have received your message and "
            "will get back to you shortly with a full response.\n\n"
            "Kind regards,\nThe Team"
        )
        # Customer-facing messages should be reviewed by a person before sending.
        return Result(self.name, draft, needs_approval=True)
