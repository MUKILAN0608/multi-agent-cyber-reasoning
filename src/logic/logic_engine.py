import datetime

class LogicEngine:
    def __init__(self):
        self.facts = set()
        self.history = [] # For temporal logic
        self.agent_knowledge = {} # For epistemic logic: {agent_name: set(facts)}

    def update_knowledge(self, agent_name, new_facts):
        """Epistemic Logic: Track what each agent knows."""
        if agent_name not in self.agent_knowledge:
            self.agent_knowledge[agent_name] = set()

        self.agent_knowledge[agent_name].update(new_facts)
        self.facts.update(new_facts)

        # Log for temporal reasoning
        if new_facts:
            self.history.append({
                'timestamp': datetime.datetime.now(),
                'agent': agent_name,
                'facts': list(new_facts)
            })

    def infer_intent(self):
        """
        Reasoning using multiple logic types:
        - Predicate: Pattern matching
        - Epistemic: Who knows what?
        - Temporal: Sequence of events
        - Deontic: What should be done?
        """
        inference_trace = []
        intent = "Normal Activity"
        action = "MONITOR"

        # 1. Predicate Logic: Basic Threat Abstraction
        has_recon = any("PortScan" in f for f in self.facts)
        has_access = any("BruteForce" in f for f in self.facts)
        has_exploit = any("PrivilegeAbuse" in f for f in self.facts)
        has_anomaly = any("DoSAttempt" in f or "DataExfiltration" in f for f in self.facts)

        # 2. Epistemic Logic: Distributed Knowledge Check
        # Does the system know something that individual agents only saw parts of?
        knowledge_overlap = len(self.agent_knowledge) >= 2

        # 3. Temporal Logic: Multi-stage Attack Progression
        # Recon followed by Access Attempt or Exploit?
        ordered_facts = [f for h in self.history for f in h['facts']]
        is_sequential_attack = False
        recon_idx = -1
        for i, f in enumerate(ordered_facts):
            if "PortScan" in f:
                recon_idx = i
            if recon_idx != -1 and i > recon_idx:
                if "BruteForce" in f or "PrivilegeAbuse" in f:
                    is_sequential_attack = True
                    break

        # Intent Determination
        if is_sequential_attack and knowledge_overlap:
            intent = "Coordinated Multi-Stage Attack"
            inference_trace.append("Temporal Logic: Multi-stage attack progression identified across agents.")
        elif has_exploit:
            intent = "Privilege Abuse"
            inference_trace.append("Predicate Logic: Privilege abuse behavior confirmed.")
        elif has_access:
            intent = "Access Attempt"
            inference_trace.append("Predicate Logic: Unauthorized access signatures detected.")
        elif has_recon:
            intent = "Reconnaissance"
            inference_trace.append("Predicate Logic: Strategic network reconnaissance detected.")
        elif has_anomaly:
            intent = "Anomaly-Based Probing"
            inference_trace.append("Predicate Logic: Statistical traffic anomalies identified.")

        # 4. Deontic Logic: Safety-Aware Response (Obligation/Permission)
        if intent == "Coordinated Multi-Stage Attack":
            action = "ALERT_ADMIN"
            inference_trace.append("Deontic Logic: Critical threat OBLIGATES administrator alert.")
        elif intent in ["Privilege Abuse", "Access Attempt"]:
            action = "ALERT_ADMIN"
            inference_trace.append("Deontic Logic: Policy violation PERMITS source restriction.")
        elif intent != "Normal Activity":
            action = "LOG_ACTIVITY"
            inference_trace.append("Deontic Logic: Suspicious activity OBLIGATES forensic logging.")

        return {
            "intent": intent,
            "action": action,
            "trace": inference_trace,
            "facts_evaluated": list(self.facts)
        }

    def clear(self):
        self.facts = set()
        self.history = []
        self.agent_knowledge = {}
