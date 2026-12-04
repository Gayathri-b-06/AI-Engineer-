# ! day 2 First LLM Call
## **Episode 2 – First LLM API Call (Quick Notes)**

# *  1\. **Virtual Environment (**`venv`**):** Creates an isolated Python environment and prevents dependency conflicts between projects.

# *  2\. **API Key:** Secret key used to authenticate our application with an LLM provider.

# *  3\. **API Client:** Establishes a connection between Python and the LLM API.

# *  4\. **Model:** Specifies which language model should generate the response.

# *  5\. **Message Roles:**

# * - `system` – Defines AI behaviour.
# * - `user` – Contains user prompts.
# * - `assistant` – Contains AI responses.

# *  6\. **Conversation Context:** Previous messages help the LLM understand follow-up questions.

# *  7\. **Choices:** Contains the generated responses; `choices[0].message.content` extracts the first answer.

# *  8\. **Usage:** Tracks input tokens, output tokens, and total token consumption.

# *  9\. `.env`File:** Stores API keys securely outside Python source code.

# *  10\. **Traceback:** Displays error details and helps identify where the code failed.

# *  11\. **Groq API:** Allows Python applications to send prompts to supported LLMs and receive responses.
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
prompt="Suggest a name for a food company  "

msg_system={"role":"system","content":"You are a brand manager who suggests name for a food company name should be one word"}

msg={"role":role,"content":prompt}
messages=[msg_system,msg]
res=client.chat.completions.create(model=model,messages=messages,temperature=1)
# print(res)
print(res.choices[0].message.content)