from google import genai
from google.genai import types
from app.config import settings
from app.llm.provider import LlmProvider

def interaction_text(interaction) -> str:
    """Read final text using the current Interactions API response schema."""
    return getattr(interaction, "output_text", None) or ""

class GeminiProvider(LlmProvider):
    def __init__(self):
        self.client = genai.Client(api_key=settings.api_key, http_options=types.HttpOptions(timeout=settings.request_timeout * 1000)) if settings.api_key else None

    def configured(self) -> bool:
        return self.client is not None

    def generate(self, prompt: str, system_instruction: str = "") -> str:
        if not self.client:
            raise RuntimeError("AI provider not configured: set GEMINI_API_KEY.")
        response = self.client.interactions.create(model=settings.model, input=prompt, store=False,
            system_instruction=system_instruction or None,
            generation_config={"temperature":0.2,"max_output_tokens":900})
        answer = interaction_text(response)
        if not answer:
            raise RuntimeError("Gemini returned no text response.")
        return answer

provider = GeminiProvider()
