import gradio as gr
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def call_reset():
    try:
        res = requests.get(f"{BASE_URL}/reset")
        return json.dumps(res.json(), indent=2)
    except Exception as e:
        return str(e)

def call_step(action):
    try:
        res = requests.get(f"{BASE_URL}/step", params={"action": action})
        return json.dumps(res.json(), indent=2)
    except Exception as e:
        return str(e)

def call_state():
    try:
        res = requests.get(f"{BASE_URL}/state")
        return json.dumps(res.json(), indent=2)
    except Exception as e:
        return str(e)

def build_ui():
    with gr.Blocks(title="Predictive Maintenance Playground") as demo:

        gr.Markdown("# ⚙️ Predictive Maintenance Environment")

        action_input = gr.Dropdown(
            choices=["monitor", "cooling", "shutdown"],
            label="Select Action"
        )

        output = gr.Textbox(
            label="Response",
            lines=20
        )

        with gr.Row():
            step_btn = gr.Button("STEP")
            reset_btn = gr.Button("RESET")
            state_btn = gr.Button("GET STATE")

        step_btn.click(fn=call_step, inputs=action_input, outputs=output)
        reset_btn.click(fn=call_reset, outputs=output)
        state_btn.click(fn=call_state, outputs=output)

    return demo