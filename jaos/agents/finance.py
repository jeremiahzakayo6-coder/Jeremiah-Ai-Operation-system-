"""Finance Agent: expense summaries, with optional LLM insights."""

from .base import BaseAgent, Result, Task

INSIGHT_SYSTEM = (
    "You are a careful finance assistant for a small business. "
    "Use ONLY the figures provided. Do not perform new arithmetic or invent numbers. "
    "Give 2 or 3 short, practical observations."
)


class FinanceAgent(BaseAgent):
    name = "finance"
    description = "Expenses, invoices, budgets, payments, revenue and financial reports."
    keywords = ("expense", "invoice", "finance", "budget", "report", "payment", "revenue")

    def handle(self, task: Task) -> Result:
        expenses = task.data.get("expenses", [])
        if not expenses:
            return Result(self.name, "No expense data provided, so there is nothing to summarise yet.")

        # Totals are always computed in code, never by the LLM.
        total = sum(item["amount"] for item in expenses)
        by_category = {}
        for item in expenses:
            category = item.get("category", "other")
            by_category[category] = by_category.get(category, 0) + item["amount"]

        lines = [f"Total expenses: {total:,.2f}"]
        for category, amount in sorted(by_category.items(), key=lambda pair: -pair[1]):
            lines.append(f"  - {category}: {amount:,.2f}")
        summary = "\n".join(lines)

        if self.llm:
            insights = self.llm.complete(INSIGHT_SYSTEM, summary)
            if insights:
                summary += f"\n\nInsights:\n{insights}"
        return Result(self.name, summary)
