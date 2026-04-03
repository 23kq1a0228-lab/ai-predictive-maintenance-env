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
    return {
        "observation": result.get("observation"),
        "reward": result.get("reward"),
        "done": result.get("done"),
        "score": result.get("score"),
        "logs": result.get("logs", [])
    }

@app.get("/step")
async def step(action: str):
    result = await env.step(MaintenanceAction(action=action))
    return {
        "observation": result.get("observation"),
        "reward": result.get("reward"),
        "done": result.get("done"),
        "score": result.get("score"),
        "logs": result.get("logs", [])
    }

@app.get("/state")
def get_state():
    try:
        return {
            "state": env._get_obs(),
            "score": env.score,
            "logs": env.get_logs()
        }
    except Exception as e:
        return {"error": str(e)}


@app.get("/inference")
def inference():
    # A simple endpoint to run the inference script flow and return results in OpenAPI docs
    from inference import run_inference

    try:
        result = run_inference(steps=5, delay=0.05)
        return {"status": "success", "result": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}
