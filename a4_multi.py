from env import World, SCENARIOS
from planning import plan

class MessageBus:
    def __init__(self):
        self.messages = []
    def send(self, sender, receiver, content):
        self.messages.append({"from": sender, "to": receiver, "content": content})

def run(seed=1):
    world = World(SCENARIOS[seed])
    bus = MessageBus()
    bus.send("Scout", "Planner", world.observe())
    actions = plan(world)
    bus.send("Planner", "Actor", actions)
    for action in actions:
        if world.done:
            break
        world.step(action)
    return {"ok": world.done, "steps": world.steps, "messages": bus.messages}

if __name__ == "__main__":
    print(run())
