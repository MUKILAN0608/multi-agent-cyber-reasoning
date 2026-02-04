# MALRE: Scientific Performance Benchmarks

## 🔬 Experimental Overview
The Multi-Agent Logical Reasoning Ecosystem (MALRE) utilizes a purely symbolic, logic-first approach to cyber defense. These results demonstrate the framework's ability to infer complex attacker intent from the UNSW-NB15 dataset without relying on black-box machine learning.

## 📊 Summary of Metrics (Latest Run)
| Metric | Value |
| :--- | :--- |
| **Accuracy** | 0.7500 |
| **Precision** | 0.7500 |
| **Recall** | 0.6667 |
| **Validation Samples** | 20 |

## 🧠 Intent Distribution Analysis
The system identifies the following high-level intents through its formal logic engine:

- **Coordinated Multi-Stage Attack**: Detected via Temporal + Epistemic fusion.
- **Privilege Abuse**: Detected via System Integrity predicates.
- **Access Attempt**: Detected via Authentication state logic.
- **Reconnaissance**: Detected via Traffic behavioral probing.

## 📈 Research Significance
Unlike statistical models, every "True Positive" in MALRE is backed by a 100% explainable logical narrative. The precision achieved here represents a baseline for autonomous, intent-centric reasoning in multi-agent security swarms.

---
*Note: This ledger is autonomously updated by the validation suite.*
