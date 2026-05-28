from __future__ import annotations

from luca_assistant.conversation import ConversationManager
from luca_assistant.llm_engine import chat


def run_demo() -> None:
    convo = ConversationManager()
    prompts = [
        "Who are you?",
        "What can you help me with?",
        "Are you made by OpenAI?",
    ]

    for i, p in enumerate(prompts, start=1):
        print(f"\n[{i}] You: {p}")
        convo.add_turn("user", p)
        r = chat(p, convo.get_history())
        print(f"[{i}] LUCA: {r}")
        convo.add_turn("assistant", r)


if __name__ == "__main__":
    run_demo()

