
import os
import re
from time import sleep
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = "qwen/qwen3.8-27b"

if not api_key:
    raise ValueError("GROQ_API_KEY is missing in .env file")

if not model:
    raise ValueError("LLM_MODEL is missing in .env file")

client = Groq(api_key=api_key)


# System prompt
system_prompt = """
You are a shopping assistant.

You are using a text-based ReAct approach.

IMPORTANT:
Do NOT use native function calling.
Do NOT return JSON.
Return actions ONLY as plain text.

You have these tools:

get_product_price(product)
calculator(expression)

Call tools exactly like these examples:

Action: get_product_price("HP laptop")
Action: calculator("50000 + 30000")

Follow these rules:

1. Decide what you need to do next.
2. Call ONLY ONE tool at a time.
3. After writing an Action, STOP immediately.
4. Never guess or invent a tool result.
5. Wait until you receive an Observation.
6. Then decide your next action.
7. When the task is complete, give the Final Answer.

When finished, respond in this format:

Final Answer: your answer
"""


# Tool 1: Get product price
def get_product_price(product):
    if product == "HP laptop":
        return 50000
    elif product == "acer laptop":
        return 30000
    else:
        return 0


# Tool 2: Calculator
def calculator(expression):
    return eval(expression)


# Register tools
tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}


# ReAct agent
def run_agent(prompt):

    message = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    for i in range(5):

        print("Step", i + 1)
        print()

        # Ask LLM to decide the next action
        res = client.chat.completions.create(
            model=model,
            messages=message,
            temperature=0
        )

        answer = res.choices[0].message.content or ""

        print(answer)

        # Check whether agent has finished
        if "Final Answer:" in answer:
            break

        # Extract action using regex
        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        )

        if not match:
            print("No valid action found. Stopping.")
            break

        tool_name = match.group(1)

        tool_input = match.group(2).strip()
        tool_input = tool_input.strip('"')

        # Find and execute the tool
        if tool_name in tools:

            tool_function = tools[tool_name]

            observation = tool_function(tool_input)

        else:
            observation = "Tool not found: " + tool_name

        print("Observation:", observation)

        # Add LLM's action to conversation
        message.append({
            "role": "assistant",
            "content": answer
        })

        # Send tool result back to LLM
        message.append({
            "role": "user",
            "content": "Observation: " + str(observation)
        })

        sleep(2)

    else:
        print("Maximum number of steps reached.")


# Run agent
run_agent(
    "give me the temperature in banglore"
)
