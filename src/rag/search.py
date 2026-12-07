
from src.rag.ingestion.chunking import split_paragraphs



def search_documents(docs, query):
    matches = []
    for doc in docs:
        if query.upper() in doc.text.upper():
            matches.append(doc)
    return matches        
    
    
def search_paragraphs(text: str, query:str) -> list[str]:
    parag_matches =[]
    paragraphs = split_paragraphs(text)
    for paragraph in paragraphs:
        if query.upper() in paragraph.upper():
            parag_matches.append(paragraph)
            
    return parag_matches        
            
    
            