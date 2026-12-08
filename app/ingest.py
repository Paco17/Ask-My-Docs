""" Ingest the PDF file and Extract the text """
from pypdf import PdfReader
from app.models import Chunk
from io import BytesIO # In POST / documents Fast API gives you the file as bytes, not a path

class EmptyDocumentError(ValueError):
    """Raised when a PDF has no extractable text (e.g img)"""

def extract_text(data: bytes) -> str:
    reader = PdfReader(BytesIO(data))

    pages = [page.extract_text() or "" for page in reader.pages]
    text = "\n\n".join(p for p in pages if p.strip())

    if not text.strip():
        raise EmptyDocumentError("No text found.")
    return text

def chunk_text(
   text:str,
   document_id: str,
   size: int = 800,
   overlap: int = 100,
) -> list[Chunk]:
    if size <=0:
        raise ValueError("Size must be > 0")
    if not 0 <= overlap < size:
        raise ValueError("Overlap must be >=0 nad < size")

    text = " ".join(text.split()) # Collapse newlines/multiple spaces
    chunks: list[Chunk] = []
    start = 0
    
    """"""
    while start < len(text):
        end = min(start+size, len(text))

        # Don't cut a word in half: move back to the last space
        if end < len(text):
            space = text.rfind(" ",start,end)
            if space > start +overlap:
                end = space

        piece = text[start:end].strip()
        if piece:
            index = len(chunks)
            chunks.append(Chunk(
                id = f"{document_id}_{index}",
                document_id = document_id,
                index= index,
                text=piece
            ))
        if end >= len(text):
            break
        start = end - overlap # Step back to create the overlap
    return chunks