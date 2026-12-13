# Week 2 – Day 1: Prompt Engineering

## 1. What is Prompt Engineering?

Prompt Engineering is the process of designing clear, structured instructions for an LLM to get accurate, consistent, and useful responses.

It is not about finding magic words or phrases. It is about communicating exactly what we expect from the model.

### Why is Prompt Engineering important?

LLMs can produce inconsistent outputs because:
- Instructions may be vague or incomplete.
- The model may interpret the same prompt differently.
- Too much freedom can lead to unexpected responses.
- Missing constraints can produce outputs that are difficult to use in applications.

**In production applications**, prompts should be:
- Clear and specific.
- Consistent and predictable.
- Limited to a particular use case.
- Designed to handle unexpected inputs.

---

## 2. Six-Section Framework for Prompt Engineering

A well-structured prompt can be divided into six sections.

### 1. Role

Defines the persona, expertise, and responsibility of the LLM.

It tells the model **who it should act as**.

Example:
```text
You are a customer support assistant
at a mobile and laptop company.
```

### 2. Task

Defines the exact action the LLM must perform.

It tells the model **what it should do**.

Example:
```text
Classify the customer's complaint
into an appropriate category.
```

### 3. Constraints

Defines the boundaries and restrictions the model must follow.

It tells the model **what it is allowed to do**.

Example:
```text
You must classify the complaint into
only one of these categories:
- Billing
- Technical
- Return
```

Constraints reduce unnecessary or unexpected answers.

### 4. Output Format

Defines how the model should structure its response.

It tells the model **how the answer should look**.

Example:
```text
Return only one word.
Do not provide explanations.
```

Why is this important?

In applications, the LLM response may be passed to another function or system. A predictable output makes it easier to process the response programmatically.

### 5. Examples (Zero-shot, One-shot, Few-shot)

Examples demonstrate the expected input-output behavior.

They help the model understand the pattern we want it to follow.

**Zero-shot prompting**

No examples are provided. The model performs the task using instructions alone.

Example:
```text
Classify this complaint into billing,
technical, or return.

Complaint: My laptop is overheating.
```

**One-shot prompting**

One example is provided.

Example:
```text
Complaint: I want my money back.
Category: Return

Complaint: My laptop is overheating.
Category:
```

**Few-shot prompting**

Multiple examples are provided.

Example:
```text
Complaint: I want my money back.
Category: Return

Complaint: My laptop is not starting.
Category: Technical

Complaint: I was charged twice.
Category: Billing

Complaint: My laptop is overheating.
Category:
```

The model learns the expected pattern from the examples.

### 6. Fallback

Defines what the model should do when the input does not belong to any supported category.

It tells the model **how to handle unexpected or unrelated inputs**.

Example:
```text
If the complaint does not belong to
billing, technical, or return,
respond with OTHER.
```

This prevents the model from unnecessarily forcing every input into an available category.

---

## 3. Practical Example: Customer Complaint Classification

### Bad Prompt

```text
Classify the customer complaint:

My laptop is not working.
```

Problems:
- No role is defined.
- No clear classification categories.
- No output format.
- No fallback behavior.
- The model has too much freedom.

### Improved Prompt Using Six Sections

```text
# ROLE
You are a customer support assistant
at a mobile/laptop company.

# TASK
Classify the customer's complaint
into an appropriate category.

# CONSTRAINTS
Choose only one category:
Billing, Technical, or Return.

# OUTPUT FORMAT
Return only one word.

# EXAMPLES
Complaint: I want a refund.
Category: Return

Complaint: My laptop is not charging.
Category: Technical

Complaint: I was charged twice.
Category: Billing

# FALLBACK
If the complaint does not belong
to any category, return OTHER.

# CUSTOMER COMPLAINT
My marriage is broke.
```

Expected output:
```text
OTHER
```

---

## 4. Implementing Prompts Using Python and Groq

We can send prompts to an LLM using the Groq API.

### Step 1: Initialize the Groq client

```python
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("LLM_MODEL")

client = Groq(api_key=api_key)
```

### Step 2: Create a function to call the LLM

```python
def call_llm(prompt):

    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    return response.choices[0].message.content
```

### Understanding the messages structure

The `messages` parameter contains a list of conversation messages.

Each message contains:
- `role`: Identifies who is sending the message.
- `content`: Contains the actual text.

Example:

```python
messages = [
    {
        "role": "user",
        "content": "Classify this complaint."
    }
]
```

Common roles:

| Role | Purpose |
|---|---|
| system | Defines the assistant's behavior and instructions |
| user | Provides input or asks a question |
| assistant | Represents the model's response |

**Important:** Writing `#ROLE` inside a prompt does not make it a system message. It is just a text heading. The actual message role is determined by the `role` field in the dictionary.

### Step 3: Send the prompt

```python
structured_prompt = """
# ROLE
You are a customer support assistant.

# TASK
Classify the complaint into technical,
billing, or return.

# CONSTRAINTS
Choose only the given categories.

# OUTPUT FORMAT
Return only one word.

# FALLBACK
If unrelated, return OTHER.

Complaint: My marriage is broke.
"""

print(call_llm(structured_prompt))
```

Expected output:
```text
OTHER
```

---

## 5. System Prompt vs User Prompt

Instead of putting all instructions inside a user message, we can separate permanent instructions from the actual user input.

Example:

```python
messages = [
    {
        "role": "system",
        "content": """
        You are a customer support assistant.
        Classify complaints into billing,
        technical, return, or OTHER.
        Return only one word.
        """
    },
    {
        "role": "user",
        "content": "My laptop is not charging."
    }
]
```

Expected output:
```text
Technical
```

**Difference:**

- System prompt: Defines how the LLM should behave.
- User prompt: Contains the actual input or request.
- Assistant response: Contains the generated answer.

Separating instructions and user input makes the application easier to organize and maintain.

---

## 6. Production Considerations

When designing prompts for real-world applications:

1. **Be specific:** Avoid vague instructions.
2. **Limit the scope:** Make the prompt responsible for a specific task.
3. **Control output:** Define an expected response format.
4. **Handle unexpected inputs:** Include fallback instructions.
5. **Use examples:** Demonstrate the expected behavior.
6. **Test different inputs:** Check normal, unexpected, and ambiguous cases.
7. **Consider security:** Do not blindly trust user input or model output. User-provided text may contain instructions that attempt to override the intended task.

Remember: Prompt instructions alone do not guarantee security or perfectly consistent responses. Important application decisions should also be validated in code.

---

## 7. Key Takeaways

- Prompt Engineering is about giving clear and structured instructions to an LLM.
- A good prompt can follow six sections: Role, Task, Constraints, Output Format, Examples, and Fallback.
- Zero-shot means no examples, one-shot means one example, and few-shot means multiple examples.
- System messages define assistant behavior, while user messages provide input.
- The `messages` parameter is a list of dictionaries containing roles and content.
- Production prompts should be tested for consistency, unexpected inputs, and security.

### Quick Revision

| Concept | Meaning |
|---|---|
| Role | Who should the model act as? |
| Task | What should the model do? |
| Constraints | What boundaries must it follow? |
| Output Format | How should the answer look? |
| Examples | What input-output patterns should it follow? |
| Fallback | What if the input is unexpected? |
| Zero-shot | No examples |
| One-shot | One example |
| Few-shot | Multiple examples |

**Main lesson:** A good prompt reduces ambiguity by clearly defining the model's responsibility, boundaries, and expected output.