from bs4 import BeautifulSoup
import requests
import os
import chromadb


htmls = ["eosinophilicesophagitis","angioplasty","aorticaneurysm","arrhythmia","childhoodleukemia","chroniclymphocyticleukemia","coronaryarterydisease","diabeticheartdisease"]

client = chromadb.PersistentClient()
collection = client.get_or_create_collection("healthcare_faq")


for html_page in htmls:

    response = requests.get(f"https://medlineplus.gov/{html_page}.html")
    html = response.text

    soup = BeautifulSoup(html, 'html.parser')

    summary = soup.find('div',id='topic-summary')
    text = summary.find_all('h3')

    qa_pairs = []

    for heading in text:
        question = heading.get_text()
        answer_parts = []

        for element in heading.find_next_siblings():
            if element.name == 'h3':
                break
            else:
                answer_parts.append(element.get_text())

        answer = "\n".join(answer_parts)
        qa_pairs.append({
            "question": question, 
            "answer": answer
        })


    documents = []
    metadata = []
    ids = []


    os.makedirs("knowledge_base", exist_ok = True)
    
    with open(f"knowledge_base/{html_page}.txt", 'w', encoding='utf-8') as f:
        for i,item in enumerate(qa_pairs):

            documents.append(
                f"Question: {item['question']}\n"
                f"Answer: {item['answer']}"
            )

            metadata.append({
                "source":"MedlinePlus",
                "topic":"Blood, Heart and Circulation",
                "subtopic": html_page
            })

            ids.append(f"{html_page}_{i}")

            f.write(f"{i}: ")
            f.write(f"Question: {item['question']}\n\n")
            f.write(f"Answer: {item['answer']} \n\n")


    collection.add(
        ids = ids,
        metadatas=metadata,
        documents=documents
    )