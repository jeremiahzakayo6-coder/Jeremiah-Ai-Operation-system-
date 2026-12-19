"""Finance Agent: simple expense summaries (MVP)."""

from .base import BaseAgent, Result, Task


class FinanceAgent(BaseAgent):
    name = "finance"
    keywords = ("expense", "invoice", "finance", "budget", "report", "payment", "revenue")

    def handle(self, task: Task) -> Result:
        expenses = task.data.get("expenses", [])
        if not expenses:
            return Result(self.name, "No expense data provided, so there is nothing to summarise yet.")

        total = sum(item["amount"] for item in expenses)
        by_category = {}
        for item in expenses:
            category = item.get("category", "other")
            by_category[category] = by_category.get(category, 0) + item["amount"]

        lines = [f"Total expenses: {total:,.2f}"]
        for category, amount in sorted(by_category.items(), key=lambda pair: -pair[1]):
            lines.append(f"  - {category}: {amount:,.2f}")
        return Result(self.name, "\n".join(lines))
