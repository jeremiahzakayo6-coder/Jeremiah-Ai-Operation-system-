"""Demo: run a few requests through the JAOS orchestrator.

Without ANTHROPIC_API_KEY it runs in rule-based mode. With the key set (and
`pip install -r requirements.txt` done) agents and routing use the LLM.
"""

import logging

from jaos import Orchestrator
from jaos.agents import CustomerAgent, FinanceAgent, Task
from jaos.llm import create_llm

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def main() -> None:
    llm = create_llm()
    print("Mode:", "LLM" if llm else "rule-based")

    orchestrator = Orchestrator([FinanceAgent(llm), CustomerAgent(llm)], llm)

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
        Task(
            "Reply to a customer inquiry",
            {
                "customer_name": "Amina",
                "message": "Hi, my order arrived two days late. Can you tell me what happened?",
            },
        ),
        Task("Book a flight to Nairobi"),
    ]

    for task in tasks:
        result = orchestrator.submit(task)
        print(f"\n[{result.agent}] approval needed: {result.needs_approval}")
        print(result.output)


if __name__ == "__main__":
    main()
