# Day 1 – Introduction to Retrieval-Augmented Generation (RAG)

## 1. What is the problem with LLMs?

Large Language Models (LLMs) are trained on large amounts of publicly available data. They can answer general questions based on the knowledge they learned during training.

However, they struggle when asked questions about:
- Private company data.
- Internal documents.
- Personal files.
- Recently updated information.
- Custom knowledge that was not included in their training data.

**Example:**

Suppose we ask an LLM:

- What is the capital of India? → It can answer using its existing knowledge.
- What is our company's refund policy? → It may not know because that information is private.

In such cases, the LLM might generate an incorrect answer or hallucinate.

## 2. What is RAG?

RAG stands for **Retrieval-Augmented Generation**.

It is a technique that allows an LLM to answer questions using external knowledge provided at query time.

Instead of depending only on its training data, the LLM retrieves relevant information from an external knowledge source and uses it to generate an answer.

### How RAG works

RAG has three main steps:

1. **Retrieval:** Find relevant information from a knowledge base based on the user's question.
2. **Augmentation:** Add the retrieved information to the prompt as context.
3. **Generation:** The LLM uses the provided context to generate an answer.

**Example:**

User question: What is our company's refund policy?

- Retrieval: Search company documents for refund-related information.
- Augmentation: Pass the relevant refund policy to the LLM.
- Generation: The LLM generates an answer based on the retrieved policy.

## 3. Why not put all information in the system prompt?

One simple approach is to put all company information directly into the system prompt.

However, this approach has limitations:

- **Context window:** LLMs have a maximum amount of information they can process in one request.
- **Token consumption:** Sending large documents consumes more tokens.
- **Cost:** More tokens can increase API costs.
- **Scalability:** Managing large collections of documents in a prompt is difficult.

RAG solves this problem by retrieving only the relevant information instead of sending the entire knowledge base.

## 4. First Iteration of RAG – Keyword-Based Retrieval

A basic RAG implementation can use keyword matching.

The idea is simple:

1. Store information in a knowledge base.
2. Take the user's question.
3. Extract or identify keywords from the question.
4. Search the knowledge base for matching keywords.
5. Retrieve the matching information.
6. Pass the retrieved information and question to the LLM.
7. Ask the LLM to answer using only the provided context.

### Basic Python Example

```python
knowledge_base = {
    "age": "The founder is 35 years old.",
    "net worth": "The founder's net worth is $5 million."
}

def retrieve(query):
    for keyword, information in knowledge_base.items():
        if keyword in query.lower():
            return information

    return "No relevant information found."

query = "What is the founder's age?"

context = retrieve(query)

print(context)
```

The retrieved context can then be passed to an LLM:

```python
prompt = f"""
Answer the question using only the context below.

Context: {context}

Question: {query}

If the answer is not available in the context,
say that you don't know.
"""
```

## 5. Limitations of Keyword-Based Retrieval

Although keyword matching works for simple examples, it has several limitations.

### A. Synonyms

Different words can have the same meaning.

Example:

- Question: How rich is the founder?
- Knowledge base keyword: Net worth.

A keyword-based search may fail because the words are different.

### B. Different ways of asking the same question

Example:

- How old is the founder?
- What is the founder's age?

Both questions have the same meaning, but their keywords are different.

### C. Typos

Example:

- Query: What is the founder's networt?

The search may fail because of the spelling mistake.

### D. False matches

A keyword may appear in an unrelated context, causing irrelevant information to be retrieved.

These problems show that exact keyword matching is not sufficient for building reliable RAG systems.

## 6. What is needed for Modern RAG?

To overcome the limitations of basic keyword matching, modern RAG systems use several techniques:

| Technique | Purpose |
|---|---|
| Chunking | Splits large documents into smaller pieces of text. |
| Embeddings | Converts text into numerical vectors representing its meaning. |
| Vector databases | Stores and searches embeddings based on semantic similarity. |
| Semantic search | Finds information based on meaning rather than exact keywords. |
| Reranking | Reorders retrieved results to prioritize the most relevant information. |

These techniques help retrieve relevant information even when the user's question does not contain the exact words present in the documents.

## 7. Key Takeaways

- LLMs have limitations when answering questions about private or unseen data.
- RAG combines information retrieval with LLM-based generation.
- RAG retrieves relevant context instead of sending the entire knowledge base to the LLM.
- Basic RAG can start with simple keyword matching.
- Keyword-based retrieval struggles with synonyms, typos, and semantic meaning.
- Modern RAG uses chunking, embeddings, vector databases, and reranking to improve retrieval quality.

## 8. Overall RAG Workflow

```text
       User Question
             |
             v
    Retrieve Relevant Data
             |
             v
      Retrieved Context
             |
             v
    Augment LLM Prompt
             |
             v
       LLM Generation
             |
             v
       Final Answer
```

**Main Concept:** RAG does not retrain the LLM with private data. Instead, it retrieves relevant external information and provides it as context when generating an answer.