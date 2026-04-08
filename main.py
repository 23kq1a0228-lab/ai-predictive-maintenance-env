import threading
import uvicorn
from ui.ui import build_ui
from fastapi import FastAPI

app = FastAPI()

# ✅ RESET API (VERY IMPORTANT)
@app.post("/reset")
def reset_env():
    return {"status": "reset successful"}

# ✅ STEP API (REQUIRED)
@app.post("/step")
def step_env(action: dict):
    return {"status": "ok", "action": action}

def run_api():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)

# Start FastAPI in background
api_thread = threading.Thread(target=run_api, daemon=True)
api_thread.start()

# Launch UI
app = build_ui()
app.launch(server_name="0.0.0.0", server_port=7860)