from fastapi import FastAPI
from env.maintenance_env import MaintenanceEnv
from env.models import MaintenanceAction

app = FastAPI()

env = MaintenanceEnv()

@app.get("/")
def home():
    return {"status": "running"}

@app.get("/reset")
async def reset():
    result = await env.reset()
    return result

@app.get("/step")
async def step(action: str):
    result = await env.step(MaintenanceAction(action=action))
    return result

@app.get("/state")
async def state():
    # Get current observation
    obs = env._get_obs()
    return {"state": obs.__dict__}
