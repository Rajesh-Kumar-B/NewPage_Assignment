import pytest

BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


@pytest.fixture
def api_base_url():
    return BASE_URL