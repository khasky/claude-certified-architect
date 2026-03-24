"""
Anthropic Messages API: minimal non-tool call.

Prerequisites:
  - ANTHROPIC_API_KEY in the environment (default name used by the official SDK).
  - A model id available to your workspace (see Anthropic Console).

Reference:
  https://docs.anthropic.com/en/api/messages
"""

from __future__ import annotations

import json
import os
import sys

import anthropic


def main() -> None:
    model = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-20250514")

    client = anthropic.Anthropic()

    user_message = (
        "In two sentences, explain what temperature does in LLM inference."
    )

    message = client.messages.create(
        model=model,
        max_tokens=256,
        temperature=0.2,
        system="You are a concise assistant for software architects.",
        messages=[{"role": "user", "content": user_message}],
    )

    parts: list[str] = []
    for block in message.content:
        if block.type == "text":
            parts.append(block.text)

    reply = "\n".join(p for p in parts if p).strip()
    print(reply or json.dumps(message.to_dict(), default=str, indent=2))

    usage = getattr(message, "usage", None)
    if usage is not None:
        print("\n--- usage ---", file=sys.stderr)
        print(json.dumps(usage.model_dump(), indent=2), file=sys.stderr)


if __name__ == "__main__":
    main()
