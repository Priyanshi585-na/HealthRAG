
import json
from retrieval import retrival_module
from generation import generate_answer, client, MODEL

with open("evaluation_dataset.json", "r") as f:
    test_data = json.load(f)


def evaluate_faithfulness(answer, context):

    prompt = f"""
    You are evaluating a healthcare RAG system.

    Your task is to determine whether the generated answer
    is factually supported by the provided context.

    CONTEXT:
    {context}

    GENERATED ANSWER:
    {answer}

    Rules:
    1. Check every factual claim in the answer.
    2. A claim must be supported by the context.
    3. Do not use your external medical knowledge.
    4. If any factual claim is unsupported, mark it NOT_FAITHFUL.
    5. If all factual claims are supported, mark it FAITHFUL.

    Return exactly one of:
    FAITHFUL
    NOT_FAITHFUL
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text.strip()


def evaluate_retrieval(k=3):

    faithful_count = 0

    for item in test_data:

        query = item["question"]

        # Retrieval
        results = retrival_module(query)

        context = "\n\n".join(
            chunk["documents"] for chunk in results
        )

        # Generation
        answer = generate_answer(query, context)

        # Faithfulness evaluation
        verdict = evaluate_faithfulness(answer, context)

        is_faithful = verdict == "FAITHFUL"

        if is_faithful:
            faithful_count += 1

        print(f"\nQuestion: {query}")
        print(f"Retrieved Context:\n{context}")
        print(f"Generated Answer:\n{answer}")
        print(f"Faithfulness: {verdict}")

        print("-" * 60)

    faithfulness_rate = (
        faithful_count / len(test_data)
    ) * 100

    print(
        f"\nGeneration Faithfulness Rate: "
        f"{faithfulness_rate:.2f}%"
    )


evaluate_retrieval()
