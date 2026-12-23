import ollama

stream = ollama.chat(
    model='muse-glimmer-1.5:30b-nvfp4',
    think='low',
    messages=[{'role': 'user', 'content': 'Why is the sky blue?'}],
    stream=True,
)

for chunk in stream:
    print(chunk['message']['content'], end='', flush=True)
