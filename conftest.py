"""Test setup. The tests check your code in my_aurora/ and need no API key."""
import importlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))


@pytest.fixture
def load():
    return lambda module: importlib.import_module(f"my_aurora.{module}")


@pytest.fixture
def fake(load):
    """fake(["answer 1", "answer 2"]) makes a pretend model."""
    return load("llm").FakeLLM
