---
title: LAMDA, a longitudinal Android malware benchmark
summary: More than one million Android apps spanning 12 years and 1,380 malware families, built to measure how malware detectors degrade as threats drift.
themes: [security-privacy, applied-ml]
publications: [haque2026lamda]
links:
  - label: Benchmark and code
    url: https://iqsec-lab.github.io/LAMDA/
order: 5
---

Malware detectors are usually evaluated on data drawn from the same period they were trained on, which hides how quickly they fail once attackers change tactics. LAMDA arranges more than a million Android apps across twelve years so that models can be trained on the past and tested on the future. The benchmark shows how concept drift degrades standard detectors and supports systematic study of temporal robustness. It was developed with collaborators and published at ICLR 2026.
