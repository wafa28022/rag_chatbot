from src.embeddings import EmbeddingModel

model = EmbeddingModel()

embedding = model.embed(
    "Python is a programming language."
)

print(len(embedding))