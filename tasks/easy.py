from env.maintenance_env import MaintenanceEnv

class EasyTask(MaintenanceEnv):

    async def reset(self):
        # obvious fault
        self.temperature = 110
        self.vibration = 1.2
        self.pressure = 85
        self.done = False

        return {
            "observation": {
                "temperature": self.temperature,
                "vibration": self.vibration,
                "pressure": self.pressure,
                "health": "fault"
            },
            "reward": 0.0,
            "done": False
        }
