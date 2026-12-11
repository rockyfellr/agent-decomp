"""Model slugs for each role. Override any of them via .env.

AGENT_MODEL             task agent (Qwen3.5-27B)
ORACLE_MODEL            oracle state generator (Claude Sonnet 4.6)
GENERALIZABILITY_MODEL  second task agent for the Exp 1 subset
ACON_MODEL              ACON compression, defaults to AGENT_MODEL
"""
from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()

AGENT_MODEL: str = os.environ.get("AGENT_MODEL", "qwen/qwen3.5-27b")
ORACLE_MODEL: str = os.environ.get("ORACLE_MODEL", "anthropic/claude-sonnet-4-6")
GENERALIZABILITY_MODEL: str = os.environ.get("GENERALIZABILITY_MODEL", "openai/gpt-5.2")
ACON_MODEL: str = os.environ.get("ACON_MODEL", AGENT_MODEL)
