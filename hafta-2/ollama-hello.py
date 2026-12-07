import ollama
import datetime

system_prompt = ""

user_prompt = str(input("Prompt: "))


response = ollama.chat(model='gemma4:e4b', messages=[
    {'role': 'system', 'content': system_prompt},
    {'role': 'user', 'content': user_prompt}
])

timestramp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

with open(f"{timestramp}.md","w") as file:
    file.write(response['message']['content'])