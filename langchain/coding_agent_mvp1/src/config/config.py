from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
PROMPT_DIR = PROJECT_ROOT / "prompts"

DEFAULT_WORK_DIR = PROJECT_ROOT / "workspace"

AGENT_NAME = "AgCamp Coding Agent"

MAX_MODEL_CALLS_PER_RUN = int(os.getenv("MAX_MODEL_CALLS_PER_RUN", "10"))
MAX_READ_BYTES = int(os.getenv("MAX_READ_BYTES", "1000000"))


def hitl_enabled() -> bool:
    return os.getenv("HITL_ENABLED", "true").lower() in ["true", "1", "yes", "y"]


def get_work_dir() -> Path:
    override  = os.getenv("WORK_DIR", "").strip()
    if override:
        return Path(override).expanduser().resolve()
    return DEFAULT_WORK_DIR


def get_prompt_dir() -> Path:
    override = os.getenv("PROMPT_DIR", "").strip()
    if override:
        return Path(override).expanduser().resolve()
    return PROMPT_DIR
