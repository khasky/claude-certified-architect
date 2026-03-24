"""
Structured output via tool use: define a schema-shaped tool, then parse tool input.

This pattern is common in production: the model must emit JSON-like fields by
filling tool arguments, which you validate with Pydantic (or similar).

Prerequisites:
  - ANTHROPIC_API_KEY in the environment.

Reference:
  https://docs.anthropic.com/en/docs/build-with-claude/tool-use
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any

import anthropic
from pydantic import BaseModel, Field, ValidationError


class IncidentTriage(BaseModel):
    severity: str = Field(description="one of: low, medium, high, critical")
    summary: str = Field(description="one sentence summary")
    next_action: str = Field(description="concrete next step for on-call")


TOOLS: list[dict[str, Any]] = [
    {
        "name": "submit_incident_triage",
        "description": (
            "Submit structured triage for an incident report. "
            "Call this tool with all fields populated."
        ),
        "input_schema": IncidentTriage.model_json_schema(),
    }
]


def extract_tool_use(
    message: anthropic.types.Message,
) -> tuple[str | None, dict[str, Any] | None]:
    for block in message.content:
        if block.type == "tool_use":
            return block.name, dict(block.input)
    return None, None


def main() -> None:
    model = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-20250514")

    client = anthropic.Anthropic()

    report = (
        "Payments API error budget burned in 12 minutes. "
        "p95 latency 4.2s (SLO 800ms). Only EU region. No deploy in last 6h."
    )

    message = client.messages.create(
        model=model,
        max_tokens=512,
        temperature=0,
        tools=TOOLS,
        tool_choice={"type": "tool", "name": "submit_incident_triage"},
        messages=[
            {
                "role": "user",
                "content": (
                    "Triage this incident for an on-call engineer. "
                    f"Incident report:\n{report}"
                ),
            }
        ],
    )

    name, args = extract_tool_use(message)
    if name != "submit_incident_triage" or args is None:
        print(json.dumps(message.to_dict(), default=str, indent=2))
        sys.exit(1)

    try:
        triage = IncidentTriage.model_validate(args)
    except ValidationError as exc:
        print("Validation failed — in production, retry with errors in context:", file=sys.stderr)
        print(exc, file=sys.stderr)
        sys.exit(2)

    print(json.dumps(triage.model_dump(), indent=2))

    usage = getattr(message, "usage", None)
    if usage is not None:
        print("\n--- usage ---", file=sys.stderr)
        print(json.dumps(usage.model_dump(), indent=2), file=sys.stderr)


if __name__ == "__main__":
    main()
