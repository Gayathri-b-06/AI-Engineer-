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

knowledge_base={
  "age":"the age of bhavu is 21",
  "current status":"the current status of bhavu is student"
  
}
def retrieve_info(question):
    # simple retrieval based on keywords
    for key in knowledge_base:
        if key in question.lower():
            return knowledge_base[key]
    return "I don't have information on that."
  

def ask_llm(question):
    context=retrieve_info(question)
    sys_prompt=f"answer in one line only and answer based on the context provided below. If the context is not relevant to the question then answer as I don't have information on that.\n\nContext: {context}"
    system_message={"role":"system","content":sys_prompt}
    response = client.chat.completions.create(
        model=model,
        messages=[
            system_message,
            {"role": "user", "content": f"{question} "}
        ]
    )
    return response.choices[0].message.content
  
print(ask_llm("what is the current status of bhavu?"))

