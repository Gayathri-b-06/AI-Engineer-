# ! day 1 -Hello LLM
# * Hello LLM – Short Notes
## * 1\. **LLM (Large Language Model):** A type of AI model that can understand and generate human-like text based on the input it receives.
## * 2\. **API (Application Programming Interface):** A set of rules that allows different software applications to communicate with each other. In this context, it allows Python code to interact with an LLM.
## * 3\. **API Key:** A unique identifier used to authenticate requests associated with your account. It ensures that only authorized users can access the LLM services.      
## * 4\. **Model:** A specific version of an LLM that has been trained on a large dataset to perform various language tasks.
# * This file tells about the basic setup for using an LLM in Python, including loading environment variables, setting up the API client, and preparing messages for interaction with the model.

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
prompt="capital of india"
msg={"role":role,"content":prompt}
messages=[msg]
res=client.chat.completions.create(model=model,messages=messages)
# print(res)
print(res.choices[0].message.content)