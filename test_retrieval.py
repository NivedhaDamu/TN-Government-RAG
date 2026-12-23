
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

VECTORSTORE_PATH = "vectorstore/tn_schemes_faiss"

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vectorstore = FAISS.load_local(
    VECTORSTORE_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

questions = [
    "What are the benefits of the Seed Multiplication Scheme?",
    "What subsidy is available for certified maize seeds?",
    "What is the Quality Paddy Seed Distribution scheme?",
    "What assistance is available for farmers?"
]

for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = vectorstore.similarity_search(question, k=4)

    for index, doc in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Scheme:", doc.metadata.get("scheme_name"))
        print("Department:", doc.metadata.get("department"))
        print("Content:", doc.page_content[:500])
