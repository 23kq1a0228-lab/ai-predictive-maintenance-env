import random
from env.models import MaintenanceObservation, MaintenanceAction

class MaintenanceEnv:
    def __init__(self):
        self.steps = 0
        self.temperature = 60.0
        self.vibration = 0.2
        self.pressure = 30.0
        self.done = False
        self.logs = []
        self.total_reward = 0.0
        self.score = 0.5

    async def reset(self):
        self.temperature = random.uniform(60, 75)
        self.vibration = random.uniform(0.2, 0.4)
        self.pressure = random.uniform(30, 40)

        self.steps = 0
        self.done = False
        self.total_reward = 0.0
        self.score = 0.5
        self.logs = ["[START] Running inference environment reset..."]

        obs = self._get_obs()
        self.logs.append(f"[STEP] action=reset, reward=0.0, health={obs.get('health')}")

        return {
            "observation": obs,
            "reward": 0.0,
            "done": False,
            "logs": self.logs.copy(),
            "score": self.score
        }

    def _get_health(self):
        if self.temperature > 100 or self.vibration > 1.0 or self.pressure > 50:
            return "failure"
        elif self.temperature > 85 or self.vibration > 0.7 or self.pressure > 45:
            return "warning"
        else:
            return "normal"

    def _get_obs(self):
        if self.done:
            return {
                "temperature": round(self.temperature, 2),
                "vibration": round(self.vibration, 3),
                "pressure": round(self.pressure, 2),
                "health": "failure"
            }

        health = self._get_health()

        # optional realism
        if health == "normal" and random.random() < 0.3:
            health = "warning"

        return {
            "temperature": round(self.temperature, 2),
            "vibration": round(self.vibration, 3),
            "pressure": round(self.pressure, 2),
            "health": health
        }

    def get_logs(self):
        return self.logs.copy()


    def calculate_reward(self, state):
        health = state.get("health")
        if health == "failure":
            return -1.0
        elif health == "warning":
            return 0.5
        else:
            return 1.0

    async def step(self, action: MaintenanceAction):
        if self.done:
            obs = self._get_obs()
            if not any("ignored_after_shutdown" in line for line in self.logs):
                self.logs.append("[STEP] action=ignored_after_shutdown, reward=0.0, health=failure")
                self.logs.append("[INFO] environment already shutdown; call reset before next run")
            return {
                "observation": obs,
                "reward": 0.0,
                "done": True,
                "logs": self.logs.copy(),
                "score": self.score
            }

        if action.action == "cooling":
            self.temperature -= 3
            self.vibration = max(0.0, self.vibration - 0.1)
            self.pressure = max(0.0, self.pressure - 0.5)
        elif action.action == "shutdown":
            self.done = True
            reward = -1.0
            self.total_reward += reward
            self.score = 0.0

            obs = self._get_obs()
            obs["health"] = "failure"

            self.logs.append(f"[STEP] action=shutdown, reward={reward}, health=failure")
            self.logs.append(f"[END] Final Score: {self.score}")

            return {
                "observation": obs,
                "reward": reward,
                "done": True,
                "logs": self.logs.copy(),
                "score": self.score
            }

        self.temperature += random.uniform(-1, 2)
        self.vibration += random.uniform(-0.05, 0.05)
        self.pressure += random.uniform(-1, 1)

        if random.random() < 0.05:
            self.temperature += 10
            self.vibration += 0.3
            self.pressure += 5

        obs = self._get_obs()
        reward = self.calculate_reward(obs)
        done = obs.get("health") == "failure"

        self.total_reward += reward
        self.score = max(0, min(1, (self.total_reward + 5) / 10))

        self.done = done
        self.steps += 1

        self.logs.append(f"[STEP] action={action.action}, reward={reward}, health={obs.get('health')}")
        if done:
            self.logs.append(f"[END] Final Score: {self.score}")

        return {
            "observation": obs,
            "reward": float(reward),
            "done": done,
            "logs": self.logs.copy(),
            "score": self.score
        }

    async def close(self):
        pass
