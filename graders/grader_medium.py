def grade_medium(action: str, observation: dict):
    if action == "schedule_maintenance":
        return 1.0
    elif action == "reduce_load":
        return 0.5
    elif action == "shutdown":
        return 0.3
    else:
        return 0.0
