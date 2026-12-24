from dataclasses import dataclass, field
import random

@dataclass
class Scenario:
    seed: int
    key_pos: tuple = (1, 4)
    door_pos: tuple = (3, 3)
    parcel_pos: tuple = (4, 0)
    goal: tuple = (4, 4)
    energy: int = 30
    fault_rate: float = 0.0
    fault_after: int = 5

SCENARIOS = {
    1: Scenario(1, door_pos=(4, 2)),
    2: Scenario(2, key_pos=(0, 3), door_pos=(4, 2), energy=25, fault_rate=.15),
    3: Scenario(3, key_pos=(4, 1), door_pos=(4, 2), parcel_pos=(0, 4), energy=24, fault_rate=.30),
}

@dataclass
class World:
    scenario: Scenario
    agent: tuple = field(init=False)
    energy: int = field(init=False)
    keys: set = field(default_factory=set)
    items: dict = field(init=False)
    doors: dict = field(init=False)
    goal_tile: tuple = field(init=False)
    step: int = 0
    carrying: str | None = None
    fault_events: list = field(default_factory=list)
    look_calls: int = 0
    goal_change_after: int | None = None
    changed_goal: tuple | None = None

    def __post_init__(self):
        self.agent = (0, 0)
        self.energy = self.scenario.energy
        self.items = {self.scenario.key_pos: "red_key", self.scenario.parcel_pos: "parcel"}
        self.doors = {self.scenario.door_pos: "red"}
        self.goal_tile = self.scenario.goal

    def look(self):
        s = self.scenario
        self.look_calls += 1
        if self.step > s.fault_after and s.fault_rate and random.Random(s.seed * 1009 + self.step * 31 + self.look_calls).random() < s.fault_rate:
            e = {"step": self.step, "tool": "look", "error": "sensor error"}
            self.fault_events.append(e)
            return "ERROR: sensor error"
        return str(self.state())

    def state(self):
        return {"agent": self.agent, "energy": self.energy, "keys": sorted(self.keys), "carrying": self.carrying,
                "items": dict(self.items), "doors": dict(self.doors), "goal": self.goal_tile, "step": self.step}

    def act(self, a, arg=""):
        self.step += 1
        self.energy -= 1
        if self.goal_change_after is not None and self.step == self.goal_change_after and self.changed_goal is not None:
            self.goal_tile = self.changed_goal
        if self.energy < 0:
            return "out of energy"
        if a == "move":
            d = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}.get(arg)
            if not d:
                return "bad direction"
            p = (self.agent[0] + d[0], self.agent[1] + d[1])
            if not all(0 <= v < 5 for v in p):
                return "wall"
            if p in self.doors and "red_key" not in self.keys:
                return "locked: needs red_key"
            self.agent = p
            return f"at {p}"
        if a == "pick":
            item = self.items.pop(self.agent, None)
            if not item:
                return "nothing here"
            if item.endswith("_key"):
                self.keys.add(item)
            else:
                self.carrying = item
            return f"picked {item}"
        if a == "drop" and self.agent == self.goal_tile and self.carrying:
            self.carrying = None
            return "DELIVERED"
        return "cannot drop here" if a == "drop" else "unknown action"
