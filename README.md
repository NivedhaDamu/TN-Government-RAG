# 🌾 Tamil Nadu Government Agriculture Schemes – RAG Chatbot

An AI-powered Retrieval-Augmented Generation (RAG) chatbot that helps users explore Tamil Nadu Government agriculture schemes through natural-language questions.

The chatbot retrieves relevant information from a curated dataset of agriculture schemes and generates answers using an OpenAI language model. It also provides official government source links so users can refer to the original scheme information.

---

## 📌 Project Overview

Finding information about government schemes can sometimes be difficult because details are spread across multiple webpages.

This project aims to simplify that process by building an interactive chatbot that allows users to ask questions about Tamil Nadu Government agriculture schemes in plain English.

Instead of manually searching through government webpages, users can ask questions such as:

- What agriculture schemes are available for farmers?
- What are the benefits of the Seed Multiplication Scheme?
- What is the subsidy available for quality paddy seeds?
- Who is eligible for the Farmers Interest Group scheme?
- How can farmers apply for a particular scheme?
- What documents are required to apply for a scheme?

The chatbot retrieves relevant scheme information and generates an answer based on the available source content.

If the requested information is not available in the retrieved data, the chatbot is designed to communicate that limitation rather than invent an answer.

---

## 🎯 Project Objectives

- Collect agriculture scheme information from the Tamil Nadu Government website.
- Extract and organize scheme details into a structured dataset.
- Identify and retain relevant agriculture-related schemes.
- Build a searchable vector database using FAISS.
- Implement semantic search using OpenAI embeddings.
- Generate context-based answers using an OpenAI LLM.
- Develop an interactive chatbot interface using Streamlit.
- Provide source links for users to verify scheme information.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive chatbot interface |
| LangChain | RAG pipeline orchestration |
| OpenAI GPT-4o-mini | Context-based answer generation |
| OpenAI Embeddings | Convert scheme text into vector representations |
| FAISS | Vector storage and similarity search |
| BeautifulSoup | Extract information from government webpages |
| Requests | Fetch webpage content |
| python-dotenv | Manage environment variables |

---

## 🏗️ System Architecture

The project follows a Retrieval-Augmented Generation architecture.

### Overall Workflow

```text
Tamil Nadu Government Website
          |
          v
      Web Scraping
          |
          v
  Extract Scheme Information
          |
          v
     Data Validation
          |
          v
   Agriculture Data Review
          |
          v
       Data Cleaning
          |
          v
      Text Splitting
          |
          v
    OpenAI Embeddings
          |
          v
   FAISS Vector Database
          |
          v
     User Question
          |
          v
   Semantic Similarity Search
          |
          v
   Retrieve Relevant Chunks
          |
          v
   Retrieved Context + Question
          |
          v
     OpenAI GPT-4o-mini
          |
          v
      Generated Answer
          |
          v
      Streamlit Chatbot
```

### How the RAG Pipeline Works

**1. Data Collection**

Scheme information is collected from the Tamil Nadu Government website using Python, Requests, and BeautifulSoup.

**2. Data Extraction**

The extracted information is organized into structured records containing details such as:

- Scheme name
- Department
- Scheme description
- Benefits
- Eligibility
- Funding information
- Application procedure
- Official source URL

**3. Data Cleaning**

The collected records are reviewed to identify agriculture-related schemes and exclude unrelated or unsuitable records from the working dataset.

**4. Text Splitting**

The cleaned scheme documents are divided into smaller text chunks so that relevant information can be retrieved efficiently.

**5. Embedding Generation**

OpenAI's `text-embedding-3-small` model converts the text chunks into numerical vector representations.

**6. Vector Database Creation**

FAISS stores the generated embeddings and enables similarity-based retrieval.

**7. Information Retrieval**

When a user asks a question, the system searches the FAISS database and retrieves relevant scheme information.

**8. Answer Generation**

The retrieved information is passed to GPT-4o-mini along with the user's question.

The model generates an answer using the retrieved context rather than relying only on its general knowledge.

**9. Chatbot Interface**

Streamlit provides an interactive interface where users can ask questions and view answers with government source links.

---

## 📂 Project Structure

```text
TN Government RAG/
│
├── data/
│   ├── schemes.json
│   ├── schemes.txt
│   ├── scheme_links.csv
│   ├── agriculture_schemes.txt
│   ├── agriculture_scheme_details.txt
│   ├── agriculture_review.csv
│   ├── tn_agriculture_schemes_reviewed.csv
│   ├── clean_agriculture_schemes.json
│   └── clean_agriculture_schemes.txt
│
├── vectorstore/
│   └── tn_schemes_faiss/
│
├── scraper.py
├── validate_data.py
├── inspect_schemes.py
├── inspect_agriculture_details.py
├── create_review_file.py
├── clean_agriculture_data.py
├── build_vectorstore.py
├── test_retrieval.py
├── rag_chain.py
├── streamlit_app.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

### Important Files

| File | Description |
|---|---|
| `scraper.py` | Scrapes scheme information from the government website |
| `validate_data.py` | Validates the extracted scheme data |
| `inspect_schemes.py` | Identifies potential agriculture-related schemes |
| `inspect_agriculture_details.py` | Inspects extracted agriculture scheme details |
| `create_review_file.py` | Creates a file for reviewing scheme records |
| `clean_agriculture_data.py` | Creates the cleaned agriculture dataset |
| `build_vectorstore.py` | Generates embeddings and builds the FAISS database |
| `test_retrieval.py` | Tests semantic retrieval from the vector database |
| `rag_chain.py` | Contains retrieval logic and LLM-based answer generation |
| `streamlit_app.py` | Runs the interactive chatbot |
| `requirements.txt` | Lists the Python dependencies |
| `.env` | Stores the OpenAI API key |

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

Make sure you have:

- Python 3.10 or above
- pip
- An OpenAI API key
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate to the project folder:

```bash
cd "TN Government RAG"
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the OpenAI API Key

