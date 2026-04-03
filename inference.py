import os
import random
import requests
import time

API_BASE_URL = os.getenv("API_BASE_URL", "https://nrdevelopers-ai-predictive-maintenance-env.hf.space")

print("[START] Running inference...")

reset = requests.get(f"{API_BASE_URL}/reset").json()
state = reset.get("observation", {})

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


obs = reset.get("observation", {})
history = [obs]
total_reward = 0.0

for step in range(5):
    action = choose_action(obs)
    if predict_anomaly(history):
        action = "cooling"

    if random.random() < 0.1:
        action = "monitor"

    response = requests.get(
        f"{API_BASE_URL}/step",
        params={"action": action}
    ).json()

    obs = response.get("observation", {})
    reward = response.get("reward", 0.0)
    done = response.get("done", False)

    history.append(obs)
    total_reward += reward

    print(f"[STEP] step={step}, action={action}, reward={reward}, health={obs.get('health')} reason=rule_based_decision")

    if done:
        break

    time.sleep(0.5)

score = max(0, min(1, (total_reward + 5) / 10))
print(f"[END] Final Score: {score}")