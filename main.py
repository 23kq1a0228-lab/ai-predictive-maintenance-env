import threading
import uvicorn
from ui.ui import build_ui

def run_api():
    uvicorn.run("server.app:app", host="127.0.0.1", port=8000, reload=False)

# Start FastAPI in background
api_thread = threading.Thread(target=run_api, daemon=True)
api_thread.start()

# Launch UI
app = build_ui()
app.launch(server_name="0.0.0.0", server_port=7860)