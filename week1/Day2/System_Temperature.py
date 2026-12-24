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

prompt = "can i bunk the college ?? "

System_Message = {
    "role": "system",
    "content": "you are strict the principal of the college"
}
 
ListOfMessage= {"role":role,"content":prompt}
message= [System_Message,ListOfMessage]

response = client.chat.completions.create(model=my_model,messages=message, temperature=1)

print(response)

print("\n*************************************************************************************************************************************\n")

answer = response.choices[0].message.content
print(answer)