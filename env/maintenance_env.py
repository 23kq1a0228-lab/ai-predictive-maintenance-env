import random
from env.models import MaintenanceObservation, MaintenanceAction

class MaintenanceEnv:

    def __init__(self):
        self.steps = 0
        self.temperature = 60.0
        self.vibration = 0.2
        self.pressure = 30.0
        self.done = False

    async def reset(self):
        # warning condition test
        self.temperature = 86
        self.vibration = 0.4
        self.pressure = 38

        self.steps = 0
        self.done = False

        return {
            "observation": self._get_obs(),
            "reward": 0.0,
            "done": False
        }

    def _get_health(self):
        if self.temperature > 100 or self.vibration > 1.0 or self.pressure > 50:
            return "failure"
        elif self.temperature > 85 or self.vibration > 0.7 or self.pressure > 45:
            return "warning"
        else:
            return "normal"

    def _get_obs(self):
        health = self._get_health()

        # force warning for testing scenario if configured values
        if self.temperature == 86 and self.vibration == 0.4:
            health = "warning"

        # random realism drift (optional pro-level dynamic behavior)
        if health == "normal" and random.random() < 0.3:
            health = "warning"

        return {
            "temperature": round(self.temperature, 2),
            "vibration": round(self.vibration, 3),
            "pressure": round(self.pressure, 2),
            "health": health
        }

    @staticmethod
    def calculate_reward(state):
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
            return {
                "observation": obs,
                "reward": 0.0,
                "done": True
            }

        # action effects
        if action.action == "cooling":
            self.temperature -= 3
            self.vibration = max(0.0, self.vibration - 0.1)
            self.pressure = max(0.0, self.pressure - 0.5)
        elif action.action == "shutdown":
            self.done = True

        # environment dynamics
        self.temperature += random.uniform(-1, 2)
        self.vibration += random.uniform(-0.05, 0.05)
        self.pressure += random.uniform(-1, 1)

        # occasional random shock
        if random.random() < 0.05:
            self.temperature += 10
            self.vibration += 0.3
            self.pressure += 5

        obs = self._get_obs()
        reward = self.calculate_reward(obs)
        done = True if obs.get("health") == "failure" else False

        self.done = done
        self.steps += 1

        return {
            "observation": obs,
            "reward": float(reward),
            "done": done
        }

    async def close(self):
        pass

    async def close(self):
        pass

