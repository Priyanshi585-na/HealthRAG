from retrieval import retrival_module
from generation import generate_answer
import chromadb
import time


start = time.time()
client = chromadb.PersistentClient()
collection = client.get_collection("healthcare_faq")

def healthcare_faq(query):
    retrived_chunks = retrival_module(collection, query)
    answer = generate_answer(query=query, context=retrived_chunks)
    return answer

query = "What is the capital of Japan?"
print(healthcare_faq(query))

end = time.time()
print(end - start)