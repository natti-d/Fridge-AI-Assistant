"""Check cloud AI credentials/reachability and local hardware compatibility for Ollama/Llama."""

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

import httpx

# Ensure backend package is importable when run directly
BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import settings  # noqa: E402


def get_system_ram_gb() -> float:
    """Return total physical RAM in GB on macOS/Linux."""
    system = platform.system()
    if system == "Darwin":
        out = subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True).strip()
        return int(out) / (1024 ** 3)
    if system == "Linux":
        with open("/proc/meminfo", "r", encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("MemTotal:"):
                    kb = int(line.split()[1])
                    return kb / (1024 ** 2)
    return 0.0


def check_url(url: str, timeout: float = 4.0) -> str:
    """Perform a lightweight GET/HEAD reachability probe without sending secrets."""
    try:
        resp = httpx.get(url, timeout=timeout)
        return f"reachable (HTTP {resp.status_code})"
    except Exception as exc:  # noqa: BLE001
        return f"unreachable ({type(exc).__name__}: {exc})"


def main() -> None:
    print("=== AI Fridge Readiness Check ===")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {platform.system()} {platform.machine()}")

    ram_gb = get_system_ram_gb()
    print(f"System RAM: {ram_gb:.1f} GB")
    if ram_gb >= 16:
        print("Local Llama recommendation: llama3.1:8b (or llama3.2:3b for faster responses)")
    elif ram_gb >= 8:
        print("Local Llama recommendation: llama3.2:3b (~2.0 GB quantized) — fits comfortably in 8 GB RAM")
    else:
        print("Local Llama recommendation: llama3.2:1b (~1.3 GB quantized) due to limited RAM")

    print("\n--- SDK & Tooling Availability ---")
    for tool in ("ollama", "flutter", "dart"):
        path = shutil.which(tool)
        print(f"  {tool}: {path if path else 'NOT INSTALLED'}")

    print("\n--- Environment Keys Configured ---")
    print(f"  OPENAI_API_KEY: {'SET' if settings.OPENAI_API_KEY else 'NOT SET'}")
    print(f"  GEMINI_API_KEY: {'SET' if settings.GEMINI_API_KEY else 'NOT SET'}")
    print(f"  OLLAMA_BASE_URL: {settings.OLLAMA_BASE_URL} (model: {settings.OLLAMA_MODEL})")

    print("\n--- Endpoint Reachability ---")
    print(f"  OpenAI API: {check_url('https://api.openai.com/v1/models')}")
    print(f"  Gemini API: {check_url('https://generativelanguage.googleapis.com')}")
    print(f"  Ollama Local: {check_url(settings.OLLAMA_BASE_URL)}")


if __name__ == "__main__":
    main()
