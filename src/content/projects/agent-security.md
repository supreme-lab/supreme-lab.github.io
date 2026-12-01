---
title: Security of LLM agents and multi-agent pipelines
summary: Measuring where tool-using and multi-agent LLM systems break, from privilege escalation in tool calls to attacks that hide in benign subtasks, and building checks that catch them.
themes: [agentic-ai, security-privacy]
publications: [puppala2026agentfence, alam2026hallperm, hossain2026safetygeometry, ahad2026sif, alam2026guardrails, ahad2026misattribution, ahad2026influence, hossain2026artofjailbreak, hossain2026skillvetbench, hossain2026skillecosystems]
order: 3
featured: true
---

## The problem

Safety evaluations for language models mostly look at single prompts and single responses. Deployed agents do much more: they plan, call tools with real permissions, store memories, retrieve untrusted content and hand work to other agents. Failures in these settings often do not look like failures at the level of any single message.

## What we have found

- **Architecture matters as much as the model.** With the base model held fixed, security-break rates range from 0.29 to 0.51 across eight deep-research agent architectures (Agent-Fence).
- **Valid is not the same as safe.** In 768 evaluations, explicit schema violations appeared in 0.78% of tool calls, while unsafe semantic intent appeared in 65.95% (HALLPERM).
- **Attacks can be compositional.** Individually benign subtasks combined into policy-violating plans in 71% of 14 enterprise scenarios, while every subtask passed safety filters. Checking the plan as a whole caught all observed attacks with no false positives (Semantic Intent Fragmentation).
- **Guardrails are fragile.** Ordinary domain fine-tuning took a guard model's refusal rate from 85% to 0%; the proposed regularizer restored 75% refusal.

Ongoing work extends this to memory poisoning, multilingual long-context safety, jailbreak evaluation beyond pass/fail scoring, and vetting third-party agent skills.
