from bs4 import BeautifulSoup
import requests

response = requests.get("https://medlineplus.gov/eosinophilicesophagitis.html")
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


with open("eosinophilicesophagitis.txt", 'w', encoding='utf-8') as f:
    for item in qa_pairs:
        f.write(f"Question: {item['question']}\n\n")
        f.write(f"Answer: {item['answer']} \n\n")