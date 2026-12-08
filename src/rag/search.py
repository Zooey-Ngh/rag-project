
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
            
    
def score_paragraph(paragraph: str, query: str) -> int:
      query_words = {word.strip(".,!?;:") for word in query.lower().split()}   
      paragraph_words = {word.strip(".,!?;:") for word in paragraph.lower().split()}
      common_words = len(query_words & paragraph_words)    
      return common_words
        
        
def rank_paragraphs(text:str, query:str) -> list[str]:
    scored = []
    for paragraph in split_paragraphs(text):
        score = score_paragraph(paragraph, query)
        if score > 0:
            scored.append((score, paragraph))
    scored.sort(key = lambda item: item[0], reverse=True)
    return [paragraph for score, paragraph in scored]        
                