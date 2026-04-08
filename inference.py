import os
import random
import requests
import time

API_BASE_URL = os.getenv("API_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME")
HF_TOKEN = os.getenv("HF_TOKEN")


def choose_action(obs):
    temp = obs.get("temperature", 0.0)
    vib = obs.get("vibration", 0.0)
    pressure = obs.get("pressure", 0.0)

    if temp > 90 or vib > 0.5:
        return "shutdown"
    elif temp > 75 or vib > 0.3:
        return "cooling"
    else:
        return "monitor"


def predict_anomaly(history):
    if len(history) < 3:
        return False
    temps = [h.get("temperature", 0.0) for h in history[-3:]]
    return temps[0] < temps[1] < temps[2]


def run_inference(steps=5, delay=0.5):
    logs = []

    def log(message):
        print(message)
        logs.append(message)

    log("[START] Running inference...")

    try:
        reset_resp = requests.get(f"{API_BASE_URL}/reset", timeout=10)
        reset_resp.raise_for_status()
        reset = reset_resp.json()
    except Exception as e:
        raise RuntimeError(f"Failed to reset env at {API_BASE_URL}/reset: {e}")

    obs = reset.get("observation", {})
    history = [obs]
    total_reward = 0.0

    done = False
    for step in range(steps):
        action = choose_action(obs)

        if predict_anomaly(history):
            action = "cooling"

        if random.random() < 0.1:
            action = "monitor"

        try:
            step_resp = requests.get(
                f"{API_BASE_URL}/step",
                params={"action": action},
                timeout=10
            )
            step_resp.raise_for_status()
            response = step_resp.json()
        except Exception as e:
            raise RuntimeError(f"Failed step action to {API_BASE_URL}/step: {e}")

        obs = response.get("observation", {})
        reward = response.get("reward", 0.0)
        done = response.get("done", False)

        history.append(obs)
        total_reward += reward

        log(f"[STEP] step={step}, action={action}, reward={reward}, health={obs.get('health')} reason=rule_based_decision")

        if done:
            break

        time.sleep(delay)

    score = max(0, min(1, (total_reward + 5) / 10))
    log(f"[END] Final Score: {score}")

    return {
        "steps": len(history) - 1,
        "total_reward": total_reward,
        "score": score,
        "done": done,
        "history": history,
        "logs": logs
    }


if __name__ == "__main__":
    run_inference()
