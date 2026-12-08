from pathlib import Path

from src.rag.ingestion.loaders import load_documents
from src.rag.search import search_documents, search_paragraphs , rank_paragraphs


docs = load_documents(Path("data/raw"))
# for doc in docs:
#     print(doc.source, ":", doc.text)

query = input("Search for: ")
# response = search_documents(docs, query)



found = False
for doc in docs:
    ranked = rank_paragraphs(doc.text, query)
    if ranked:
        found = True
        print(doc.source)
        for paragraph in ranked:
            print(paragraph)
if not found:
    print("No matches found")        
    
        
     
        