from app.rag.vector_store import add_documents, query_docs
from app.llm.client import call_llm


def rag_query(user_query):
    # Step 1: Retrieve relevant documents from the vector store
    relevant_docs = query_docs(user_query)

    context = "\n".join(relevant_docs[0])  # Get the first set of relevant documents

    # Step 2: Call the LLM with the user query and the retrieved context
    message = [
        {
            "role": "system",
            "content": f"You are a helpful assistant. Use the following context to answer the question: {context}",
        },
        {
            "role": "user",
            "content": f"""Answer the following question using ONLY the provided context. If the answer is not in the context, say you don't know.
            Context: {context}
            Question: {user_query}""",
        },
    ]

    # Step 3: Get the response from the LLM
    response = call_llm(message)

    return response.choices[0].message.content


if __name__ == "__main__":
    docs = [
        "Transformers are neural networks used in NLP",
        "RAG stands for Retrieval Augmented Generation",
        "Vector databases store embeddings",
        "Embeddings represent semantic meaning",
    ]

    add_documents(docs)

    query = "What is RAG?"
    answer = rag_query(query)

    print("Answer:", answer)
