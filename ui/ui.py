import gradio as gr
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def call_reset():
    try:
        res = requests.get(f"{BASE_URL}/reset")
        return res.json()
    except Exception as e:
        return {"error": str(e)}

def call_step(action):
    try:
        res = requests.get(f"{BASE_URL}/step", params={"action": action})
        return res.json()
    except Exception as e:
        return {"error": str(e)}

def call_state():
    try:
        res = requests.get(f"{BASE_URL}/state")
        return res.json()
    except Exception as e:
        return {"error": str(e)}

def build_ui():
    with gr.Blocks(title="Predictive Maintenance Playground") as demo:

        gr.Markdown("## 🚀 AI Predictive Maintenance Playground\nInteract with the environment using actions below.")

        action_input = gr.Dropdown(
            choices=["monitor", "cooling", "shutdown"],
            value="monitor",
            label="Select Action"
        )

        output = gr.JSON(label="Response")

        with gr.Row():
            step_btn = gr.Button("STEP")
            reset_btn = gr.Button("RESET")
            state_btn = gr.Button("GET STATE")

        step_btn.click(fn=call_step, inputs=action_input, outputs=output, show_progress=True)
        reset_btn.click(fn=call_reset, outputs=output, show_progress=True)
        state_btn.click(fn=call_state, outputs=output, show_progress=True)

    return demo

    return demo