import pygame
import sys
import random
import math

class DataPulse:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.progress = random.random()
        self.speed = 0.005 + random.random() * 0.005

    def update(self):
        self.progress += self.speed
        if self.progress > 1.0:
            self.progress = 0.0
            return True
        return False

    def get_pos(self):
        return (
            self.start[0] + (self.end[0] - self.start[0]) * self.progress,
            self.start[1] + (self.end[1] - self.start[1]) * self.progress
        )

class SwarmNode:
    def __init__(self, name, base_pos, color, hub_pos):
        self.name = name
        self.base_pos = base_pos
        self.pos = list(base_pos)
        self.color = color
        self.offset = random.random() * math.pi * 2
        self.target_color = color
        self.current_color = list(color)
        self.pulses = [DataPulse(self.pos, hub_pos) for _ in range(2)]

    def update(self, hub_pos):
        # Organic swarm hovering motion
        self.offset += 0.04
        self.pos[0] = self.base_pos[0] + math.sin(self.offset) * 5
        self.pos[1] = self.base_pos[1] + math.cos(self.offset * 0.8) * 5
        for p in self.pulses:
            p.start = self.pos
            p.end = hub_pos
            p.update()
        for i in range(3):
            self.current_color[i] += (self.target_color[i] - self.current_color[i]) * 0.1

