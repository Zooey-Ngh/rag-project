from src.rag.ingestion.loaders import Document
from src.rag.search import search_documents


def test_search_documents():
    doc = Document(id="note", text ="Create a Commit", source = "note.txt")
    
    
    assert search_documents([doc], "COMMIT") == [doc]
    assert search_documents([doc], "status") == [] 