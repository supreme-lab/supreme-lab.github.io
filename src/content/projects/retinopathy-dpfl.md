---
title: Differentially private federated learning for diabetic retinopathy
summary: Cross-organization training of retinal-image classifiers with federated learning and differential privacy.
themes: [security-privacy, federated-learning, applied-ml]
publications: [hossain2023dpfl, hossain2023retinopathychapter]
order: 35
---

Deep learning can help diagnose diabetic retinopathy, but training it needs large sets of retinal images that privacy rules keep inside each organization. This project trains models collaboratively with federated learning and adds differential privacy to the shared updates. On a 35,120-image dataset, ResNet50 reached 83.05% accuracy without noise and 79.35% with differential privacy, and the method reduced communication overhead by 49% compared with standard federated learning. Published at IEEE ICAIC 2023.
