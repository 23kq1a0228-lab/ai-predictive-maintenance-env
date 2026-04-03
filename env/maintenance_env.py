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
        self.temperature = random.uniform(60, 75)
        self.vibration = random.uniform(0.2, 0.4)
        self.pressure = random.uniform(30, 40)

        self.steps = 0
        self.done = False

        return {
            "observation": self._get_obs(),
            "reward": 0.0,
            "done": False
        }

    def _get_health(self):
        if self.temperature > 100 or self.vibration > 1.0:
            return "fault"
        elif self.temperature > 85 or self.vibration > 0.7:
            return "warning"
        else:
            return "normal"

    def _get_obs(self):
        return MaintenanceObservation(
            temperature=self.temperature,
            vibration=self.vibration,
            pressure=self.pressure,
            health=self._get_health()
        )

    async def step(self, action: MaintenanceAction):

        if self.done:
            return {
                "observation": self._get_obs(),
                "reward": 0.0,
                "done": True
            }

        action = action.action

        # 🔥 1. TREND-BASED SIMULATION (machine aging)
        self.temperature += random.uniform(0, 2)
        self.vibration += random.uniform(0, 0.05)
        self.pressure += random.uniform(-1, 1)

        # 🔥 2. RANDOM FAILURE EVENT
        if random.random() < 0.05:
            self.temperature += 20
            self.vibration += 0.5

        health = self._get_health()

        # 🔥 3. SMART REWARD FUNCTION
        if action == "shutdown" and health == "fault":
            reward = 1.0
            self.done = True

        elif action == "schedule_maintenance" and health == "warning":
            reward = 0.8

        elif action == "reduce_load" and health == "warning":
            reward = 0.5

        elif action == "shutdown" and health == "normal":
            reward = -0.5  # bad decision

        else:
            reward = 0.1  # small reward

        # 🔥 4. COST MODEL (real-world economics)
        cost = 0
        if action == "shutdown":
            cost -= 50
        elif action == "schedule_maintenance":
            cost -= 20
        elif health == "fault":
            cost -= 100

        reward += cost / 100  # normalize cost

        # 🔥 5. MULTI-STEP EPISODE
        self.steps += 1
        if self.steps >= 10:
            self.done = True

        return {
            "observation": self._get_obs(),
            "reward": round(reward, 2),
            "done": self.done
        }

    async def close(self):
        pass

