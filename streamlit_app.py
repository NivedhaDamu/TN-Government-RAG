
import streamlit as st

from rag_chain import ask_question


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TN Government Scheme Assistant",
    page_icon="🏛️",
    layout="centered"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    text-align: center;
    color: #16834A;
    font-size: 32px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 15px;
}

.info-box {
    background-color: #EAF5EE;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🏛️ TN Scheme Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Tamil Nadu Government Schemes | AI-powered Assistant'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

st.markdown("""
<div class="info-box">
    <b>Welcome!</b><br>
    Ask questions about Tamil Nadu government schemes,
    eligibility, benefits and application procedures.
</div>
""", unsafe_allow_html=True)


# ==========================================
# 4. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_scheme" not in st.session_state:
    st.session_state.selected_scheme = None

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("📚 About")

    st.write(
        "This chatbot uses Retrieval Augmented Generation "
        "(RAG) to answer questions using government scheme data."
    )

    st.divider()

    st.subheader("Technology")

    st.write("🔹 LangChain")
    st.write("🔹 OpenAI Embeddings")
    st.write("🔹 FAISS Vector Database")
    st.write("🔹 ChatOpenAI")
    st.write("🔹 Streamlit")

    st.divider()

    st.markdown(
        "[Tamil Nadu Government Website](https://www.tn.gov.in/)"
    )

    if st.session_state.selected_scheme:

        st.divider()

        st.subheader("Current Scheme")

        st.info(st.session_state.selected_scheme)

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.selected_scheme = None
        st.session_state.pending_question = None

        st.rerun()


# ==========================================
# 6. EXAMPLE QUESTIONS
# ==========================================

st.subheader("💡 Try asking")

examples = [
    "What schemes are available for students?",
    "What benefits are available for farmers?",
    "What schemes support unemployed youth?"
]

columns = st.columns(3)

for index, example_question in enumerate(examples):

    with columns[index]:

        if st.button(
            example_question,
            key=f"example_{index}",
            use_container_width=True
        ):

            st.session_state.pending_question = example_question


# ==========================================
# 7. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:

                with st.expander("📚 View Government Sources"):

                    for source in sources:

                        st.write(
                            f"**Scheme:** {source['scheme_name']}"
                        )

                        st.write(
                            f"**Department:** {source['department']}"
                        )

                        if source.get("source_url"):

                            st.markdown(
                                f"[View Official Source]"
                                f"({source['source_url']})"
                            )

                        st.divider()


# ==========================================
# 8. HANDLE USER QUESTION
# ==========================================

question = st.chat_input(
    "Ask anything about Tamil Nadu government schemes..."
)

if st.session_state.pending_question:

    question = st.session_state.pending_question

    st.session_state.pending_question = None


if question:

    question = question.strip()

    if question:

        # Save the current scheme before processing.
        current_scheme = st.session_state.selected_scheme

        # Pass previous conversation messages to the backend.
        chat_history = st.session_state.messages.copy()

        # Display user message.
        with st.chat_message("user"):

            st.markdown(question)

        # Generate assistant response.
        with st.chat_message("assistant"):

            with st.spinner(
                "Searching government scheme information..."
            ):

                try:

                    answer, retrieved_docs, updated_selected_scheme = (
                        ask_question(
                            question=question,
                            chat_history=chat_history,
                            selected_scheme=current_scheme
                        )
                    )

                    # Update scheme only when backend returns one.
                    if updated_selected_scheme:

                        st.session_state.selected_scheme = (
                            updated_selected_scheme
                        )

                    else:

                        st.session_state.selected_scheme = current_scheme

                    st.markdown(answer)

                    # ----------------------------------
                    # PREPARE SOURCE INFORMATION
                    # ----------------------------------

                    sources = []

                    seen_sources = set()

                    for doc in retrieved_docs:

                        scheme_name = doc.metadata.get(
                            "scheme_name",
                            "Unknown"
                        )

                        department = doc.metadata.get(
                            "department",
                            "Not specified"
                        )

                        url = doc.metadata.get(
                            "source_url",
                            ""
                        )

                        source_key = (scheme_name, url)

                        if source_key not in seen_sources:

                            seen_sources.add(source_key)

                            sources.append({
                                "scheme_name": scheme_name,
                                "department": department,
                                "source_url": url
                            })

                    # ----------------------------------
                    # DISPLAY SOURCES
                    # ----------------------------------

                    if sources:

                        with st.expander(
                            "📚 View Government Sources"
                        ):

                            for source in sources:

                                st.write(
                                    f"**Scheme:** "
                                    f"{source['scheme_name']}"
                                )

                                st.write(
                                    f"**Department:** "
                                    f"{source['department']}"
                                )

                                if source["source_url"]:

                                    st.markdown(
                                        f"[View Official Source]"
                                        f"({source['source_url']})"
                                    )

                                st.divider()

                    # ----------------------------------
                    # SAVE SCHEME METADATA
                    # ----------------------------------

                    scheme_names = list(dict.fromkeys(
                        doc.metadata.get("scheme_name")
                        for doc in retrieved_docs
                        if doc.metadata.get("scheme_name")
                    ))

                    # ----------------------------------
                    # SAVE CHAT HISTORY
                    # ----------------------------------

                    st.session_state.messages.append({
                        "role": "user",
                        "content": question
                    })

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                        "scheme_names": scheme_names
                    })

                except Exception as error:

                    error_message = (
                        "Sorry, something went wrong while "
                        "processing your question. "
                        "Please try again.\n\n"
                        f"Error: {error}"
                    )

                    st.error(error_message)

                    st.session_state.messages.append({
                        "role": "user",
                        "content": question
                    })

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message,
                        "sources": [],
                        "scheme_names": []
                    })
