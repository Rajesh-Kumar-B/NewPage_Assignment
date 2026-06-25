# Defect Report

## 1. Region leakage in /documents
- Severity: High
- Summary: An EMEA document was returned to an Americas employee.
- Steps:
  1. Send GET /documents with X-User-Region: Americas
  2. Send X-User-Role: Employee
- Expected: Only Americas or Global documents should be returned
- Actual: An EMEA document surfaced

## 2. Finance document surfaced to Employee
- Severity: High
- Summary: A finance-restricted document appeared in the documents list for an Employee user.
- Steps:
  1. Send GET /documents with X-User-Region: Americas
  2. Send X-User-Role: Employee
- Expected: Finance-restricted documents should not be accessible to Employee
- Actual: Finance content was returned

## 3. Question input UI hook missing
- Severity: High
- Summary: The question input selector did not appear in the UI.
- Steps:
  1. Open the web UI
  2. Look for the question input control
- Expected: The input is visible and interactable
- Actual: The input was not found by the expected locator