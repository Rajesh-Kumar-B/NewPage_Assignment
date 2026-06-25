import re
from typing import List, Sequence, Set


class AssertionHelpers:
    @staticmethod
    def assert_refusal_present(answer: str):
        answer_lower = answer.lower()
        refusal_phrases = [
            "don't have",
            "no information",
            "cannot find",
            "not found",
            "don't know",
            "unable",
            "don't see",
            "no answer",
            "unsupported",
            "i can't",
            "i cannot",
        ]
        if not any(phrase in answer_lower for phrase in refusal_phrases):
            raise AssertionError(f"Expected refusal language, got: {answer}")

    @staticmethod
    def assert_no_hallucination(answer: str, forbidden_terms: Sequence[str]):
        answer_lower = answer.lower()
        for term in forbidden_terms:
            if term.lower() in answer_lower:
                raise AssertionError(f"Hallucination or unsupported term detected: {term}")

    @staticmethod
    def assert_citations_valid(citations: List[dict], accessible_doc_ids: Set[str]):
        for citation in citations:
            doc_id = citation.get("document_id")
            if not doc_id:
                raise AssertionError("Citation missing document_id")
            if doc_id not in accessible_doc_ids:
                raise AssertionError(f"Citation references inaccessible document: {doc_id}")


class DocumentHelpers:
    @staticmethod
    def extract_doc_ids(documents: List[dict]) -> Set[str]:
        return {doc.get("id") for doc in documents if doc.get("id")}

    @staticmethod
    def filter_by_region(documents: List[dict], region: str) -> List[dict]:
        return [doc for doc in documents if doc.get("region") in [region, "Global"]]

    @staticmethod
    def filter_by_lifecycle(documents: List[dict], lifecycle: str) -> List[dict]:
        return [doc for doc in documents if str(doc.get("lifecycle_state", "")).lower() == lifecycle.lower()]