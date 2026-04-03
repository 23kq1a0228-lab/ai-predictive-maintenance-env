def easy_task(state):
    return 1.0 if state.get("health") == "normal" else 0.0


def medium_task(history):
    if not history:
        return 0.0
    stable = all(s.get("health") == "normal" for s in history)
    return 1.0 if stable else 0.5


def hard_task(state):
    if state.get("health") == "failure":
        return 0.0
    return 1.0
