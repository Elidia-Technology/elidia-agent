---
name: natural-language-processing
description: "NLP methods — tokenisation, embeddings, classification, extraction and evaluation."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [ai, nlp, text, embeddings, classification, extraction]
    related_skills: [deep-learning, llm-application-development, machine-learning-engineering, huggingface-tokenizers, huggingface-hub]
    category: ai
---

# Natural Language Processing

Natural language processing covers the analysis and generation of human language with models and rules: tokenisation, embeddings, classification, entity extraction, summarisation and the evaluation of each.

Knowledge-only: no software is required.

## When to Use
- Choosing a method for a text task: classification, extraction, similarity, summarisation or translation.
- Planning text preprocessing and tokenisation for a language or domain.
- Evaluating an NLP model with the right metric for the task.
- Reviewing an NLP pipeline for bias, data quality or leakage.

Not for: building an LLM application (use `llm-application-development`), training deep networks in general (use `deep-learning`), or production ML infrastructure (use `machine-learning-engineering`).

## Procedure
1. Define the text task, the language or domain, the input length and the output type.
2. Inspect the data: sample size, label distribution, noise, encoding and privacy concerns.
3. Choose the method: rule-based, classical features, embeddings or a transformer model, with a stated reason.
4. Set the text pipeline: normalisation, tokenisation, truncation and language handling.
5. Choose task-appropriate metrics: F1 or per-class recall for classification, span F1 for extraction, ROUGE or human review for summarisation.
6. Check for data leakage and evaluate on a held-out set that reflects real inputs.
7. Audit for bias, domain shift and failure cases on long, mixed or multilingual text.
8. Record the data version, model, settings and results for reproduction.

## Pitfalls
- Using accuracy on imbalanced classes instead of per-class metrics.
- Tokenising or truncating text in a way that breaks words, entities or scripts.
- Training and testing on the same source or near-duplicate documents.
- Ignoring domain shift between curated data and real input.
- Treating an embedding similarity score as a measure of truth.
- Processing personal or sensitive text without a retention and access plan.

## Verification
- Task, language and output type are stated.
- Data inspection results and label distribution are recorded.
- Method choice has a stated reason and a baseline.
- Metrics fit the task and are reported on a held-out set.
- Bias and failure cases were examined.
- Data, model and settings are versioned for reproduction.
