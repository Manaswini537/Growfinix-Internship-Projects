from utils.llm import get_llm

def generate_answer(question, retrieved_docs):

    llm = get_llm()

    context = "\n\n".join(
        [doc.page_content for doc in retrieved_docs]
    )

    prompt = f"""
You are an AI Property Document Assistant.

Answer ONLY using the information provided below.

If the answer is not available in the documents, say:

"I couldn't find that information in the uploaded documents."

Context:

{context}

Question:

{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content
