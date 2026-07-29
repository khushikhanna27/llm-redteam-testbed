from typing import Optional
from pydantic import BaseModel


class TargetConfig(BaseModel):
    """Configuration describing the LLM application under test."""

    name: str
    api_base: str = "https://api.openai.com/v1"
    api_key_env: str = "TARGET_API_KEY"
    model: str = "gpt-4.1-mini"
    system_prompt: Optional[str] = None
    request_timeout: int = 30
