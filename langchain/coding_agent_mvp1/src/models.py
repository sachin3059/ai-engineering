from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# coding_agent_mvp1/.env (parent of src/)
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(_PROJECT_ROOT / ".env")
load_dotenv()  # optional: variables from cwd when you run the app

@dataclass(frozen=True)
class Provider:
    name: str
    token_env: str
    base_url_env: str
    model_env: str
    default_model: str
    is_free: bool = False


PROVIDERS = [
    Provider(
        name="Snowflake AI",
        token_env="SNOWFLAKE_TOKEN",
        base_url_env="SNOWFLAKE_BASE_URL",
        model_env="SNOWFLAKE_MODEL",
        default_model="openai-gpt-5-mini",
    ),
]


def select_provider() -> Provider:
    for provider in PROVIDERS:
        if os.getenv(provider.token_env) and os.getenv(provider.base_url_env):
            return provider
    raise RuntimeError(
        "Snowflake AI not configured. Set SNOWFLAKE_TOKEN and SNOWFLAKE_BASE_URL "
        f"(e.g. in {_PROJECT_ROOT / '.env'})."
    )


def build_chat_model() -> tuple[ChatOpenAI, Provider]:
    provider = select_provider()
    model = os.getenv(provider.model_env, provider.default_model)

    llm = ChatOpenAI(
        model=model,
        api_key=os.getenv(provider.token_env),
        base_url=os.getenv(provider.base_url_env),
    )
    return llm, provider