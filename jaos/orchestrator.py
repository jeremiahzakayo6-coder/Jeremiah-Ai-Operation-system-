"""Orchestrator: routes each task to the best-matching agent."""

import logging

from .agents import BaseAgent, Result, Task

logger = logging.getLogger("jaos")


class Orchestrator:
    def __init__(self, agents: list[BaseAgent]):
        self.agents = agents

    def route(self, task: Task) -> BaseAgent | None:
        """Pick the agent with the highest keyword score (None if nobody matches)."""
        best = max(self.agents, key=lambda agent: agent.score(task), default=None)
        if best is None or best.score(task) == 0:
            return None
        return best

    def submit(self, task: Task) -> Result:
        agent = self.route(task)
        if agent is None:
            logger.info("No agent matched: %s", task.request)
            return Result("orchestrator", "No suitable agent found for this request.")
        logger.info("Routing '%s' to %s agent", task.request, agent.name)
        return agent.handle(task)
