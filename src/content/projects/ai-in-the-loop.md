---
title: AI-in-the-Loop scam detection and scam-baiting
summary: A privacy-preserving system that detects scams during live conversations and keeps scammers engaged, with models updated through federated learning so raw messages never leave the device.
themes: [agentic-ai, security-privacy, social-network-analysis, federated-learning]
publications: [hossain2026aiintheloop]
links:
  - label: Project page
    url: https://supreme-lab.github.io/ai-in-the-loop/
order: 4
featured: true
---

## The problem

Scams increasingly unfold over long conversations rather than single messages, and the data needed to detect them (private chats) is exactly the data users should not have to hand over.

## Approach

AI-in-the-Loop pairs real-time scam detection with a language-model agent that can take over the conversation and keep the scammer engaged while avoiding disclosure of personal information. Models are improved with federated learning, so devices share model updates rather than conversations. In evaluation the system maintained engagement near 0.80 with PII leakage at or below 0.0085. The work appears in Proceedings on Privacy Enhancing Technologies (PoPETs) 2026.
