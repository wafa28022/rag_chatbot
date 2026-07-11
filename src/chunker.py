class TextChunker:

    def __init__(
        self,
        chunk_size: int = 500,
        chunk_overlap: int = 100
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split(self, text: str) -> list[str]:

        chunks = []

        step = self.chunk_size - self.chunk_overlap

        for i in range(0, len(text), step):

            chunk = text[i:i + self.chunk_size]

            chunks.append(chunk)

        return chunks