"""Thin wrapper around the Anthropic API.

The rest of JAOS only needs an object with a `complete(system, prompt)` method,
so agents can be tested with a fake LLM and the system keeps working (in
rule-based mode) when no API key is configured.
"""

import logging
import os

logger = logging.getLogger("jaos")

DEFAULT_MODEL = "claude-sonnet-5-5"


class LLM:
    def __init__(self, client, model: str = DEFAULT_MODEL):
        self.client = client
        self.model = model

    def complete(self, system: str, prompt: str, max_tokens: int = 500) -> str | None:
        """Return the model's text reply, or None if the call fails."""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=system,
                messages=[{"role": "user", "content": prompt}],
            )
            return "".join(block.text for block in message.content if block.type == "text").strip()
        except Exception as exc:  # network errors, rate limits, bad key, etc.
            logger.warning("LLM call failed (%s); falling back to rule-based mode.", type(exc).__name__)
            return None


def create_llm() -> LLM | None:
    """Build an LLM from the environment, or return None if it is not configured.

    Set ANTHROPIC_API_KEY in your environment. Never put the key in the code
    or commit it to GitHub. Optionally set JAOS_MODEL to override the model.
    """
    if not os.environ.get("ANTHROPIC_API_KEY"):
        logger.info("ANTHROPIC_API_KEY not set: running in rule-based mode.")
        return None
    try:
        import anthropic
    except ImportError:
        logger.warning("The 'anthropic' package is not installed: running in rule-based mode.")
        return None
    return LLM(anthropic.Anthropic(), os.environ.get("JAOS_MODEL", DEFAULT_MODEL))
