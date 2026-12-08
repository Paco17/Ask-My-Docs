""" Using dataclasses to do the model strcuture of the project """

from dataclasses import dataclass, field
from datetime import datetime, UTC

@dataclass(frozen=True, slots=True)
class Chunk:
    id: str #id: f"{document_id})_{index}
    document_id: str
    index: int
    text: str

@dataclass(slots=True)
class Document:
    id:str
    filename:str
    uploaded_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    chunk_count: int = 0

@dataclass(frozen=True, slots=True)
class Answer:
    text:str
    citations:list[str]
    grounded:bool