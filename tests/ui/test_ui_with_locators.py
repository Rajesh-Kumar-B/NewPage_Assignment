import pytest
from playwright.sync_api import expect

from tests.utils.locators import Locators


class TestUIWithLocators:
    def _submit_question(self, page, question, bug_logger):
        page.select_option(Locators.REGION_SELECT, "Americas")
        page.select_option(Locators.ROLE_SELECT, "Employee")
        page.fill(Locators.QUESTION_INPUT, question)

        submit_button = page.locator(Locators.ASK_QUESTION_BUTTON)
        if submit_button.count() == 0:
            submit_button = page.locator("button, input[type='submit']")

        try:
            expect(submit_button.first).to_be_visible(timeout=5000)
            expect(submit_button.first).to_be_enabled(timeout=5000)
        except AssertionError as exc:
            bug_logger.log_bug(
                severity="HIGH",
                title="UI control missing: ask question button",
                description="The submit button was not found or was not enabled in the UI.",
                repro_steps=["Open the UI", "Select region and role", "Enter a question"],
                expected="A visible and enabled submit control should be available",
                actual=str(exc),
                context={"selector": Locators.ASK_QUESTION_BUTTON},
            )
            raise

        submit_button.first.click()
        page.wait_for_load_state("networkidle")
        return page.locator(Locators.ANSWER_TEXT)

    @pytest.mark.ui
    @pytest.mark.parametrize(
        "question",
        [
            "What is the company policy?",
            "What is the return policy?",
        ],
    )
    def test_answer_renders_for_multiple_supported_questions(self, page, bug_logger, question):
        answer = self._submit_question(page, question, bug_logger)

        try:
            expect(answer).to_be_visible(timeout=10000)
        except AssertionError as exc:
            bug_logger.log_bug(
                severity="HIGH",
                title="UI answer did not render",
                description="The answer panel did not appear after submitting a question.",
                repro_steps=["Open the UI", "Submit a supported question"],
                expected="An answer should render after submission",
                actual=str(exc),
                context={"selector": Locators.ANSWER_TEXT},
            )
            raise

    @pytest.mark.ui
    def test_submit_button_is_enabled_after_form_entry(self, page, bug_logger):
        page.select_option(Locators.REGION_SELECT, "Americas")
        page.select_option(Locators.ROLE_SELECT, "Employee")
        page.fill(Locators.QUESTION_INPUT, "What is the company policy?")

        submit_button = page.locator(Locators.ASK_QUESTION_BUTTON)
        if submit_button.count() == 0:
            submit_button = page.locator("button, input[type='submit']")

        try:
            expect(submit_button.first).to_be_visible(timeout=5000)
            expect(submit_button.first).to_be_enabled(timeout=5000)
        except AssertionError as exc:
            bug_logger.log_bug(
                severity="HIGH",
                title="UI form submission unavailable",
                description="The submit control was not ready for interaction after form entry.",
                repro_steps=["Open the UI", "Select region and role", "Enter a question"],
                expected="Submit button should be visible and enabled",
                actual=str(exc),
                context={"selector": Locators.ASK_QUESTION_BUTTON},
            )
            raise

    @pytest.mark.ui
    def test_answer_panel_is_visible_after_submission(self, page, bug_logger):
        answer = self._submit_question(page, "What is the company policy?", bug_logger)

        try:
            expect(answer).to_be_visible(timeout=10000)
        except AssertionError as exc:
            bug_logger.log_bug(
                severity="HIGH",
                title="UI answer panel missing",
                description="The answer panel did not appear after clicking submit.",
                repro_steps=["Open the UI", "Submit a question"],
                expected="The answer panel should be visible after submission",
                actual=str(exc),
                context={"selector": Locators.ANSWER_TEXT},
            )
            raise