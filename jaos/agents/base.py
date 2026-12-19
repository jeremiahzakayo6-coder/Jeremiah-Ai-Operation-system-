"""Base classes shared by all JAOS agents."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class Task:
    """A unit of work submitted to JAOS."""

    request: str
    data: dict = field(default_factory=dict)


@dataclass
class Result:
    """The outcome of a task handled by an agent."""

    agent: str
    output: str
    needs_approval: bool = False


class BaseAgent(ABC):
    """Every agent declares a name, a description and keywords, and implements handle().

    If an `llm` is supplied the agent can use it; without one it falls back to
    simple rule-based behaviour.
    """

    name: str = "base"
    description: str = ""
    keywords: tuple = ()

    def __init__(self, llm=None):
        self.llm = llm

    def score(self, task: Task) -> int:
        """How well this agent fits the task (number of matching keywords)."""
        text = task.request.lower()
        return sum(1 for keyword in self.keywords if keyword in text)

    @abstractmethod
    def handle(self, task: Task) -> Result:
        """Process the task and return a Result."""
