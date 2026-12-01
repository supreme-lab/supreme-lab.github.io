---
title: Agentic AI
short: Agentic AI
question: What happens when language models plan, call tools, remember and delegate, and how do we keep them safe while they do it?
order: 1
color: violet
icon: agent
interests:
  - Security of tool-using and multi-agent LLM systems
  - Trust boundaries across planning, memory, retrieval and delegation
  - Guard models and guardrails that survive fine-tuning
  - Jailbreak formulation and graded, beyond-binary safety evaluation
  - Memory poisoning and failure attribution in agent pipelines
  - Vetting third-party agent skills before they run
  - Multilingual, long-context safety for agents
  - Agentic physical AI for energy and reactor control
applications:
  - Red-teaming deep-research and enterprise agents
  - LLM-as-judge benchmarks for agent skill ecosystems
  - Conversational agents that engage and disrupt scammers
  - Domain foundation models that act within verified physical limits
---

Language models no longer just answer questions. They plan multi-step tasks, call tools with real permissions, keep memories, read untrusted documents and hand work to other agents. Each of those steps is a new place where a system can be pushed somewhere it should not go, often without breaking any single rule.

Our agentic AI work maps those trust boundaries and measures how they fail. **Agent-Fence** catalogues fourteen classes of security break across planning, memory, retrieval, tool use and delegation, and shows that the same base model fails at very different rates depending on the agent architecture around it. **HALLPERM** shows that a tool call can be perfectly schema-compliant and still carry unsafe intent. **Semantic Intent Fragmentation** shows how harmless-looking subtasks can compose into a plan no filter would allow, and **The Misattribution Gap** shows how memory poisoning can masquerade as ordinary model failure.

On the defensive side we study why guard models lose their refusal behavior after ordinary fine-tuning and how to restore it, build benchmarks such as **SkillVetBench** for vetting open-source agent skills, and evaluate guardrails across languages and very long contexts. With collaborators we also build agentic *physical* AI: a domain foundation model for nuclear reactor control, published in npj Artificial Intelligence.
