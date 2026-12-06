from dataclasses import dataclass, field
from pathlib import Path
@dataclass
class Document:
    text: str
    source: str
    id: str
    metadata: dict = field(default_factory=dict)
    
def load_documents(folder:Path) -> list[Document]: 
    documents = []
    for pattern in ("*.txt", "*.md"):
        for path in folder.glob(pattern):
            text = path.read_text(encoding='utf-8')
            doc = Document(id=path.stem, source=str(path), text=text)
            documents.append(doc)
    return documents
               
    
