def grade_hard(action: str, observation: dict):
    temp = observation["temperature"]
    vib = observation["vibration"]

    # predictive condition
    if temp > 75 and vib > 0.5:
        if action == "schedule_maintenance":
            return 1.0
        elif action == "reduce_load":
            return 0.6
        else:
            return 0.0
    else:
        return 0.2
