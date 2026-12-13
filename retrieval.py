import chromadb

client = chromadb.PersistentClient()
collection = client.get_collection("healthcare_faq")

def retrival_module(query):
    retrived = []
    results = collection.query(query_texts=query, n_results = 3)

    for i, item in enumerate(results['documents'][0]):
        retrived.append({
        "documents": item,
        "metadatas":results['metadatas'][0][i],
        "distance": results['distances'][0][i]
    })

    return retrived
