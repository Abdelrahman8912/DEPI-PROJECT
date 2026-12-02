# pytest runs this file automatically before the tests.
# It prepares a safe test environment:
#   - a temporary database built from catalog.csv (your real database is never touched)
#   - a fake Redis (a plain dictionary), so tests do not need a Redis server
#   - a fake AI, so tests do not need a Groq key and always give the same answers

import json

import pytest

from app.agent import memory
from app.database.connection import get_connection
from app.database.seed import seed_database


@pytest.fixture(scope="session", autouse=True)
def use_temporary_database(tmp_path_factory):
    temporary_file = tmp_path_factory.mktemp("database") / "test.db"

    # Point the app at the temporary file only while the tests run.
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr("app.database.connection.DATABASE_PATH", temporary_file)
        seed_database()
        yield


class FakeRedis:
    """Works like the few Redis commands we use, but keeps everything in a dictionary."""

    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def setex(self, key, seconds, value):
        self.data[key] = value

    def ping(self):
        return True


@pytest.fixture(autouse=True)
def clean_state(monkeypatch):
    """Before every test: empty cache, no conversations, empty request log."""
    fake_redis = FakeRedis()
    monkeypatch.setattr("app.cache.get_client", lambda: fake_redis)
    memory.clear_all_sessions()

    connection = get_connection()
    connection.execute("DELETE FROM request_logs")
    connection.commit()
    connection.close()
    return fake_redis


class FakeLLM:
    """Pretends to be Groq.

    Set `understanding` (a dictionary) to control what the 'understand' step receives.
    Set `answer` to a text, or to a function that receives the messages and returns text.
    Every call is saved in `calls` so tests can look at what was sent."""

    def __init__(self):
        self.understanding = {"intent": "other", "reply": "Hello!"}
        self.answer = "Here is my answer."
        self.calls = []

    def __call__(self, messages, json_mode=False):
        self.calls.append({"messages": messages, "json_mode": json_mode})
        if json_mode:
            if isinstance(self.understanding, str):
                return self.understanding  # lets a test return broken JSON on purpose
            return json.dumps(self.understanding)
        return self.answer(messages) if callable(self.answer) else self.answer


@pytest.fixture
def fake_llm(monkeypatch):
    fake = FakeLLM()
    monkeypatch.setattr("app.agent.llm.ask_llm", fake)
    return fake
