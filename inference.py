import asyncio
from env.maintenance_env import MaintenanceEnv
from env.models import MaintenanceAction
from tasks.easy import EasyTask


def get_model_message(observation):
    return "shutdown"


async def run_inference():
    task_name = "maintenance_task"
    env_name = "MaintenanceEnv"

    print(f"[START] task={task_name} env={env_name}")

    env = EasyTask()
    try:
        state = await env.reset()

        message = get_model_message(state["observation"])

        valid_actions = ["shutdown", "schedule_maintenance", "reduce_load", "do_nothing"]
        if message not in valid_actions:
            message = "do_nothing"

        result = await env.step(MaintenanceAction(action=message))

        reward = result.get("reward", 0.0)
        done = result.get("done", False)

        print(f"[STEP] step=1 action={message} reward={reward:.2f} done={str(done).lower()} error=null")

        success = done or reward > 0
        print(f"[END] success={str(success).lower()} steps=1 rewards={reward:.2f}")

    except Exception as exc:
        print(f"[STEP] step=1 action={message if 'message' in locals() else 'unknown'} reward=0.00 done=false error={exc}")
        print("[END] success=false steps=0 rewards=0.00")

    finally:
        await env.close()


if __name__ == "__main__":
    asyncio.run(run_inference())