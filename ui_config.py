import os

CARTESIA_API_KEY = os.getenv("CARTESIA_API_KEY", "")
CARTESIA_API_VERSION = os.getenv("CARTESIA_API_VERSION", "2025-04-16")
CARTESIA_AGENT_ID = os.getenv("CARTESIA_AGENT_ID", "")

API_BASE = os.getenv("CARTESIA_API_BASE", "https://api.cartesia.ai")

if not CARTESIA_API_KEY:
    raise RuntimeError("CARTESIA_API_KEY is required for the UI server to fetch calls.")
if not CARTESIA_AGENT_ID:
    raise RuntimeError("CARTESIA_AGENT_ID is required for the UI server to filter calls.")
