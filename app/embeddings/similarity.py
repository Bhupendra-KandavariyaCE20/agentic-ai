import numpy as np
from app.embeddings.embed import get_embedding


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


text1 = "car"
text2 = "automobile"
text3 = "banana"

emb1 = get_embedding(text1)
emb2 = get_embedding(text2)
emb3 = get_embedding(text3)

print("car vs automobile:", cosine_similarity(emb1, emb2))
print("car vs banana:", cosine_similarity(emb1, emb3))
