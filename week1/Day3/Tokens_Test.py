import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError ("API not found !!")

client = Groq(api_key=my_api_key)
my_model= "openai/gpt-oss-120b"
role= "user"

prompt1="hii !"
prompt2="give me info about Asus Vivo book 15 i5 13th gen "
prompt3="tell me  which is the first LLM model and also tell me devloped it and how devloped it "

prompts = [prompt1,prompt2,prompt3]

system_message = {
    "role":"system",
    "content":"be a model and answer in 2 - 3 lines"
}


for prompt in prompts:
    ListOfMessage= {
        "role":role,
        "content":prompt
        }
    message= [system_message,ListOfMessage]
    response = client.chat.completions.create(model=my_model,messages=message, max_tokens=300)
    usage=response.usage
    answer = response.choices[0].message.content
    print(f"\nPromt :- {prompt} \nPrompt Token -> {usage.prompt_tokens} \nAnswer :- {answer} \nCompletion token -> {usage.completion_tokens} \nTotal tokens -> {usage.total_tokens} \nFinsh reason -> {response.choices[0].finish_reason}")
    



