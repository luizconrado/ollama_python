# ollama_python

Small example scripts for the [Ollama](https://ollama.com) Python library. Each one stands alone.

| Script | What it shows |
|---|---|
| `ollama_chat.py` | One question, one answer |
| `ollama_chat_async.py` | The same, asynchronous |
| `ollama_chat_streaming.py` | The answer appears piece by piece |
| `ollama_chat_streaming_async.py` | The same, asynchronous |
| `ollama_chat_streaming_long.py` | A conversation in the terminal that remembers earlier messages |
| `ollama_generate.py` | Choose an installed model from a menu, then ask |
| `ollama_generate_stream.py` | The same, piece by piece |
| `ollama_models_list.py` | Prints the installed models |
| `ollama_embeddings.py` | Text embeddings. **Does not run yet:** its model `nomic-embed-text` is not installed |

## Run

Ollama must be running. The five chat scripts use `muse-glimmer-1.5:30b-nvfp4` with `low` thinking.

There is no separate environment for this project. The scripts were tested on 2026-12-23 with the environment of `whisper-local` (`ollama` 0.6.1). From this folder:

```bash
/opt/anaconda3/bin/conda run -n whisper-local --no-capture-output python ollama_chat.py
```
