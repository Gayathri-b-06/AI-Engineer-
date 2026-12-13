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

def call_llm(prompt):
  message={
    "role":'user',
    "content":prompt
  }
  messages=[message]
  res=client.chat.completions.create(model=model,messages=messages)
  return res.choices[0].message.content
# structered_prompt='''
# #role
# You're a customer support agent
# # task
# classify the order into technical,billing,return
# # constraints
# you have to choose the type of order from the following types only  technical,billing,return
# # output
# just give one word answer
# # fallback
# if the order is neither any type give me other
# # user complaint
# my laptop is not working properly and I want to return it
# '''
structered_prompt="""
#ROLE:
You are a support assistant at a mobile/laptop company
#TASK
You have to classify the issue in a category
#CONSTRAINT
You have to classify the issue in one of three categories namely billing, technical, return.
#OUTPUT FORMAT
Your answer should be in one word only. The one word shoud be one of the categories given in constraints
#Example
For instance if a user compalin says he wants a refund then the category is Return
#FALLBACK
If the issue is unrelated to any of the categories mentioned in constraints, then the answer should be OTHER
This is a user complaint:
My marriage is broke
"""

print(call_llm(structered_prompt))
