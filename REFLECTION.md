# Reflection

AI evaluation tools are useful for checking structural properties and for creating repeatable, data-driven checks, especially for retrieval-grounded systems. They are excellent at catching obvious regressions such as missing citations, missing access control behavior, and unsupported claims that are easy to miss in manual exploration.

However, they are not a complete substitute for product understanding. The most important failures in this kind of system are often context-dependent and nuanced. A model can produce a superficially correct answer that is still not fully grounded, or a retrieval layer can appear to work while leaking policy-bound content in edge cases. For that reason, I would trust rules-based checks and policy assertions most strongly. I would trust semantic evaluation tools more for broad regression detection and less for final policy correctness.

To keep the suite maintainable, I would keep the test data independent from implementation details. The golden set should describe user intent and expected policy behavior, not specific prompt phrasing or exact output text. I would also keep UI tests focused on UI behavior, and API tests focused on policy and data behavior. That separation keeps the suite stable when prompts or models change.

If I had more time, I would add richer scoring around grounding and citation quality, a small drift-reporting mechanism for changed answers over time, and more negative-path cases involving prompt injection and cross-region content leakage.