class PygameGUIAgent:
    def __init__(self, width=800, height=600):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("MALRE | Multi-Agent Logical Reasoning Ecosystem")
        self.clock = pygame.time.Clock()

        # Scientific Typography
        self.font_tiny = pygame.font.SysFont("Consolas", 10)
        self.font_small = pygame.font.SysFont("Consolas", 12)
        self.font_mid = pygame.font.SysFont("Consolas", 14, bold=True)
        self.font_large = pygame.font.SysFont("Consolas", 20, bold=True)

        # Scientific Palette
        self.clr_bg = (5, 5, 10)
        self.clr_panel = (15, 15, 25)
        self.clr_term = (2, 2, 5)
        self.clr_border = (40, 50, 70)
        self.clr_accent = (0, 140, 255)
        self.clr_hub = (255, 180, 0)
        self.clr_text = (200, 210, 220)
        self.clr_alert = (255, 50, 50)
        self.clr_safe = (50, 255, 100)

        # State
        self.hub_pos = (width // 2, height // 2 - 60)
        self.hub_radius = 35
        self.hub_target_radius = 35
        self.pulse_val = 0.0
        self.rotation_angle = 0.0

        # Optimized Layout (Triangle Swarm)
        # Agents are placed far from hub to allow fact visibility
        self.nodes = {
            "TrafficAgent": SwarmNode("TRAFFIC_AGENT", (180, 240), self.clr_accent, self.hub_pos),
            "AuthAgent": SwarmNode("AUTH_AGENT", (620, 240), self.clr_accent, self.hub_pos),
            "SystemAgent": SwarmNode("SYSTEM_AGENT", (400, 100), self.clr_accent, self.hub_pos)
        }

        self.active_facts = []
        self.last_inference = {"intent": "Normal Activity", "action": "MONITOR", "trace": []}
        self.event_count = 0
        self.knowledge = {}
        self.is_paused = False
        self.sim_speed_multiplier = 1.0

    def update_state(self, event_count, inference_result, agent_knowledge):
        self.event_count = event_count
        self.last_inference = inference_result
        self.knowledge = agent_knowledge
        intent = inference_result["intent"]
        self.hub_target_radius = 48 if "Coordinated" in intent else 35
        node_color = self.clr_alert if "Normal" not in intent else self.clr_safe

        for name, facts in agent_knowledge.items():
            node_key = "TrafficAgent" if "Traffic" in name else "AuthAgent" if "Auth" in name else "SystemAgent"
            if facts and node_key in self.nodes:
                self.nodes[node_key].target_color = node_color
                for i, fact in enumerate(facts):
                    self.active_facts.append({
                        "agent": node_key,
                        "text": fact,
                        "progress": -0.2 * i,
                        "speed": 0.015 * self.sim_speed_multiplier,
                        "jitter": (random.randint(-30, 30), random.randint(-40, -20))
                    })
            elif node_key in self.nodes:
                self.nodes[node_key].target_color = self.clr_accent

    def draw_container(self, text, center_pos, color, font, bg_clr=(10,10,25)):
        txt_surf = font.render(text, True, (255, 255, 255))
        txt_rect = txt_surf.get_rect(center=center_pos)
        bg_rect = txt_rect.inflate(14, 8)
        pygame.draw.rect(self.screen, bg_clr, bg_rect, border_radius=4)
        pygame.draw.rect(self.screen, color, bg_rect, 1, border_radius=4)
        self.screen.blit(txt_surf, txt_rect)

    def wrap_text(self, text, rect, font, color):
        words = text.split(' ')
        lines = []
        current_line = []
        for word in words:
            test_line = ' '.join(current_line + [word])
            if font.size(test_line)[0] < rect.width:
                current_line.append(word)
            else:
                lines.append(' '.join(current_line))
                current_line = [word]
        lines.append(' '.join(current_line))

        y = rect.top
        for line in lines:
            if y + font.get_linesize() > rect.bottom: break
            surf = font.render(line, True, color)
            self.screen.blit(surf, (rect.left, y))
            y += font.get_linesize()

    def render(self):
        self.screen.fill(self.clr_bg)
        self.pulse_val += 0.05
        self.rotation_angle += 2.0

        # Backdrop Grid
        for i in range(0, self.width, 50): pygame.draw.line(self.screen, (15, 15, 20), (i, 0), (i, self.height))
        for i in range(0, self.height, 50): pygame.draw.line(self.screen, (15, 15, 20), (0, i), (self.width, i))

        # Header Frame
        pygame.draw.rect(self.screen, (20, 22, 35), (0, 0, self.width, 50))
        pygame.draw.line(self.screen, self.clr_accent, (0, 50), (self.width, 50), 2)
        self.screen.blit(self.font_large.render("MALRE | INTENT-CENTRIC EVALUATION FRAMEWORK", True, (255, 255, 255)), (25, 12))

        # Swarm Linkages
        for node in self.nodes.values():
            node.update(self.hub_pos)
            pygame.draw.line(self.screen, (30, 40, 60), node.pos, self.hub_pos, 1)
            p_alpha = int(40 + math.sin(self.pulse_val) * 20)
            for p in node.pulses:
                px, py = p.get_pos()
                pygame.draw.circle(self.screen, (0, 140, 255, p_alpha), (int(px), int(py)), 2)

        # Fact Prop (Polished)
        new_facts = []
        for f in self.active_facts:
            if not self.is_paused: f["progress"] += f["speed"]
            if f["progress"] < 1.0 and f["progress"] >= 0:
                # Interpolated path with jitter
                mid_x = self.nodes[f["agent"]].pos[0] + (self.hub_pos[0] - self.nodes[f["agent"]].pos[0]) * f["progress"]
                mid_y = self.nodes[f["agent"]].pos[1] + (self.hub_pos[1] - self.nodes[f["agent"]].pos[1]) * f["progress"]
                curve = math.sin(f["progress"] * math.pi)
                curr_x, curr_y = mid_x + f["jitter"][0] * curve, mid_y + f["jitter"][1] * curve
                pygame.draw.circle(self.screen, (255, 255, 255), (int(curr_x), int(curr_y)), 3)
                self.draw_container(f["text"], (int(curr_x), int(curr_y) - 25), self.clr_accent, self.font_tiny)
                new_facts.append(f)
        self.active_facts = new_facts

        # Logic Hub with Rotating Rings
        self.hub_radius += (self.hub_target_radius - self.hub_radius) * 0.1
        # Rotating Ring 1
        ring_surf = pygame.Surface((150, 150), pygame.SRCALPHA)
        pygame.draw.arc(ring_surf, self.clr_accent, (75-int(self.hub_radius+10), 75-int(self.hub_radius+10), int(self.hub_radius+10)*2, int(self.hub_radius+10)*2), 0, 3.14, 2)
        rotated_ring = pygame.transform.rotate(ring_surf, self.rotation_angle)
        self.screen.blit(rotated_ring, (self.hub_pos[0]-rotated_ring.get_width()//2, self.hub_pos[1]-rotated_ring.get_height()//2))

        hub_glow = pygame.Surface((150, 150), pygame.SRCALPHA)
        pygame.draw.circle(hub_glow, (*self.clr_hub, 40), (75, 75), int(self.hub_radius + 12))
        self.screen.blit(hub_glow, (self.hub_pos[0]-75, self.hub_pos[1]-75))
        pygame.draw.circle(self.screen, self.clr_hub, self.hub_pos, int(self.hub_radius))
        pygame.draw.circle(self.screen, (255, 255, 255), self.hub_pos, int(self.hub_radius), 2)
        h_txt = self.font_mid.render("LOGIC HUB", True, (0, 0, 0))
        self.screen.blit(h_txt, h_txt.get_rect(center=self.hub_pos))

        # Specialized Nodes
        for node in self.nodes.items():
            name, node_obj = node
            if node_obj.current_color != list(self.clr_accent):
                g_surf = pygame.Surface((100, 100), pygame.SRCALPHA)
                pygame.draw.circle(g_surf, (*node_obj.current_color, 45), (50, 50), 38)
                self.screen.blit(g_surf, (node_obj.pos[0]-50, node_obj.pos[1]-50))
            pygame.draw.circle(self.screen, node_obj.current_color, node_obj.pos, 25)
            pygame.draw.circle(self.screen, (255, 255, 255), node_obj.pos, 25, 2)
            # Standardized Agent Labels in Professional Containers
            label_y = node_obj.pos[1] + (45 if node_obj.pos[1] < 300 else -45)
            self.draw_container(node_obj.name, (node_obj.pos[0], label_y), self.clr_border, self.font_small, self.clr_panel)

        # Ultimate Modular Dashboard
        dash_y = self.height - 180
        pygame.draw.rect(self.screen, self.clr_panel, (20, dash_y, self.width - 40, 160), border_radius=12)
        pygame.draw.rect(self.screen, self.clr_border, (20, dash_y, self.width - 40, 160), 2, border_radius=12)

        # Bay 1: Intent Sub-Box
        intent_bay = pygame.Rect(35, dash_y + 15, self.width // 2 - 50, 60)
        pygame.draw.rect(self.screen, self.clr_term, intent_bay, border_radius=8)
        pygame.draw.rect(self.screen, (40, 50, 80), intent_bay, 1, border_radius=8)
        self.screen.blit(self.font_tiny.render("INFERRED ADVERSARY INTENT", True, (130, 140, 160)), (45, dash_y + 22))
        intent = self.last_inference["intent"].upper()
        self.screen.blit(self.font_mid.render(intent, True, (self.clr_alert if "NORMAL" not in intent else self.clr_safe)), (45, dash_y + 42))

        # Bay 2: Response Sub-Box
        resp_bay = pygame.Rect(35, dash_y + 85, self.width // 2 - 50, 60)
        pygame.draw.rect(self.screen, self.clr_term, resp_bay, border_radius=8)
        pygame.draw.rect(self.screen, (40, 50, 80), resp_bay, 1, border_radius=8)
        self.screen.blit(self.font_tiny.render("RECOMMENDED RESPONSE", True, (130, 140, 160)), (45, dash_y + 92))
        self.screen.blit(self.font_mid.render(self.last_inference["action"], True, self.clr_text), (45, dash_y + 112))

        # Bay 3: Narrative Terminal (Right Side with Wrapping)
        term_bay = pygame.Rect(self.width // 2, dash_y + 15, self.width // 2 - 35, 130)
        pygame.draw.rect(self.screen, (2, 2, 5), term_bay, border_radius=10)
        pygame.draw.rect(self.screen, (40, 50, 95), term_bay, 1, border_radius=10)
        self.screen.blit(self.font_small.render("EXPLAINABLE LOGIC TERMINAL", True, (0, 160, 255)), (self.width // 2 + 10, dash_y + 22))
        trace_str = " | ".join(self.last_inference.get("trace", []))
        if trace_str: self.wrap_text(trace_str, pygame.Rect(self.width // 2 + 15, dash_y + 48, self.width // 2 - 65, 85), self.font_tiny, (160, 170, 190))
        else: self.screen.blit(self.font_tiny.render("Monitoring system telemetry...", True, (80, 90, 110)), (self.width // 2 + 15, dash_y + 48))

        # Controls
        meta_txt = self.font_tiny.render(f"SEQ: #{self.event_count} | SPACE: Pause | +/-: Speed | ESC: Exit", True, (80, 90, 110))
        self.screen.blit(meta_txt, (35, self.height - 30))

        if self.is_paused:
            overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA); overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0)); p_txt = self.font_large.render("REASONING ENGINE PAUSED", True, (255, 255, 255))
            self.screen.blit(p_txt, p_txt.get_rect(center=(self.width // 2, self.height // 2)))

        pygame.display.flip()
        self.clock.tick(60)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE: self.is_paused = not self.is_paused
                if event.key == pygame.K_ESCAPE: pygame.quit(); sys.exit()
                if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS: self.sim_speed_multiplier = min(5.0, self.sim_speed_multiplier + 0.2)
                if event.key == pygame.K_MINUS: self.sim_speed_multiplier = max(0.1, self.sim_speed_multiplier - 0.2)
