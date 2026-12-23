import subprocess, time, atexit, urllib.request
from openai import OpenAI

ollama_process = subprocess.Popen(
    ["ollama", "serve"],
    stdout = subprocess.DEVNULL,
    stderr = subprocess.PIPE,
    text = True
)

atexit.register(ollama_process.terminate)

print("waking up Ollama...", end= "", flush= True)
for _ in range(30):
    if ollama_process.poll() is not None:
        print("\nOllama process exited unexpectedly.", ollama_process.stderr.read())
        exit(1)
    try:
        urllib.request.urlopen("http://127.0.0.1:11434", timeout = 1)
        print(" Ready!\n")
        break
    except Exception:
        print(".", end= "", flush= True)
        time.sleep(1)

else:
    print("\nFailed to start Ollama. Try running 'ollama serve' in terminal to see why.")
    exit(1)

client = OpenAI(
    base_url = "http://127.0.0" + ".1:11434/v1",
    api_key = "ollama"
)

messages = [
    {"role" : "system",
     "content" : "You are a helpful and concise assitant."
    }
]

print("Local Chatbot ready! Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Shutting down Ollama and Exiting.....")
        break

    messages.append({"role" : "user", "content" : user_input})

    try:
        response = client.chat.completions.create(
            model = "llama3.2",
            messages = messages
        )

        bot_reply = response.choices[0].message.content
        print(f"\nAI: {bot_reply}\n")

        messages.append({"role" : "assistant", "content" : bot_reply})

    except Exception as e:
        print(f"Error: {e}")