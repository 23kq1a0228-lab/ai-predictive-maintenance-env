from env.maintenance_env import MaintenanceEnv

class HardTask(MaintenanceEnv):

    async def reset(self):
        # looks normal but risky trend
        self.temperature = 80
        self.vibration = 0.6
        self.pressure = 60
        self.done = False

        self.prev_temp = 75
        self.prev_vibration = 0.4

        return {
            "observation": {
                "temperature": self.temperature,
                "vibration": self.vibration,
                "pressure": self.pressure,
                "health": "normal"
            },
            "reward": 0.0,
            "done": False
        }
