import os

from dotenv import load_dotenv
from openai import OpenAI

from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
COLLECTION_NAME = "rag_pdf_nodejs"

client = OpenAI(
    api_key=OPENAI_API_KEY
)

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large",
    openai_api_key=OPENAI_API_KEY,
)

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    url=QDRANT_URL,
    collection_name=COLLECTION_NAME,
)

while True:
    user_query = input("\nAsk something (type 'exit' to quit): ")

    if user_query.lower() == "exit":
        break

    results = vector_db.similarity_search(
        query=user_query,
        k=5
    )

    context = "\n\n".join(
        [
            f"""
            Page Content: {doc.page_content}
            Page Number: {doc.metadata.get('page_label')}
            Source: {doc.metadata.get('source')}
            """
            for doc in results
        ]
    )

    system_prompt = f"""
You are a PDF RAG Assistant.

Rules:
1. Answer ONLY from provided context.
2. If answer is not present, say:
   "I could not find this information in the provided PDF."
3. Mention relevant page numbers.
4. Keep answers concise.

Context:
{context}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_query,
                },
            ],
        )

        print("\n🤖", response.choices[0].message.content)

    except Exception as e:
        print(f"Error: {e}")