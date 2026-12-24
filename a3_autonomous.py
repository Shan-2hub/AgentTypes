from env import World, SCENARIOS
from planning import plan

def run(seed=1, max_replans=3):
    world = World(SCENARIOS[seed])
    replans = 0
    while not world.done and replans <= max_replans:
        actions = plan(world)
        failed = False
        for action in actions:
            if world.done:
                break
            result = world.step(action)
            if result.get("error"):
                failed = True
                break
        if not failed:
            break
        replans += 1
    return {"ok": world.done, "steps": world.steps, "replans": replans}

if __name__ == "__main__":
    print(run())
