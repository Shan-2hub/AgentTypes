from env import World, SCENARIOS
from planning import plan

def run(seed=1):
    world = World(SCENARIOS[seed])
    actions = plan(world)
    for action in actions:
        if world.done:
            break
        world.step(action)
    return {"ok": world.done, "steps": world.steps}

if __name__ == "__main__":
    print(run())
