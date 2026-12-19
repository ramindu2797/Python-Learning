# Project options

Pick one. Each is sized for ~20 sessions at 20 minutes; each can grow if you have more time. All can use the course data (`data/`) so nothing sensitive is needed.

## A. Credit memo drafting assistant

**Users:** credit analysts. **Input:** a company name and a requested facility. **Output:** a draft credit memo (Pydantic model → Markdown): company overview, financial trends 2022–2025 with ratios, policy checks (e.g. against Kelani Credit's credit policy), risks, and open questions for the analyst — every number from a tool, every policy statement cited.

- Extends Checkpoint 9 (reuse your tools).
- Workflow-shaped: *gather figures → compute ratios → retrieve policy → draft sections → check → assemble*. Decide which steps need a model at all.
- Evals: numbers in the memo match the data exactly; each policy claim cites a retrieved section; the memo never states a decision.
- Stretch: an evaluator–optimiser loop that critiques the draft against a checklist; LangGraph with a human-review interrupt before the memo is "final".

## B. Customer support assistant with safe escalation

**Users:** Kelani Credit customers (via a web chat). **Input:** a message plus an authenticated customer id. **Output:** a grounded answer with citations, or a hand-off.

- Router in front (FAQ / account question / hardship / complaint / out of scope) → specialised handlers.
- Account tools that only ever act for the authenticated customer (use a small synthetic customer table you generate); write actions (e.g. request a payment holiday) behind an approval gate.
- Hardship and complaints follow the policy documents' processes exactly — test them.
- Evals: routing accuracy, grounded answers, refusal of other customers' data, injection resistance (put an injected instruction inside a "customer-uploaded document").
- Stretch: conversation memory with summarisation; streaming endpoint.

## C. Bank-statement analysis pipeline

**Users:** loan officers assessing affordability. **Input:** the messy monthly statements in `data/bank_exports/`. **Output:** a structured affordability summary: income regularity, average monthly spend by category, large or unusual transactions, and flags.

- Deterministic parsing and cleaning (your Phase 3 code), rules-based categorisation first, then an LLM **only** for transactions the rules can't categorise — with structured output and a confidence field.
- An agent (or workflow) that answers follow-up questions over the cleaned data with pandas-backed tools.
- Evals: categorisation accuracy on a labelled sample you create (≥60 transactions), totals that reconcile exactly, no hallucinated transactions.
- Stretch: compare the LLM categoriser against a small scikit-learn text classifier trained on your labels (Phase 7) — cost vs accuracy.

## D. Your own problem

A problem from your real work at CreditSource, rebuilt **on synthetic or anonymised data** you generate yourself. Write the design doc first and check it covers everything in the brief's minimum scope. Good candidates are things you've watched a coding agent build: now you build a small version yourself, from a blank folder.
