import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")
if not api_key:
  raise ValueError("api key is not set")
model=os.getenv("LLM_MODEL")
if not model:
    raise ValueError("LLM_MODEL is not set")

client=Groq(api_key=api_key)
role="user"
prompt="How internet works?"
msg={"role":role,"content":prompt}
messages=[msg]
# without stream
# res=client.chat.completions.create(model=model,messages=messages)
# print(res.choices[0].message.content)

#  with stremaing
stream=client.chat.completions.create(model=model,messages=messages,stream=True)
for chunk in stream:
  content=chunk.choices[0].delta.content
  if content:
    print(content,end="",flush=True)
  

