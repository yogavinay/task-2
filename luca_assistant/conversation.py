from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

from .config import MAX_HISTORY_TURNS


@dataclass
class ConversationManager:
    history: List[Dict[str, str]] = field(default_factory=list)

    def add_turn(self, role: str, content: str) -> None:
        self.history.append({"role": role, "content": content})

    def get_history(self) -> List[Dict[str, str]]:
        max_messages = max(0, int(MAX_HISTORY_TURNS) * 2)
        if max_messages == 0:
            return []
        return self.history[-max_messages:]

    def clear(self) -> None:
        self.history = []

