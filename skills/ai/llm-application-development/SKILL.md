---
name: llm-application-development
description: "Build LLM applications — retrieval, prompting, structured output, evaluation and guardrails."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [ai, llm, retrieval, rag, evaluation, guardrails]
    related_skills: [prompt-engineering, agent-development, ai-architecture, evaluating-llms-harness, qdrant-vector-search]
    category: ai
---

# LLM Application Development

LLM application development is the engineering around a language model: retrieval and context, prompting, structured output, evaluation and guardrails that turn raw model output into a reliable feature.

Knowledge-only: no software is required.

## When to Use
- Designing a retrieval-augmented or tool-using LLM feature.
- Choosing between a prompt, few-shot examples, fine-tuning or retrieval.
- Defining an evaluation set and pass criteria before launch.
- Adding guardrails for unsafe, off-topic or malformed output.

Not for: the model itself (use `deep-learning`), agent loops (use `agent-development`), or prompt wording alone (use `prompt-engineering`).

## Procedure
1. Define the user task, the expected output format and the failure cost.
2. Decide whether the model needs retrieval, tools, fine-tuning or just a prompt, and record why.
3. Build a small evaluation set of real inputs with expected outputs before writing the application.
4. Design retrieval: chunking, embeddings, metadata filters, ranking and how many chunks fit the context.
5. Define the prompt contract: instructions, examples, output schema and what to do when context is missing.
6. Request structured output and validate it against the schema before use; reject or retry on mismatch.
7. Add guardrails: input filters, output checks, citations, rate limits and cost limits.
8. Run the evaluation set, compare variants, and record the pass rate and remaining failures.

## Pitfalls
- Shipping without an evaluation set, so prompt changes cannot be compared.
- Stuffing the context with irrelevant chunks and hoping the model ignores them.
- Trusting the model's structured output without schema validation.
- Assuming a newer model fixes prompt or retrieval defects.
- Letting retrieved text override the system instructions.
- Ignoring token cost and latency per request.

## Verification
- Task and failure cost are stated.
- An evaluation set with expected outputs exists and was run.
- Retrieval settings and context budget are recorded.
- Structured output is validated against a schema.
- Guardrails cover input, output, citations and cost.
- Pass rate and known failures are reported.
