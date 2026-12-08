from typing import Any

import requests

from app.config import settings
from app.llm.provider import LlmProvider


class OpenRouterProvider(LlmProvider):
    """OpenRouter Chat Completions adapter; tool execution stays in our app."""

    name = "OpenRouter"

    def __init__(self) -> None:
        self.model = settings.openrouter_model

    def configured(self) -> bool:
        return bool(settings.openrouter_api_key)

    def _headers(self) -> dict[str, str]:
        headers = {
            "Authorization": f"Bearer {settings.openrouter_api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": settings.openrouter_site_url,
            "X-Title": settings.openrouter_app_name,
        }
        return headers

    @staticmethod
    def _openrouter_tools(tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [
            {
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["parameters"],
                },
            }
            for tool in tools
        ]

    def complete_with_tools(
        self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]
    ) -> dict[str, Any]:
        if not self.configured():
            raise RuntimeError("AI provider not configured: set OPENROUTER_API_KEY in ai-service/.env.")

        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.2,
            "max_tokens": 900,
        }
        if tools:
            payload["tools"] = self._openrouter_tools(tools)
            payload["tool_choice"] = "auto"

        try:
            response = requests.post(
                f"{settings.openrouter_base_url}/chat/completions",
                headers=self._headers(),
                json=payload,
                timeout=(5, settings.request_timeout),
            )
        except requests.RequestException as exc:
            raise RuntimeError(f"Could not reach OpenRouter: {exc}") from exc

        if not response.ok:
            try:
                error = response.json().get("error", {}).get("message")
            except (ValueError, AttributeError):
                error = response.text[:500]
            raise RuntimeError(f"OpenRouter returned HTTP {response.status_code}: {error or 'request failed'}")

        try:
            choices = response.json().get("choices", [])
            message = choices[0]["message"]
        except (ValueError, IndexError, KeyError, TypeError) as exc:
            raise RuntimeError("OpenRouter returned an unexpected Chat Completions response.") from exc
        if not isinstance(message, dict):
            raise RuntimeError("OpenRouter response did not contain a message object.")
        return message

    def generate(self, prompt: str, system_instruction: str = "") -> str:
        messages = []
        if system_instruction:
            messages.append({"role": "system", "content": system_instruction})
        messages.append({"role": "user", "content": prompt})
        message = self.complete_with_tools(messages, [])
        content = message.get("content")
        if isinstance(content, str) and content.strip():
            return content.strip()
        if isinstance(content, list):
            text = "\n".join(
                part.get("text", "") for part in content
                if isinstance(part, dict) and isinstance(part.get("text"), str)
            ).strip()
            if text:
                return text
        raise RuntimeError("OpenRouter returned no text answer.")


provider = OpenRouterProvider()
