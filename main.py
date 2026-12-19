"""Demo: run a few requests through the JAOS orchestrator."""

import logging

from jaos import Orchestrator
from jaos.agents import CustomerAgent, FinanceAgent, Task

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def main() -> None:
    orchestrator = Orchestrator([FinanceAgent(), CustomerAgent()])

    tasks = [
        Task(
            "Summarise this month's expenses",
            {
                "expenses": [
                    {"category": "rent", "amount": 1200},
                    {"category": "transport", "amount": 300.5},
                    {"category": "rent", "amount": 150},
                ]
            },
        ),
        Task("Reply to a customer inquiry", {"customer_name": "Amina"}),
        Task("Book a flight to Nairobi"),
    ]

    for task in tasks:
        result = orchestrator.submit(task)
        print(f"\n[{result.agent}] approval needed: {result.needs_approval}")
        print(result.output)


if __name__ == "__main__":
    main()
