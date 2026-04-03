import asyncio
from tasks.easy import EasyTask

async def test():
    env = EasyTask()
    state = await env.reset()
    print(state)

asyncio.run(test())
