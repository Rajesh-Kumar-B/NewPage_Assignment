import logging

import pytest
from playwright.sync_api import expect

from tests.utils.locators import Locators

logger = logging.getLogger(__name__)


class TestUIScoping:
    @pytest.mark.ui
    def test_region_selector_visible(self, page, bug_logger):
        locator = page.locator(Locators.REGION_SELECT)
        try:
            expect(locator).to_be_visible(timeout=5000)
        except AssertionError as exc:
            bug_logger.log_bug(
                severity="HIGH",
                title="UI selector missing: region select",
                description="The region selector did not appear in the UI.",
                repro_steps=["Open the app", "Check for region selector"],
                expected="Region selector should be visible",
                actual=str(exc),
                context={"selector": Locators.REGION_SELECT},
            )
            raise

    @pytest.mark.ui
    def test_role_selector_visible(self, page, bug_logger):
        locator = page.locator(Locators.ROLE_SELECT)
        try:
            expect(locator).to_be_visible(timeout=5000)
        except AssertionError as exc:
            bug_logger.log_bug(
                severity="HIGH",
                title="UI selector missing: role select",
                description="The role selector did not appear in the UI.",
                repro_steps=["Open the app", "Check for role selector"],
                expected="Role selector should be visible",
                actual=str(exc),
                context={"selector": Locators.ROLE_SELECT},
            )
            raise

    @pytest.mark.ui
    def test_question_input_visible(self, page, bug_logger):
        locator = page.locator(Locators.QUESTION_INPUT)
        try:
            expect(locator).to_be_visible(timeout=5000)
        except AssertionError as exc:
            bug_logger.log_bug(
                severity="HIGH",
                title="UI selector missing: question input",
                description="The question input did not appear in the UI.",
                repro_steps=["Open the app", "Check for question input"],
                expected="Question input should be visible",
                actual=str(exc),
                context={"selector": Locators.QUESTION_INPUT},
            )
            raise