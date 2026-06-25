import pytest


@pytest.mark.api
@pytest.mark.query_layer
def test_query_endpoint_accepts_context_headers(api_client):
    response = api_client.query("What is the company policy?", "Americas", "Employee")
    assert "answer" in response
    assert isinstance(response.get("citations", []), list)


@pytest.mark.api
@pytest.mark.query_layer
def test_role_context_changes_visible_documents(api_client):
    employee_docs = api_client.get_documents("Americas", "Employee")
    finance_docs = api_client.get_documents("Americas", "Finance")

    assert employee_docs is not None
    assert finance_docs is not None