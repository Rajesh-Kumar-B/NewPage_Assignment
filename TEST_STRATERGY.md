
# Test Strategy and Prioritisation

I would start with the highest-risk behavior first: access control and grounding. In this system, the most damaging failures are not crashes but policy violations and unsupported answers. A user can be shown content they should not see, or receive an answer that looks plausible but is not grounded in approved content. Those failures are costly and easy to miss without targeted testing.

My first pass would focus on a small set of golden questions that represent the core policy boundaries:
- a normal authorized question
- a region-scoped question that should be refused or blocked
- a role-scoped question that should be blocked for a lower-privilege user
- a lifecycle-controlled question involving Draft/In Review/Retired content
- an unsupported or adversarial question that should not trigger a hallucinated answer

The risk is concentrated in three areas:
1. Access boundary failures: content leaking across region or role boundaries
2. Grounding failures: citations pointing to the wrong document or answers inventing unsupported content
3. Lifecycle failures: content that should not surface because it is Draft, In Review, or Retired

I would test those at the cheapest layer that gives confidence. The API layer is the best place to verify policy enforcement because it is fast and data-driven. The UI layer should focus on UI-specific behavior: selectors, loading/answer rendering, and whether the documents panel and answer display are present for the selected user context.

I would not spend the first iteration on exhaustive combinatorial coverage. A full matrix of all regions, roles, lifecycle states, and question types is too large and not the best use of time. Instead, I would prioritize:
- one representative positive path
- one negative path per major policy rule
- a small adversarial set for guardrails and hallucination resistance

The suite should be maintainable and resilient to model or prompt changes. That means asserting on behavior and structural properties, not brittle exact-string matches. For example, I would check that a refusal contains refusal language, that citations point to accessible documents, and that protected content is absent from retrieved documents.