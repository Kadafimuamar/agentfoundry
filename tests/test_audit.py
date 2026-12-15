import pytest
from pathlib import Path
from agentfoundry.audit import detect_framework, audit_path
from agentfoundry._tokenizer import estimate_tokens
import tempfile, textwrap, os


def test_detect_langchain():
    src = "from langchain.chat_models import ChatOpenAI\nchat = ChatOpenAI()"
    assert detect_framework(src) == "langchain"


def test_detect_openai_agents():
    src = "from openai import agents\nrunner = agents.Runner.run(agent, input)"
    assert detect_framework(src) == "openai-agents"


def test_detect_unknown():
    assert detect_framework("print('hello')") == "unknown"


def test_estimate_tokens_empty():
    assert estimate_tokens("") == 0


def test_estimate_tokens_basic():
    # 400 chars -> 100 tokens
    assert estimate_tokens("a" * 400) == 100


def test_audit_empty_dir():
    with tempfile.TemporaryDirectory() as d:
        result = audit_path(Path(d))
    assert result.framework == "unknown"
    assert any(f.category == "structure" for f in result.findings)


def test_audit_simple_agent():
    src = textwrap.dedent("""\
        from langchain.chat_models import ChatOpenAI
        SYSTEM_PROMPT = "You are a helpful assistant. " * 300
        messages = self.history  # unbounded
        llm = ChatOpenAI()
    """)
    with tempfile.NamedTemporaryFile(suffix=".py", mode="w", delete=False) as f:
        f.write(src)
        path = Path(f.name)
    try:
        result = audit_path(path)
        assert result.framework == "langchain"
    finally:
        os.unlink(path)


def test_audit_no_cme_flagged():
    src = "from langchain.chat_models import ChatOpenAI\nllm = ChatOpenAI()\n"
    with tempfile.NamedTemporaryFile(suffix=".py", mode="w", delete=False) as f:
        f.write(src)
        path = Path(f.name)
    try:
        result = audit_path(path)
        cme_findings = [fi for fi in result.findings if fi.category == "structure" and "CME" in fi.title]
        assert len(cme_findings) == 1
    finally:
        os.unlink(path)


def test_audit_json_format_keys():
    """Verify audit result has the expected top-level shape."""
    src = "from anthropic import Anthropic\nclient = Anthropic()\n"
    with tempfile.NamedTemporaryFile(suffix=".py", mode="w", delete=False) as f:
        f.write(src)
        path = Path(f.name)
    try:
        result = audit_path(path)
        assert result.framework == "anthropic"
        assert isinstance(result.findings, list)
        assert isinstance(result.stats, dict)
    finally:
        os.unlink(path)
