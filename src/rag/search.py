def search_documents(docs, query):
    matches = []
    for doc in docs:
        if query.upper() in doc.text.upper():
            matches.append(doc)
    return matches        
        