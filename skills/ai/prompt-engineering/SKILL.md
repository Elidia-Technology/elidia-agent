---
name: prompt-engineering
description: "Write and evaluate prompts — instructions, examples, structured output and testing."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [ai, prompting, instructions, evaluation, structured-output]
    related_skills: [llm-application-development, agent-development, natural-language-processing, dspy, instructor]
    category: ai
---

# Prompt Engineering

Prompt engineering is the practice of writing instructions, examples and output contracts for a language model so that its behaviour is predictable and can be tested.

Knowledge-only: no software is required.

## When to Use
- Writing a system prompt or task prompt for an LLM feature.
- Turning a vague request into an instruction with a clear output format.
- Comparing prompt variants with a small evaluation set.
- Debugging a prompt that is inconsistent, verbose or ignores constraints.

Not for: the application around the model (use `llm-application-development`), agent loops (use `agent-development`), or model training (use `deep-learning`).

## Procedure
1. State the task, the audience, the inputs and the exact output format wanted.
2. Write the role and goal first, then the constraints, then the examples, then the output schema.
3. Give one or two examples that show the hard cases rather than easy ones.
4. Tell the model what to do when information is missing or the request is out of scope.
5. Ask for structured output and define every field, type and allowed value.
6. Test the prompt on a fixed set of inputs, including edge cases and bad input.
7. Change one thing at a time, compare results on the same set and keep the version that wins.
8. Record the final prompt, its version and the evaluation results alongside the code.

## Pitfalls
- Stacking contradictory instructions and hoping the model resolves them.
- Writing long prose rules where a short example would be clearer.
- Changing several things at once so the improvement cannot be attributed.
- Testing only on happy-path inputs.
- Assuming a prompt that works on one model works on another.
- Leaving the prompt untracked so a regression cannot be traced.

## Verification
- Task, audience and output format are stated.
- Constraints, examples and output schema are present and consistent.
- Missing-information and out-of-scope behaviour is defined.
- The prompt was run on a fixed evaluation set including edge cases.
- The final prompt and its evaluation results are recorded and versioned.
