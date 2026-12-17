# 01 · AI chatbot that remembers you

A terminal chatbot in 22 lines of Python. It runs on your own laptop, costs nothing, and remembers
the conversation, because it sends the whole `messages` list to the model every turn.

## Run it

1. Install [Ollama](https://ollama.com) and make sure it's running.
2. Pull the model:
   ```
   ollama pull llama3.2
   ```
3. Install the Python library and start the bot:
   ```
   pip install -r requirements.txt
   python chatbot.py
   ```

Type `quit` to exit.

## Try this next

Save `messages` to a file when you quit and load it when you start. Then it remembers you tomorrow
too. That's about five more lines.

Watch the build: https://youtu.be/BATrJOyuqNI
