# Design doc — <project name>

*Author · date · status (draft / reviewed / final)*

## 1. Problem

Who has the problem, what they do today, what's painful about it. One paragraph.

## 2. Goals and non-goals

- Goals (measurable where possible): …
- Non-goals (what this deliberately won't do): …

## 3. Users and interface

Who calls it and how (API, chat UI, batch job). Example request and response.

## 4. Approach: workflow or agent?

Which steps are fixed, which need a model's judgement. Why this shape — and what the simplest version that could work looks like.

## 5. Architecture

A diagram (boxes and arrows is fine) and one line per component.

```text
request -> guardrails(in) -> router -> ... -> guardrails(out) -> response
```

## 6. Tools and data

| Tool | Inputs | Output | Read/write | Limits |
|---|---|---|---|---|

Data sources, how they're loaded, what's synthetic.

## 7. Prompts and output schemas

System prompt outline; Pydantic models for every structured output.

## 8. Risks and guardrails

| Risk | Likelihood | Impact | Mitigation (in code) | Test |
|---|---|---|---|---|
| Prompt injection via documents | | | | |
| Acting for the wrong customer | | | | |
| Hallucinated numbers | | | | |
| Runaway loop / cost | | | | |
| PII leakage | | | | |

## 9. Evaluation plan

Case categories and counts, graders (code / LLM-judge / human), pass criteria, how results are logged.

## 10. Observability and cost

What's traced, estimated cost per request, budget limits.

## 11. Milestones

| Milestone | Done when |
|---|---|

## 12. Open questions

What you don't know yet and how you'll find out.
