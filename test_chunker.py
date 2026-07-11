from src.pdf_loader import PDFLoader
from src.chunker import TextChunker

loader = PDFLoader()

text = loader.load("data/python.pdf")

chunker = TextChunker(
    chunk_size=500,
    chunk_overlap=100
)

chunks = chunker.split(text)

print(f"Nombre de chunks : {len(chunks)}")

print()

print(chunks[0])