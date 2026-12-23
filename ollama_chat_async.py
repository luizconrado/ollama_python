import asyncio

from ollama import AsyncClient


async def chat():
    message = {'role': 'user', 'content': 'Why is the sky blue?'}
    response = await AsyncClient().chat(model='muse-glimmer-1.5:30b-nvfp4', messages=[message], think='low')
    print(response['message']['content'])


asyncio.run(chat())
