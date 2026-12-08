from abc import ABC, abstractmethod
from typing import Any

class LlmProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str, system_instruction: str = "") -> str: ...

    @abstractmethod
    def configured(self) -> bool: ...

    def complete_with_tools(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]) -> dict[str, Any]:
        raise NotImplementedError(f"{self.__class__.__name__} does not support tool calling.")
