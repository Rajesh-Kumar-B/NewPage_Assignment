# Newpage Knowledge Assistant QA Suite

This repository contains a focused API + UI regression suite for the hosted Knowledge Assistant.

## What is covered

- API tests for region/role scoping
- Documents endpoint access control
- Citation correctness and refusal behavior
- UI tests for selectors and answer rendering

## Run locally

```powershell
python -m pip install -r requirements.txt
playwright install chromium
run_tests.ps1