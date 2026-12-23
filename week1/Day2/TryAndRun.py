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

prompt = (input("ask your question to the principal : ")) # i can take the prompt from the user over here 

System_Message = {
    "role": "system",
    "content": "you be the principal of the college, and give one line answer "
}

ListOfMessage= {"role":role,"content":prompt}
message= [System_Message,ListOfMessage]

response = client.chat.completions.create(model=my_model,messages=message, temperature=1.5)

# print(response)

print("\n*************************************************************************************************************************************\n")

answer = response.choices[0].message.content
print(answer)