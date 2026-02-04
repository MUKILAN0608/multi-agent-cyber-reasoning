from abc import ABC, abstractmethod
import json
import os

class BaseAgent(ABC):
    def __init__(self, name):
        self.name = name
        self.knowledge_base = []
        self.thresholds = self._load_thresholds()

    def _load_thresholds(self):
        config_path = "threshold_config.json"
        # Defaults based on initial calibration for UNSW-NB15
        defaults = {
            "sbytes": 18994,
            "spkts": 108,
            "ct_src_dport_ltm": 6,
            "ct_dst_sport_ltm": 2
        }
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    return json.load(f)
            except:
                return defaults
        return defaults

    @abstractmethod
    def observe(self, event):
        """Process an event and generate symbolic facts."""
        pass

class TrafficAgent(BaseAgent):
    def __init__(self):
        super().__init__("TrafficAgent")
        self.relevant_features = ['proto', 'service', 'spkts', 'dpkts', 'sbytes', 'dbytes']

    def observe(self, event):
        facts = []
        obs = {k: event[k] for k in self.relevant_features if k in event}

        # Mapping to specified logical inputs: PortScan, BruteForce, PrivilegeAbuse
        if obs.get('service') == 'dns' and obs.get('dpkts', 0) == 0:
            facts.append("PortScan")

        # High volume/pkts often associated with probing/DoS in this dataset
        if obs.get('spkts', 0) > self.thresholds.get('spkts', 108):
            facts.append("PortScan")

        return facts

class AuthAgent(BaseAgent):
    def __init__(self):
        super().__init__("AuthAgent")
        self.relevant_features = ['is_ftp_login', 'service', 'state']

    def observe(self, event):
        facts = []
        obs = {k: event[k] for k in self.relevant_features if k in event}

        # Mapping to specified logical inputs
        if obs.get('is_ftp_login') == 1 or (obs.get('service') == 'ssh' and obs.get('state') == 'REQ'):
            facts.append("BruteForce")

        return facts

class SystemAgent(BaseAgent):
    def __init__(self):
        super().__init__("SystemAgent")
        self.relevant_features = ['ct_src_dport_ltm', 'ct_dst_sport_ltm', 'state']

    def observe(self, event):
        facts = []
        obs = {k: event[k] for k in self.relevant_features if k in event}

        # Mapping to specified logical inputs
        if obs.get('ct_src_dport_ltm', 0) > self.thresholds.get('ct_src_dport_ltm', 6):
            facts.append("PortScan")

        if obs.get('ct_dst_sport_ltm', 0) > self.thresholds.get('ct_dst_sport_ltm', 2):
            facts.append("PrivilegeAbuse")

        if obs.get('state') == 'INT':
            facts.append("PrivilegeAbuse")

        return facts
