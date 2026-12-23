
import re

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# 1. Load FAISS database
VECTORSTORE_PATH = "vectorstore/tn_schemes_faiss"

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vectorstore = FAISS.load_local(
    VECTORSTORE_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

ALL_DOCUMENTS = list(vectorstore.docstore._dict.values())

ALL_SCHEME_NAMES = sorted(set(
    doc.metadata.get("scheme_name", "")
    for doc in ALL_DOCUMENTS
    if doc.metadata.get("scheme_name")
))


# 2. Normalize text
def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return " ".join(text.split())


# 3. Identify scheme names
def match_scheme_name(question):
    normalized_question = normalize_text(question)

    for scheme_name in ALL_SCHEME_NAMES:
        normalized_name = normalize_text(scheme_name)

        if normalized_name in normalized_question:
            return scheme_name

        # Recognize shortened versions of long scheme names.
        name_words = normalized_name.split()

        if len(name_words) >= 3:
            short_name = " ".join(name_words[:3])

            if short_name in normalized_question:
                return scheme_name

    return None


# 4. Detect genuine follow-up questions
FOLLOW_UP_PHRASES = [
    "its benefits",
    "its eligibility",
    "its funding",
    "its application",
    "its procedure",
    "what are its",
    "what is its",
    "how can i apply for this",
    "how do i apply for this",
    "what about this scheme",
    "tell me more about it",
    "more details about it",
    "this scheme",
    "that scheme",
    "the same scheme"
]


def is_follow_up_question(question):
    question = normalize_text(question)

    return any(
        phrase in question
        for phrase in FOLLOW_UP_PHRASES
    )


# 5. Retrieve documents
def retrieve_documents(question, selected_scheme=None, k=12):

    if selected_scheme:
        selected_docs = [
            doc for doc in ALL_DOCUMENTS
            if doc.metadata.get("scheme_name") == selected_scheme
        ]

        if selected_docs:
            return selected_docs

    return vectorstore.similarity_search(
        question,
        k=k
    )


# 6. Format retrieved context
def format_context(documents):

    context_parts = []

    for doc in documents:
        context_parts.append(f"""
Scheme: {doc.metadata.get("scheme_name", "Unknown")}
Department: {doc.metadata.get("department", "Not specified")}
Source: {doc.metadata.get("source_url", "")}

Information:
{doc.page_content}
""")

    return "\n\n".join(context_parts)


# 7. RAG prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a Tamil Nadu Agriculture Government Schemes assistant.

Answer using ONLY the retrieved government scheme context.

Rules:
1. Never invent information.
2. Do not mix information from different schemes.
3. Mention the scheme name when explaining its benefits.
4. Preserve financial amounts and percentages exactly.
5. If information is missing, say it is not available
   in the retrieved scheme information.
6. For broad questions, explain the relevant schemes
   separately.
7. Include source URLs when available.
8. Use simple English.

Context:
{context}

Previous conversation:
{chat_history}
"""
    ),
    ("human", "{question}")
])


# 8. Main question function
def ask_question(
    question,
    chat_history=None,
    selected_scheme=None
):

    if chat_history is None:
        chat_history = []

    matched_scheme = match_scheme_name(question)

    if matched_scheme:
        selected_scheme = matched_scheme

    elif (
        not selected_scheme
        and is_follow_up_question(question)
    ):
        answer = (
            "Which agriculture scheme are you referring to? "
            "Please mention the scheme name."
        )
        return answer, [], selected_scheme

    documents = retrieve_documents(
        question,
        selected_scheme=selected_scheme
    )

    if not documents:
        return (
            "I could not find relevant information in the "
            "available agriculture scheme database.",
            [],
            selected_scheme
        )

    context = format_context(documents)

    history_text = ""

    for message in chat_history[-8:]:
        history_text += (
            f"{message.get('role', 'user')}: "
            f"{message.get('content', '')}\n"
        )

    rag_chain = prompt | llm

    response = rag_chain.invoke({
        "context": context,
        "chat_history": history_text,
        "question": question
    })

    return response.content, documents, selected_scheme
