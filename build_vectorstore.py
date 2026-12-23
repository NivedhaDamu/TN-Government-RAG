
import os
import json
import ast

from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

# Load API key
load_dotenv()

# File paths
INPUT_FILE = "data/clean_agriculture_schemes.json"
VECTORSTORE_PATH = "vectorstore/tn_schemes_faiss"

print("=" * 60)
print("BUILDING AGRICULTURE SCHEME VECTOR DATABASE")
print("=" * 60)

# Step 1: Load clean scheme data
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    schemes = json.load(file)

print(f"\nTotal clean schemes loaded: {len(schemes)}")


# Step 2: Convert scheme details into readable text
def format_scheme_details(details):
    if isinstance(details, dict):
        return "\n".join(
            f"{key}: {value}"
            for key, value in details.items()
        )

    if isinstance(details, str):
        # Some CSV records contain a serialized dictionary.
        try:
            parsed = json.loads(details)
            if isinstance(parsed, dict):
                return format_scheme_details(parsed)
        except (json.JSONDecodeError, TypeError):
            pass

        try:
            parsed = ast.literal_eval(details)
            if isinstance(parsed, dict):
                return format_scheme_details(parsed)
        except (ValueError, SyntaxError):
            pass

        return details

    return str(details) if details else ""


# Step 3: Create LangChain documents
documents = []

for scheme in schemes:
    scheme_name = scheme.get("scheme_name", "Unknown Scheme")
    department = scheme.get("department", "Not specified")
    source_url = scheme.get("source_url", "")

    details_text = format_scheme_details(
        scheme.get("scheme_details", "")
    )

    content = f"""
Scheme Name: {scheme_name}

Department: {department}

Scheme Details:
{details_text}

Source URL: {source_url}
"""

    document = Document(
        page_content=content,
        metadata={
            "scheme_name": scheme_name,
            "department": department,
            "source_url": source_url
        }
    )

    documents.append(document)

print(f"Documents created: {len(documents)}")


# Step 4: Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=150
)

chunks = text_splitter.split_documents(documents)

print(f"Total chunks created: {len(chunks)}")


# Step 5: Create embeddings
print("\nGenerating embeddings...")

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


# Step 6: Build FAISS vector database
print("\nCreating FAISS vector database...")

vectorstore = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)


# Step 7: Save vector database
os.makedirs("vectorstore", exist_ok=True)

vectorstore.save_local(VECTORSTORE_PATH)

print("\n" + "=" * 60)
print("AGRICULTURE VECTOR DATABASE CREATED SUCCESSFULLY!")
print("=" * 60)

print(f"Total schemes: {len(schemes)}")
print(f"Total documents: {len(documents)}")
print(f"Total chunks: {len(chunks)}")
print(f"Saved location: {VECTORSTORE_PATH}")
