from src.logic.logic_engine import LogicEngine

class ReasoningAgent:
    def __init__(self):
        self.name = "ReasoningAgent"
        self.engine = LogicEngine()

    def update_knowledge(self, agent_name, facts):
        """Receive distributed facts from observation agents."""
        self.engine.update_knowledge(agent_name, facts)

    def reason(self):
        """Perform formal logical inference on gathered knowledge."""
        return self.engine.infer_intent()

    def clear_session(self):
        self.engine.clear()

class ExplanationAgent:
    def __init__(self):
        self.name = "ExplanationAgent"

    def generate_report(self, inference_result, agent_knowledge=None):
        """Transform symbolic reasoning into human-readable attack narratives with strict format."""
        intent = inference_result['intent']
        action = inference_result['action']
        trace = inference_result['trace']

        report = []
        # STRICT CONSOLE OUTPUT FORMAT
        report.append("Console Output")
        report.append(f"Intrusion Inferred: {'TRUE' if intent != 'Normal Activity' else 'FALSE'}")
        report.append(f"Attack Intent: {intent}")
        report.append(f"Recommended Action: {action}")
        report.append("")

        report.append("Explainable Trace")
        # Explicit agent-to-behavior mapping using strict names
        if agent_knowledge:
            for agent_name, agent_facts in agent_knowledge.items():
                if agent_facts:
                    report.append(f"{agent_name} detected {', '.join(agent_facts)}")

        if intent != "Normal Activity":
            report.append("Logical inference: attacker intent confirmed")
        else:
            report.append("Logical inference: activity identified as baseline")

        return "\n".join(report)
