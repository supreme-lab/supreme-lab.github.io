---
title: Federated Learning (Cross-Cutting Method)
short: Federated learning
question: How can hospitals, phones and factories train one model together without ever pooling their data?
order: 3
color: fuchsia
icon: federated
interests:
  - Self-regulated clustered federated learning (SCALE, SAFARI)
  - Hierarchical and decentralized aggregation
  - Communication-efficient training with swarm optimization and distillation
  - Personalization for clients with very different data
  - LLM-guided federated graph learning
  - Federated large language models for social platforms
  - Intrusion attacks on and defenses for federated systems
  - Differentially private federated learning for health care
applications:
  - Diabetic retinopathy screening across hospitals
  - Contraband detection in airport baggage X-rays without sharing scans
  - On-device scam detection that never uploads conversations
  - Adaptive robots for nuclear power plant monitoring
---

Federated learning trains a shared model by sending the model to the data instead of the data to the model. It is how institutions that are not allowed to share records, such as hospitals, airports and phone owners, can still learn from one another. It is also a distributed system with real costs: clients have very different data, limited bandwidth and, sometimes, bad intentions.

The SUPREME Lab has worked on federated learning since its first projects at Southern Illinois University. **SCALE** and **SAFARI** let clients organize themselves into clusters in homogeneous and heterogeneous settings, cutting communication by up to an order of magnitude, and our hierarchical design with self-regulated decentralized clustering pushes the same idea further. We make training cheaper with particle swarm optimization and knowledge distillation, and personalize it with variational Gaussian mixture manifolds and LLM-guided Dynamic-UMAP for graph data.

Newer work brings language models into the loop: **SocFedGPT** and **FLASH** filter content and answer queries on social networks without centralizing user data, **SCAN** is a federated healthcare chatbot, and **AI-in-the-Loop** (PoPETs 2026) detects scams on the device. We also study the threat side, as in **FLID**, an intrusion attack and defense for federated connected autonomous vehicles.
