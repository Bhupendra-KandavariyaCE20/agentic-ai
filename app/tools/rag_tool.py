from app.rag.vector_store import query_docs


def search_knowledge(query):
    docs = query_docs(query)
    return "\n".join(docs[0])
