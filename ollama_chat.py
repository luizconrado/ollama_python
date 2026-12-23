import ollama

response = ollama.chat(model='muse-glimmer-1.5:30b-nvfp4', think='low', messages=[
    {
        'role': 'user',
        'content': 'Why is the sky blue?',
    },
])
print(response['message']['content'])
