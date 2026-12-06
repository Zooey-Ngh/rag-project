from pathlib import Path

from src.rag.ingestion.loaders import load_documents
from src.rag.search import search_documents
from src.rag.ingestion.chunking import split_paragraphs

docs = load_documents(Path("data/raw"))
# for doc in docs:
#     print(doc.source, ":", doc.text)

query = input("Search for: ")
response = search_documents(docs, query)

if response == []:
    print("No matches found.")


for doc in response:
    print(doc.source)
    for paragraph in split_paragraphs(doc.text):
        if query.upper() in paragraph.upper():
            print(paragraph)