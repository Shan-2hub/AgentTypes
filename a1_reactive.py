from env import World, SCENARIOS

def run(seed=1):
    world = World(SCENARIOS[seed])
    steps = 0
    while not world.done and steps < 100:
        percept = world.observe()
        action = "move right" if percept.get("x", 0) < 4 else "move down"
        world.step(action)
        steps += 1
    return {"ok": world.done, "steps": steps}

if __name__ == "__main__":
    print(run())
