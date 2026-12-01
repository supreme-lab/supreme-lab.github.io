---
title: Tracking emotional sentiment dynamics in social network comments
summary: Following how approval, toxicity, hate and threat evolve through comment threads over time, using transformer-based emotion models and thread-level aggregation.
themes: [social-network-analysis]
publications: [hossain2023monitoring, hossain2024visualicwsm, hossain2024visualsnam]
order: 30
---

Comment sections carry a real-time record of public sentiment, but individual comments say little on their own. This project scores each comment with transformer-based emotion models (BERT, later RoBERTa) and aggregates scores recursively up the thread, so that shifts in approval, toxicity, hate and threat can be followed over time and across topics. The first version appeared at ASONAM 2023; the extended visual approach appeared at ICWSM 2024 and in Social Network Analysis and Mining.
