import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")
if not api_key:
  raise ValueError("api key is not set")
model=os.getenv("LLM_MODEL")
if not model:
    raise ValueError("LLM_MODEL is not set")

client=Groq(api_key=api_key)
role="user"
class Ticket(BaseModel):
  name:str
  email:str
  issue:str
schema=Ticket.model_json_schema()
response_format={
  "type":"json_object",
}
system_prompt=f'''You are a customer support agent, you will be given a text from a customer, you need to extract the following information from the text and return it in the following json format:{schema}'''

msg_system={
  "role":"system",
  "content":system_prompt
}
text="hi i am satya, i have an iphone which is not working properly,and my address is 1234 main street, my email is satya@example.com and my phone number is 123-456-7890, please help me with this issue"
prompt=f'''This is a cusomer support request, please extract the following information from the text:{text}'''
msg={"role":role,"content":prompt}
messages=[msg_system, msg]
res=client.chat.completions.create(model=model,messages=messages,response_format=response_format)
# print(res)
ans=res.choices[0].message.content

import json
raw_json=ans
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)