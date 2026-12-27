import os
from urllib.parse import urlsplit


def completion_options(model=None):
    """Skip optional reasoning on the local Qwen3 server for short responses."""
    model = model or os.getenv("MODEL")
    host = urlsplit(os.getenv("BASE_URL", "")).hostname
    options = {"model": model}
    if host in {"localhost", "127.0.0.1", "::1"} and (model or "").partition(":")[0] == "qwen3":
        options["reasoning_effort"] = "none"
    return options
