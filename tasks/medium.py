from env.maintenance_env import MaintenanceEnv

class MediumTask(MaintenanceEnv):

    async def reset(self):
        # moderate condition
        self.temperature = 90
        self.vibration = 0.8
        self.pressure = 70
        self.done = False

        return {
            "observation": {
                "temperature": self.temperature,
                "vibration": self.vibration,
                "pressure": self.pressure,
                "health": "warning"
            },
            "reward": 0.0,
            "done": False
        }
