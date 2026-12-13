def retrieval_module(collection, query):
    retrieved = []
    results = collection.query(query_texts=query, n_results = 3)

    for i, item in enumerate(results['documents'][0]):
        retrieved.append({
        "documents": item,
        "metadatas":results['metadatas'][0][i],
        "distance": results['distances'][0][i]
    })

    return retrieved
