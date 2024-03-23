import asyncio
from ollama import AsyncClient


async def chat():
    message = {'role': 'user', 'content': 'Why is the sky blue?'}
    # Assuming AsyncClient().chat() returns the response in the format you need
    response = await AsyncClient().chat(model='gemma:2b', messages=[message])
    print(response)  # This line will print the response


asyncio.run(chat())
