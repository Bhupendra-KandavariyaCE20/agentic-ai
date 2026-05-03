import chromadb
from app.embeddings.embed import get_embedding

# create DB Client
# client = chromadb.Client()

client = chromadb.PersistentClient(
    path="./chroma_db"
)  # Use PersistentClient for persistent storage

# create collection (like a table in SQL)
collection = client.create_collection(name="my_docs")


def add_documents(docs):
    # add documents to the collection
    for i, doc in enumerate(docs):
        embedding = get_embedding(doc)
        collection.add(
            documents=[doc],
            embeddings=[embedding],
            ids=[str(i)],
        )


def query_docs(query):
    # get embedding for the query
    query_embedding = get_embedding(query)

    # query the collection for similar documents
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2,
    )

    return results["documents"]


if __name__ == "__main__":
    docs = [
        "Transformers are used in NLP",
        "Cats are animals",
        "Deep learning is part of AI",
        "Dogs are loyal animals",
    ]

    add_documents(docs)

    query = "machine learning"
    results = query_docs(query)

    print("Query:", query)
    print("Results:", results)
