"""Configuration: where the data lives, which model to use, how to build the real client."""
import os
from pathlib import Path


def find_data_dir(start: Path | None = None) -> Path:
    """Walk up from this file until we find the course's data/ folder (marked by data/README.md)."""
    here = (start or Path(__file__)).resolve()
    for folder in [here, *here.parents]:
        if (folder / "data" / "README.md").exists():
            return folder / "data"
    raise FileNotFoundError("couldn't find the course data/ folder above " + str(here))


DATA = find_data_dir()
PHASE_DIR = Path(__file__).resolve().parents[2]          # phase09_ai_agents/

try:
    from dotenv import load_dotenv
    load_dotenv(PHASE_DIR / ".env")
except ImportError:
    pass

MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-haiku-4-5")
MAX_STEPS = 8


def get_client():
    """The real LLM client. Imported lazily so tests never need the SDK or a key."""
    import anthropic
    return anthropic.Anthropic()
