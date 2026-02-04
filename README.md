# MALRE: Multi-Agent Logical Reasoning Ecosystem
## Intent-Centric Cyber Defense Evaluation Framework

MALRE is a research-grade, logic-first cyber defense system that utilizes autonomous agents and formal logic to infer attacker intent from the UNSW-NB15 dataset. It explicitly avoids black-box machine learning in favor of 100% explainable symbolic reasoning.

### 🚀 Quick Start

#### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 2. Run the Complete Research Lifecycle
This sequences Calibration, Validation, and the Visual Evaluation:
```bash
python run.py all
```

#### 3. Individual Commands
- **Evaluate (Visual Interface)**: `python run.py simulate`
- **Validate (Logical Accuracy)**: `python run.py validate`
- **Calibrate (Statistical Thresholds)**: `python run.py calibrate`

### 🎮 Visual Evaluation Controls (Pygame)
- **SPACE**: Pause / Resume the simulation.
- **PLUS/EQUALS (+/=)**: Increase simulation speed.
- **MINUS (-)**: Decrease simulation speed.
- **ESC**: Exit the framework.

### 🧠 Core Logical Framework
MALRE implements a multi-modal logic engine:
1. **Predicate Logic**: Maps raw network features to semantic threat abstractions (e.g., `PortScan`).
2. **Epistemic Logic**: Manages distributed knowledge across the agent swarm (`TrafficAgent`, `AuthAgent`, `SystemAgent`).
3. **Temporal Logic**: Identifies multi-stage attack progressions (e.g., Reconnaissance followed by Privilege Abuse).
4. **Deontic Logic**: Selects normative security actions based on inferred obligations (e.g., `ALERT_ADMIN`).

### 🧬 Swarm Intelligence & Robotics Principles
The system architecture is inspired by swarm robotics:
- **Partial Observability**: Agents act as decentralized sensors with local views.
- **Stigmergic Coordination**: Agents communicate through symbolic facts processed by a central Logic Hub.
- **Emergent Intent**: Attacker intent is an emergent property inferred from the collective observations of the swarm.

### 📂 Project Structure
- `src/agents/`: Definitions for Observation, Reasoning, and Visual Agents.
- `src/logic/`: The core Formal Logic Engine.
- `src/utils/`: Data loading and framework orchestration.
- `RESEARCH_DOCUMENTATION.md`: Academic abstract and methodology.
- `RESULTS.md`: Detailed performance metrics and calibration data.

### 🛡️ Safety & Ethics
This system is strictly for research and defense. It operates entirely offline on static datasets and does not interact with live networks or systems.
