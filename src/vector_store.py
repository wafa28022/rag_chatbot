class VectorStore:

    def __init__(self):

        self.index = None
        self.chunks = []

    def add(
        self,
        chunks: list[str],
        embeddings: list[list[float]]
    ):
        pass

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 3
    ):
        pass