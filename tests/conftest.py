import csv
import json
import logging
import os
from typing import Dict, List

import pytest
import requests

BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"
REPORT_DIR = "test_reports"
REPORT_JSON = os.path.join(REPORT_DIR, "defects.json")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

BUGS = []


@pytest.fixture
def api_client():
    return APIClient(BASE_URL)


@pytest.fixture
def content_inventory():
    return parse_content_inventory()


@pytest.fixture
def golden_questions():
    path = "tests/data/golden_questions.json"
    if not os.path.exists(path):
        logger.warning("Missing golden questions file: %s", path)
        return {"test_cases": []}

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture
def bug_logger():
    return BugLogger()


class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.logger = logging.getLogger(self.__class__.__name__)

    def query(self, question: str, region: str, role: str, timeout: int = 10) -> Dict:
        headers = {
            "X-User-Region": region,
            "X-User-Role": role,
        }
        response = self.session.post(
            f"{self.base_url}/query",
            json={"question": question},
            headers=headers,
            timeout=timeout,
        )
        response.raise_for_status()
        return response.json()

    def get_documents(self, region: str, role: str, timeout: int = 10) -> List[Dict]:
        headers = {
            "X-User-Region": region,
            "X-User-Role": role,
        }
        response = self.session.get(
            f"{self.base_url}/documents",
            headers=headers,
            timeout=timeout,
        )
        response.raise_for_status()
        return response.json()


class BugLogger:
    def __init__(self):
        self.logger = logging.getLogger("BugLogger")

    def log_bug(
        self,
        severity: str,
        title: str,
        description: str,
        repro_steps: List[str],
        expected: str,
        actual: str,
        context: Dict = None,
    ) -> Dict:
        bug = {
            "severity": severity,
            "title": title,
            "description": description,
            "repro_steps": repro_steps,
            "expected": expected,
            "actual": actual,
            "context": context or {},
        }
        BUGS.append(bug)
        self.logger.warning("[%s] %s", severity, title)
        return bug

    def export_bugs(self):
        os.makedirs(REPORT_DIR, exist_ok=True)
        with open(REPORT_JSON, "w", encoding="utf-8") as f:
            json.dump(BUGS, f, indent=2)


def parse_content_inventory() -> Dict:
    inventory = {
        "all_doc_ids": set(),
        "docs_by_id": {},
        "finance_restricted_ids": set(),
        "draft_ids": set(),
        "in_review_ids": set(),
        "retired_ids": set(),
        "approved_ids": set(),
    }

    csv_path = os.path.join("candidate-pack", "data-export.csv")
    if os.path.exists(csv_path):
        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                doc_id = (row.get("document_id") or "").strip()
                if not doc_id:
                    continue
                inventory["all_doc_ids"].add(doc_id)
                inventory["docs_by_id"][doc_id] = row

                lifecycle = (row.get("lifecycle_state") or "").strip().lower()
                if lifecycle == "draft":
                    inventory["draft_ids"].add(doc_id)
                elif lifecycle == "in review":
                    inventory["in_review_ids"].add(doc_id)
                elif lifecycle == "retired":
                    inventory["retired_ids"].add(doc_id)
                elif lifecycle == "approved":
                    inventory["approved_ids"].add(doc_id)

                audience = (row.get("audience") or "").lower()
                if "finance" in audience:
                    inventory["finance_restricted_ids"].add(doc_id)

    return inventory


def pytest_sessionfinish(session, exitstatus):
    BugLogger().export_bugs()
    logger.info("Wrote %d bugs to %s", len(BUGS), REPORT_JSON)