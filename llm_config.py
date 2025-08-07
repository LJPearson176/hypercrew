# llm_config.py
from crewai.llm import LLM
import httpx

# ── Shared runtime settings ─────────────────────────────────
_OLLAMA_URL   = "http://localhost:11434"
_TIMEOUT_S    = 600          # generous for long contexts
_RETRIES      = 3

# HTTPX client with extended timeouts
_HTTPX_CLIENT = httpx.Client(
    timeout=httpx.Timeout(
        connect=10.0,
        read=_TIMEOUT_S,
        write=30.0,
        pool=5.0,
    )
)

# ── Reasoning-heavy model (best quality, slower) ───────────
deepseek_reasoner = LLM(
    model="ollama/deepseek-r1:8b",
    base_url=_OLLAMA_URL,
    client=_HTTPX_CLIENT,
    timeout=None,
    max_retries=_RETRIES,
)

# ── Fast summariser / light-weight model (cheap tokens) ────
llama_fast = LLM(
    model="ollama/llama3.2:latest",
    base_url=_OLLAMA_URL,
    client=_HTTPX_CLIENT,
    timeout=None,
    max_retries=_RETRIES,
)

# Convenience alias to keep old code working
local_llm = deepseek_reasoner
