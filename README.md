---
title: AI Predictive Maintenance Environment
emoji: ⚙️
colorFrom: blue
colorTo: green
sdk: docker
app_file: server/app.py
pinned: false
---
# AI Predictive Maintenance Environment (OpenEnv RL Project)

## 📌 Problem Statement
Industrial machines often fail unexpectedly due to rising temperature, vibration, and pressure. This causes:
- Unplanned downtime
- Increased maintenance cost
- Reduced system reliability

The goal of this project is to build an AI-driven predictive maintenance environment that:
- Monitors machine health
- Detects anomalies early
- Takes intelligent actions to prevent failure

## 🎯 Objective
Design a Reinforcement Learning (RL) environment that:
- Simulates machine behavior
- Provides observations (sensor data)
- Accepts actions (control decisions)
- Returns rewards based on system health

## ⚙️ Environment Design

### 📊 Observation Space
The environment returns:
```
{
  "temperature": float,
  "vibration": float,
  "pressure": float,
  "health": "normal" | "warning" | "failure"
}
```

### 🎮 Action Space
| Action   | Description            |
|---------|-------------------------|
| monitor | Do nothing (normal)     |
| cooling | Reduce temperature      |
| shutdown| Emergency stop          |

### 🏆 Reward Function
| Condition         | Reward |
|------------------|--------|
| failure state    | -1.0   |
| warning state    | 0.5    |
| temperature < 70 | 1.0    |
| otherwise        | 0.8    |

## 🔌 API Endpoints
| Endpoint       | Method | Description        |
|---------------|--------|--------------------|
| /reset        | GET    | Reset environment  |
| /step?action= | GET    | Perform action     |
| /state        | GET    | Get current state  |

## How to Test API
1. Open Swagger UI (http://127.0.0.1:8000/docs or deployed space docs URL)
2. Click /reset → Execute
3. Try /step?action=monitor
4. Try /step?action=cooling
5. Try /state

## 🧠 Intelligent Agent Logic
Instead of random numbers, the agent uses rule-based + predictive logic.

### ✅ Action Selection
```python
def choose_action(obs):
    temp = obs["temperature"]
    vib = obs["vibration"]

    if temp > 90 or vib > 0.5:
        return "shutdown"
    elif temp > 75 or vib > 0.3:
        return "cooling"
    else:
        return "monitor"
```

### 🔮 Anomaly Prediction
```python
def predict_anomaly(history):
    if len(history) < 3:
        return False
    temps = [h["temperature"] for h in history[-3:]]
    return temps[0] < temps[1] < temps[2]
```

If anomaly trend is increasing → preemptive cooling.

## 📁 Project Structure
```
/project
 ├── env/
 │    └── maintenance_env.py
 ├── server/
 │    └── app.py
 ├── inference.py
 ├── tasks.py
 ├── openenv.yaml
 ├── README.md
 ├── requirements.txt
 └── Dockerfile
```

## 🧪 Execution Flow
1. Reset environment
2. Get initial state
3. Loop for steps:
   - Read observation
   - Predict anomaly
   - Choose action
   - Call /step
   - Collect reward
4. Compute final score

## 📜 Inference Logging Format
```
[START]
[STEP] Action: cooling | Reward: 0.5
[STEP] Action: monitor | Reward: 1.0
[END] Final Score: 0.8
```

## 🌐 Deployment (Hugging Face Space)
Hosted at: https://nrdevelopers-ai-predictive-maintenance-env.hf.space

## 🔐 Environment Variables
| Variable     | Purpose                  |
|--------------|--------------------------|
| API_BASE_URL | API endpoint             |
| MODEL_NAME   | Model identifier         |
| HF_TOKEN     | Hugging Face token       |

## 🧠 Intelligence Used
- Rule-based decision system
- Time-series anomaly prediction
- Preventive maintenance strategy

## 📊 Results
- ✅ All endpoints return 200 OK
- ✅ Environment responds correctly
- ✅ Reward system working
- ✅ Intelligent action selection implemented
- ✅ Anomaly prediction active

## 🚀 Improvements Added
- Intelligent decision-making (not random actions)
- Predictive anomaly detection
- Improved reward shaping
- Structured inference logging
- Clean API design

## 🏁 Conclusion
I built a Reinforcement Learning Environment API using FastAPI deployed on HuggingFace.

This project successfully demonstrates:
- AI-based predictive maintenance
- Reinforcement learning environment design
- Real-time decision making
- Deployment-ready API system

The system can be extended to real-world IoT-based industrial monitoring.

## 💡 Future Work
- Train RL agent (DQN / PPO)
- Add real sensor data
- Dashboard visualization
- Multi-machine scaling

## 👨‍💻 Authors
- Raghav – EEE + AI/ML (DEVELOPER)
- Niharika - CSE(IOT&CSBT) + ECE (DEBUGGER)

