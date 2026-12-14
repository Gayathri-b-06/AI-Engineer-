# ** Prompt Chaining**

## **1. What is Prompt Chaining?**

**Prompt chaining** is a technique where we break a complex task into smaller tasks and execute them sequentially using multiple LLM calls.

Instead of giving one large prompt to an LLM, we create a pipeline where the output of one step becomes the input for the next step.

## **2. Why do we use Prompt Chaining?**

- **Modularity:** Divide complex tasks into smaller steps.
- **Easy debugging:** Identify exactly which step causes an error.
- **Easy maintenance:** Modify one prompt without changing the entire pipeline.
- **Cost efficiency:** Use cheaper models for simple tasks and powerful models for complex tasks.
- **Better control:** Developers define the sequence and flow of execution.

## **3. Prompt Chaining vs ReAct**

| Prompt Chaining                          | ReAct                                          |
| ---------------------------------------- | ---------------------------------------------- |
| Developer defines the sequence of steps. | LLM decides which action or tool to use.       |
| Follows a predefined workflow.           | Dynamically chooses actions based on the task. |
| Multiple sequential LLM calls.           | Reasoning + Acting + Observations.             |
| Developer controls the flow.             | LLM has more control over tool selection.      |

## **4. Hands-on Project: Resume Parser**

The instructor builds a resume evaluation pipeline using three steps.

Step 1

**Resume Skill Extraction**

Extract skills from candidate resume using LLM.

Step 2

**Job Description Analysis**

Extract required skills from the job description using LLM.

Step 3

**Skill Matching & Evaluation**

Compare both skill lists, calculate match score and generate a hiring recommendation.

**Important:** The output of each step is passed as input to the next step.

## **5. Key Takeaways**

1. Prompt chaining breaks complex tasks into smaller steps.
2. Each step has its own prompt and responsibility.
3. One step's output becomes the next step's input.
4. It improves debugging, maintenance, and cost management.
5. Unlike ReAct, prompt chaining follows a developer-defined sequence.

**Remember for interviews:**

Prompt chaining is an LLM application design pattern in which a complex task is divided into multiple sequential prompts, where each step processes the previous step's output to complete the overall task.