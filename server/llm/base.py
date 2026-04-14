from abc import ABC, abstractmethod
from typing import Dict, List


class BaseLLM(ABC):
    def __init__(self, name: str = "unknown-model"):
        self.name = name

    @abstractmethod
    def get_result(self, system_prompt: str, user_prompt: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_result_with_history(
        self, system_prompt: str, chat_history: List[Dict[str, str]]
    ) -> str:
        raise NotImplementedError
