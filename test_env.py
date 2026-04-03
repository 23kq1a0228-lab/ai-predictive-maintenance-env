import asyncio
from env.maintenance_env import MaintenanceEnv
from env.models import MaintenanceAction

async def test():
    env = MaintenanceEnv()
    state = await env.reset()
    print(state)

    for i in range(3):
        result = await env.step(MaintenanceAction(action="do_nothing"))
        print(result)

asyncio.run(test())
