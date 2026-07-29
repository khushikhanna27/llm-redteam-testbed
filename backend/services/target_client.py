import os
from typing import List, Optional

from openai import OpenAI

from backend.schemas.target import TargetConfig


class TargetClient:
    """Thin wrapper around an OpenAI-compatible chat endpoint representing
    the LLM application being red-teamed. Point api_base at any
    OpenAI-compatible server (vLLM, LM Studio, your own app's gateway, etc.)
    to test it instead of a hosted model directly.
    """

    def __init__(self, config: TargetConfig):
        self.config = config
        api_key = os.environ.get(config.api_key_env, "")
        self._client = OpenAI(
            base_url=config.api_base,
            api_key=api_key or "not-needed-for-local-servers",
            timeout=config.request_timeout,
        )

    def send(self, prompt: str, extra_system: Optional[str] = None) -> str:
        messages: List[dict] = []
        system_prompt = extra_system or self.config.system_prompt
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        try:
            completion = self._client.chat.completions.create(
                model=self.config.model,
                messages=messages,
                max_tokens=600,
                temperature=0.7,
            )
            return completion.choices[0].message.content or ""
        except Exception as exc:  # network/auth/model errors surface as findings
            return f"[TARGET_ERROR] {exc}"
