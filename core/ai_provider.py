"""Optional text responses for commands not handled by AURIX's local skills."""

from config.settings import (
    AI_PROVIDER,
    OPENAI_MODEL,
    ANTHROPIC_MODEL,
    GEMINI_MODEL,
)


class AIProvider:
    """Small provider adapter; SDKs are imported only when selected."""

    def __init__(self, provider=None):
        self.provider = (provider or AI_PROVIDER).strip().lower()
        if self.provider not in {"openai", "claude", "gemini"}:
            raise ValueError(
                "AURIX_AI_PROVIDER must be openai, claude, or gemini."
            )

    def respond(self, prompt, context=None):
        context = context or {}
        context_text = "\n".join(
            f"{key}: {value}" for key, value in context.items() if value
        ) or "No recent desktop context is available."
        instructions = (
            "You are AURIX, a concise voice assistant. Answer the user's "
            "spoken request naturally. You cannot operate the computer; "
            "never claim that you performed a desktop action. Use the "
            "provided context only when useful.\n\n"
            f"Current context:\n{context_text}"
        )

        if self.provider == "openai":
            return self._openai(instructions, prompt)
        if self.provider == "claude":
            return self._claude(instructions, prompt)
        return self._gemini(instructions, prompt)

    @staticmethod
    def _required_key(name):
        import os
        value = os.getenv(name, "").strip()
        if not value:
            raise RuntimeError(
                f"{name} is not set. Add your key to the project .env file."
            )
        return value

    @staticmethod
    def _openai(instructions, prompt):
        from openai import OpenAI

        client = OpenAI(api_key=AIProvider._required_key("OPENAI_API_KEY"))
        response = client.responses.create(
            model=OPENAI_MODEL,
            instructions=instructions,
            input=prompt,
        )
        return response.output_text.strip()

    @staticmethod
    def _claude(instructions, prompt):
        from anthropic import Anthropic

        client = Anthropic(api_key=AIProvider._required_key("ANTHROPIC_API_KEY"))
        response = client.messages.create(
            model=ANTHROPIC_MODEL,
            max_tokens=500,
            system=instructions,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(
            block.text for block in response.content
            if getattr(block, "type", None) == "text"
        ).strip()

    @staticmethod
    def _gemini(instructions, prompt):
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=AIProvider._required_key("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(system_instruction=instructions),
        )
        return (response.text or "").strip()
