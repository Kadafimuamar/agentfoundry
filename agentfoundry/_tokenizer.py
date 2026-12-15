"""Conservative token estimator (no tiktoken dependency required)."""

def estimate_tokens(text: str) -> int:
    """Estimate token count. ~4 chars per token, conservative."""
    if not text:
        return 0
    return max(1, len(text) // 4)
