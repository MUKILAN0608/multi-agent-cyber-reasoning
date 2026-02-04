from src.agents.observation_agents import TrafficAgent, AuthAgent, SystemAgent
from src.agents.reasoning_and_explanation import ReasoningAgent, ExplanationAgent
from src.agents.gui_agent import GUIAgent
from src.agents.pygame_gui import PygameGUIAgent

class MALREOrchestrator:
    def __init__(self, use_gui="terminal"):
        # Initialize specialized sensors
        self.traffic_agent = TrafficAgent()
        self.auth_agent = AuthAgent()
        self.system_agent = SystemAgent()

        # Initialize reasoning and explanation agents
        self.reasoning_agent = ReasoningAgent()
        self.explanation_agent = ExplanationAgent()

        # Initialize GUI Agents
        self.gui_mode = use_gui
        self.terminal_gui = GUIAgent() if use_gui == "terminal" else None
        self.pygame_gui = PygameGUIAgent() if use_gui == "pygame" else None

        # Agent list for iteration
        self.observation_agents = [self.traffic_agent, self.auth_agent, self.system_agent]
        self.event_count = 0

    def process_event(self, event):
        """
        Orchestrate the multi-agent reasoning flow for a single event.
        """
        self.event_count += 1

        # Handle Pygame events (keep window responsive)
        if self.pygame_gui:
            self.pygame_gui.handle_events()

        # 1. Each agent observes the event independently (Partial Observability)
        for agent in self.observation_agents:
            facts = agent.observe(event)
            if facts:
                # 2. Agents pass symbolic facts to the reasoning agent via controller
                self.reasoning_agent.update_knowledge(agent.name, facts)

        # 3. Perform reasoning
        inference_result = self.reasoning_agent.reason()

        # 4. Generate human-readable explanation
        agent_knowledge = self.reasoning_agent.engine.agent_knowledge
        report = self.explanation_agent.generate_report(inference_result, agent_knowledge=agent_knowledge)

        # 5. Update Visualizations
        if self.gui_mode == "terminal":
            self.terminal_gui.display_evaluation_state(self.event_count, inference_result)
        elif self.gui_mode == "pygame":
            self.pygame_gui.update_state(self.event_count, inference_result, agent_knowledge)
            self.pygame_gui.render()

        return inference_result, report

    def reset_reasoner(self):
        self.reasoning_agent.clear_session()
