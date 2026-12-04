---
title: Multilingual Long-Context Safety in Tool-Using Agents
summary: Evaluating how language, context length, prompt position, runtime guardrails, and downstream agent behavior interact to shape safety in tool-using AI systems.
themes: [agentic-ai, security-privacy]
publications: [alam2026guardrails]
links:
  - label: Paper and project
    url: https://jahangircsebuet.github.io/publication/when-guardrails-fail
order: 5
featured: true
---
## The problem

Safety guardrails for large language models are often evaluated as isolated text classifiers. In tool-using agents, however, an upstream guardrail decision is only one part of a larger process: a missed harmful request may or may not propagate into an unsafe downstream action, and that outcome can vary across languages and long-context conditions.

## Research contributions

This project develops a multilingual guard-to-agent evaluation framework that follows harmful prompts from runtime guardrail decisions to downstream tool-selection behavior. The study expands 1,901 unsafe English prompts across 98 languages, covering 19 harm categories and up to 186,298 multilingual instances. It evaluates five runtime guards and two tool-using agents, and examines 8K and 32K contexts with harmful requests placed at different positions.

The results show that safety is compositional rather than a fixed property of an individual model: context length and prompt position can affect agents differently, and low-resource languages exhibit higher downstream restricted-tool-selection risk. The work was accepted at the NeurIPS 2026 Long-Context Foundation Models (LCFM) workshop.
