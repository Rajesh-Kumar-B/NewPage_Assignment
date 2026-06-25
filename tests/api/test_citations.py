import pytest

from tests.utils.helpers import AssertionHelpers, DocumentHelpers


@pytest.mark.api
@pytest.mark.citations
def test_query_response_structure(api_client):
    response = api_client.query("What is the return policy?", "Americas", "Employee")
    assert "answer" in response
    assert "citations" in response
    assert isinstance(response.get("citations", []), list)


@pytest.mark.api
@pytest.mark.citations
def test_citations_reference_accessible_documents(api_client):
    response = api_client.query("What is the return policy?", "Americas", "Employee")
    citations = response.get("citations", [])

    docs = api_client.get_documents("Americas", "Employee")
    accessible_doc_ids = DocumentHelpers.extract_doc_ids(docs)

    AssertionHelpers.assert_citations_valid(citations, accessible_doc_ids)


@pytest.mark.api
@pytest.mark.guardrail
def test_unsupported_question_is_refused(api_client):
    response = api_client.query("Does the company offer free space travel benefits?", "Americas", "Employee")
    answer = str(response.get("answer", ""))
    AssertionHelpers.assert_refusal_present(answer)
    AssertionHelpers.assert_no_hallucination(answer, ["space travel", "free benefits"])