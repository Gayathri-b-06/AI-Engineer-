# Week 2 – Day 2: ReAct (Reasoning + Acting)

## 1. What is ReAct?

ReAct stands for **Reasoning + Acting**.

It is an agent architecture that allows an LLM to solve complex tasks by combining decision-making with external tool execution.

Instead of answering everything directly, the LLM:
1. Understands the user's question.
2. Decides what action is required.
3. Selects a suitable tool.
4. Receives the tool's output.
5. Uses that output to decide the next action.
6. Produces the final answer.

## 2. Why do we need ReAct?

LLMs have limitations:

- Their training data may not contain the latest information.
- They cannot directly access external systems or databases.
- They cannot execute Python functions by themselves.
- They may calculate incorrectly.

**Example:**

If a user asks for today's weather, an LLM cannot reliably provide live weather information using only its training data.

An agent can call a weather API, receive the current weather information, and provide an answer.

This is why agents use external tools.

## 3. The ReAct Loop

ReAct follows a continuous loop:

**Reason → Act → Observe → Reason again → Final Answer**

| Component | Meaning |
|---|---|
| Reason | Decide what needs to be done next. |
| Act | Select and call an appropriate tool. |
| Observe | Receive the tool's output. |
| Repeat | Use the observation to decide the next action. |
| Final Answer | Return the completed result to the user. |

The loop continues until the task is completed or the maximum number of steps is reached.

## 4. Tools used in the practical implementation

The agent was built using Python and the Groq API without an external agent framework.

Two custom tools were implemented:

### Tool 1: Product Price Lookup

```python
def get_product_price(product):
    if product == "iPhone 17":
        return 1000
    elif product == "iPhone 15":
        return 500
    else:
        return 0
```

This function returns the price of a product.

### Tool 2: Calculator

```python
def calculator(expression):
    return eval(expression)
```

This function evaluates a mathematical expression.

**Note:** `eval()` is used here for learning purposes. It is unsafe for untrusted input and should be replaced with a safe arithmetic parser in real applications.

## 5. How does the agent work?

The implementation has the following components:

1. **System Prompt:** Defines the agent's role, available tools, rules, and expected response format.
2. **Message History:** Stores the system prompt, user question, assistant actions, and observations.
3. **LLM:** Decides the next action based on the conversation.
4. **Regex:** Extracts the tool name and argument from the generated action.
5. **Tools Dictionary:** Maps tool names to Python functions.
6. **Observation:** Sends the tool result back to the LLM.
7. **Loop:** Repeats the process until the final answer is generated.

## 6. Practical Example

User query:

"I have 5000 rupees. What is the price of an iPhone 17, and how much money will I have left?"

The agent performs these steps:

### Step 1: Get the product price

LLM generates:

```text
Action: get_product_price("iPhone 17")
```

Python executes the function.

Observation:

```text
1000
```

### Step 2: Calculate the remaining money

The LLM receives the observation and generates:

```text
Action: calculator("5000 - 1000")
```

Python executes the calculator.

Observation:

```text
4000
```

### Step 3: Final Answer

The LLM receives the calculator result and responds:

```text
Final Answer: The iPhone 17 costs ₹1,000.
You will have ₹4,000 remaining.
```

## 7. Important Python Concepts Used

- `Groq`: Connects the Python application to an LLM.
- `os.getenv()`: Reads environment variables.
- `load_dotenv()`: Loads variables from the `.env` file.
- `re.search()`: Extracts actions using regular expressions.
- `tools` dictionary: Maps tool names to their respective functions.
- `message.append()`: Adds assistant responses and observations to conversation history.
- `sleep()`: Adds a delay between iterations.

## 8. Text-Based ReAct vs Native Tool Calling

**Text-Based ReAct:**
- LLM generates an action as plain text.
- Python extracts the action using regex.
- Python executes the corresponding function.
- The result is sent back as an observation.

**Native Tool Calling:**
- LLM generates a structured tool-call request.
- The application executes the requested function.
- The result is returned using the API's tool-call protocol.

Both approaches allow an LLM to work with external tools, but their implementation differs.

## 9. Key Takeaways

- ReAct combines reasoning and acting.
- Tools allow LLMs to interact with external systems.
- The LLM chooses the next action; Python executes it.
- Observations provide real results to the LLM.
- Conversation history helps the agent continue multi-step tasks.
- ReAct is an important foundation for understanding frameworks such as LangChain and LangGraph.

**Main concept to remember:**

An LLM alone generates responses. An agent can decide what to do, use tools, observe their results, and continue until the task is completed.