Create a `.env` file in the project root directory.

Add your API key:

```env
OPENAI_API_KEY=your_openai_api_key
```

**Important:** Never share your actual API key or upload your `.env` file to GitHub.

### Step 6: Build the Vector Database

If the FAISS database is not included in the repository, generate it using:

```bash
python build_vectorstore.py
```

This creates the vector database using the cleaned agriculture scheme dataset.

### Step 7: Run the Chatbot

```bash
streamlit run streamlit_app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

You can now start asking questions about agriculture schemes.

---

## 💡 Sample Questions

Try asking the chatbot:

**General Scheme Information**
- What agriculture schemes are available for farmers?
- What financial assistance schemes are available?

**Scheme Benefits**
- What are the benefits of the Seed Multiplication Scheme?
- What are the benefits of the Farmers Interest Group scheme?

**Subsidy Information**
- What is the subsidy for quality paddy seeds?
- What is the subsidy available for certified maize seeds?

**Eligibility**
- Who is eligible for the Seed Multiplication Scheme?
- What are the eligibility criteria for the Farmers Interest Group scheme?

**Missing Information**
- What documents are required to apply for the Quality Paddy Seed Distribution scheme?

The chatbot should indicate when the requested information is unavailable in the retrieved scheme content.

---

## ✨ Key Features

### 1. Natural Language Interaction
Users can ask questions in plain English without knowing the exact scheme name or navigating multiple webpages.

### 2. Semantic Search
FAISS retrieves relevant information based on the meaning of the user's question rather than depending only on exact keyword matches.

### 3. Context-Based Answers
The LLM generates responses using the information retrieved from the government scheme dataset.

### 4. Follow-Up Questions
Users can ask additional questions about a previously discussed scheme, such as its benefits or eligibility.

### 5. Source References
The chatbot provides official government source URLs to help users verify the information.

### 6. Missing Information Handling
When information is unavailable in the retrieved context, the chatbot is instructed to communicate that limitation instead of making unsupported claims.

---

## 📊 Project Dataset and Results

The initial scraping process collected information about 131 government schemes.

After reviewing and filtering the records, the working agriculture dataset contains:

| Metric | Result |
|---|---:|
| Initially scraped schemes | 131 |
| Reviewed agriculture-related records | 67 |
| Retained valid records | 17 |
| Documents created for vectorization | 17 |
| Text chunks generated | 73 |
| Vector database | FAISS |

The cleaned dataset was used to generate embeddings and create the final agriculture scheme vector database.

---

## 🧪 Testing and Validation

The RAG pipeline was tested using questions covering different types of scheme information.

| Test Scenario | Expected Behaviour |
|---|---|
| Scheme benefits | Retrieve and explain relevant benefits |
| Subsidy information | Return the available subsidy details |
| Eligibility | Retrieve eligibility information |
| Follow-up questions | Maintain the context of the selected scheme |
| Missing information | Clearly indicate that the information is unavailable |
| Source references | Display the relevant government source URL |

The retrieval pipeline was tested independently before integrating it into the Streamlit application.

---

## 🔐 Environment and Security

The project uses an OpenAI API key for embedding generation and answer generation.

The API key is stored in a local `.env` file and loaded using `python-dotenv`.

Make sure the following entries are included in `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

Do not commit API keys, credentials, or other sensitive configuration files.

---

## ⚠️ Limitations

- The chatbot currently works with a reviewed subset of agriculture-related scheme records, not the complete set of Tamil Nadu Government schemes.
- Answer accuracy depends on the quality and completeness of the extracted scheme information.
- Some source records may contain incomplete or incorrectly associated descriptions and require further verification.
- The chatbot may not be able to answer questions about documents, application deadlines, or procedures when those details are absent from the dataset.
- Scheme information can change. Users should verify important details with the official government department before applying.

---

## 🚀 Future Enhancements

Potential improvements include:

- Expand the dataset to cover more government departments and schemes.
- Improve the validation of scraped scheme information.
- Add Tamil-language question answering.
- Add multilingual support.
- Improve retrieval using metadata filtering and reranking.
- Add PDF downloads and document references.
- Deploy the chatbot online so farmers can access it easily.
- Add more detailed application guidance using verified government sources.

---

## 🌐 Data Source

**Tamil Nadu Government Official Website**

https://www.tn.gov.in/

The scheme information used in this project is collected from the official Tamil Nadu Government website.

---

## 👩‍💻 Author

Developed as a Generative AI / RAG learning project.

---

## 📄 Disclaimer

This project is developed for educational and demonstration purposes.

It is not an official Tamil Nadu Government application or service. The chatbot's responses are based on the scheme information available in its dataset and may not reflect the latest government updates.

Always refer to the official Tamil Nadu Government website or the concerned department for the latest and authoritative information.

---

⭐ If you find this project useful, feel free to explore the code and suggest improvements!
