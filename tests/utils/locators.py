"""Flexible locators for the Knowledge Assistant UI."""


class Locators:
    REGION_SELECT = (
        "select[data-testid='region-select'], "
        "select#region-select, "
        "select#region, "
        "select[name='region']"
    )

    ROLE_SELECT = (
        "select[data-testid='role-select'], "
        "select#role-select, "
        "select#role, "
        "select[name='role']"
    )

    QUESTION_INPUT = (
        "input[data-testid='question-input'], "
        "textarea[data-testid='question-input'], "
        "input#question-input, "
        "textarea#question-input, "
        "input#question, "
        "textarea#question, "
        "input[name='question'], "
        "textarea[name='question'], "
        "input[placeholder*='question' i], "
        "textarea[placeholder*='question' i], "
        "input[placeholder*='ask' i], "
        "textarea[placeholder*='ask' i], "
        "input[aria-label*='question' i], "
        "textarea[aria-label*='question' i], "
        "input[type='text']:not([disabled]), "
        "textarea:not([disabled])"
    )

    ASK_QUESTION_BUTTON = (
        "button[data-testid='submit-btn'], "
        "button[data-testid='ask-question-button'], "
        "button[data-testid='submit-button'], "
        "button[data-testid='submit'], "
        "button#ask-question-button, "
        "button#ask-button, "
        "button[type='submit'], "
        "input[type='submit'], "
        "[data-testid='submit-btn'], "
        "[data-testid='ask-question-button'], "
        "[data-testid='submit-button']"
    )

    ANSWER = "#answer, .answer, div.answer"
    ANSWER_TEXT = (
        "[data-testid='answer-text'], "
        "#answer, "
        ".answer, "
        "div.answer"
    )

    CITATION_ITEM = "[data-testid='citation-item'], .citation-item"
    CITATION_LINK = "[data-testid='citation-link'], .citation-link"
    CITATION_QUOTE = "[data-testid='citation-quote'], .citation-quote"
    CITATION_SOURCE = "[data-testid='citation-source'], .citation-source"

    DOCUMENTS_PANEL = "[data-testid='documents-panel'], #documents-panel, .documents-panel"
    DOC_LIST_ITEM = "[data-testid='doc-list-item'], .doc-list-item"
    DOC_TITLE = "[data-testid='doc-title'], .doc-title"
    DOC_METADATA = "[data-testid='doc-metadata'], .doc-metadata"

    LOADING_SPINNER = "[data-testid='loading-spinner'], .loading-spinner"
    ERROR_MESSAGE = "[data-testid='error-message'], .error-message"
    SUCCESS_MESSAGE = "[data-testid='success-message'], .success-message"

    SUBMIT_BTN = ASK_QUESTION_BUTTON
    RESET_BTN = "button[data-testid='reset-btn'], button#reset-btn"
    CLOSE_BTN = "button[data-testid='close-btn'], button#close-btn"