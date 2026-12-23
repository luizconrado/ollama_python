import asyncio

from ollama import AsyncClient


async def chat():
    message = {'role': 'user', 'content': 'Why is the sky blue?'}
    async for part in await AsyncClient().chat(model='muse-glimmer-1.5:30b-nvfp4', messages=[message],
                                               think='low', stream=True):
        print(part['message']['content'], end='', flush=True)


asyncio.run(chat())
