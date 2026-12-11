import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv()
my_api_key = os.getenv('GROQ_API_KEY')

if not my_api_key:
    raise ValueError('this is invalid api key')

client = Groq(api_key=my_api_key)
model = 'openai/gpt-oss-120b'

text = "my name is souabh sahit and i have bought iphone from your store. the iphoen is not working and my email is abc@gmail.com. my contact is 7620554699"

prompt =  f""" this is customer ticket please extract the personal information from this {text} """
role= 'user'



message = {
    "role":role,
    "content": prompt
}

messages = [message]

response = client.chat.completions.create(model=model, messages=messages)

answer = response.choices[0].message.content

print(answer)