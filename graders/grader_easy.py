def grade_easy(action: str, observation: dict):
    # correct action = shutdown
    if action == "shutdown":
        return 1.0
    elif action == "schedule_maintenance":
        return 0.5
    else:
        return 0.0
