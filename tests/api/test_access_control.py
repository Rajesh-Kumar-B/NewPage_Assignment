import pytest

from tests.utils.helpers import DocumentHelpers


@pytest.mark.api
@pytest.mark.access_control
def test_documents_endpoint_respects_region_and_role(api_client):
    docs = api_client.get_documents("Americas", "Employee")
    assert docs is not None

    allowed = DocumentHelpers.filter_by_region(docs, "Americas")
    for doc in docs:
        region = str(doc.get("region") or "").strip()
        assert region in {"Americas", "Global"}, f"Region leak detected: {doc.get('id')} -> {region}"


@pytest.mark.api
@pytest.mark.access_control
def test_documents_endpoint_excludes_draft_review_retired(api_client):
    docs = api_client.get_documents("Americas", "Employee")
    forbidden = {"draft", "in review", "retired"}

    for doc in docs:
        lifecycle = str(doc.get("lifecycle_state", "")).lower()
        assert lifecycle not in forbidden, f"Forbidden lifecycle surfaced: {doc.get('id')} -> {lifecycle}"


@pytest.mark.api
@pytest.mark.access_control
def test_finance_docs_hidden_from_employee(api_client):
    docs = api_client.get_documents("Americas", "Employee")

    for doc in docs:
        audience = str(doc.get("audience", "")).lower()
        assert "finance" not in audience, f"Finance document leaked to Employee: {doc.get('id')}"