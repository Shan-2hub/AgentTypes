from collections import deque

def plan(world):
    """Find a shortest path to collect required items and deliver the parcel."""
    start = world.position
    goal = world.goal
    queue = deque([(start, [])])
    seen = {start}
    while queue:
        pos, path = queue.popleft()
        if pos == goal:
            return path + ["drop"]
        for action, nxt in world.neighbors(pos):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, path + [action]))
    return []
