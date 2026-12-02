import streamlit as st
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

st.set_page_config(
    page_title="Humanitarian Report Search Assistant",
    page_icon="📘",
    layout="wide"
)

st.title("📘 Humanitarian Report Search Assistant")
st.write(
    "Search information inside the UNDP Poverty Report and the IOM Migration Report."
)

with st.expander("📖 Example Questions (Click to expand)"):

    st.markdown("""
    - What is multidimensional poverty?
    - How many people live in multidimensional poverty?
    - What causes migration?
    - What are migration pathways?
    - How does poverty affect children?
    - How many times does migration appear?
    - How many times does poverty appear?
    - How many times does UNDP appear?
    """)

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_resource
def load_index():
    return faiss.read_index("data/vector_store/reports.index")

@st.cache_data
def load_chunks():
    with open("data/vector_store/chunks.pkl", "rb") as f:
        return pickle.load(f)

model = load_model()
index = load_index()
chunks = load_chunks()

question = st.text_input(
    "🤔 What would you like to search?",
    placeholder="Type your question here..."
)

st.caption(
    "Ask anything about poverty, migration, statistics, or keyword frequency inside the reports."
)

if st.button("Search") and question:

    question_lower = question.lower()

    # Count feature
    if "how many times" in question_lower:

        words = question_lower.split()

        keyword = words[-2] if words[-1] == "appear?" else words[-1]

        keyword = keyword.replace("?", "")

        results = {}
        total_count = 0

        for chunk in chunks:

            source = chunk["source"]

            count = chunk["text"].lower().count(
                keyword.lower()
            )

            if source not in results:
                results[source] = 0

            results[source] += count
            total_count += count

        st.subheader("Keyword Statistics")

        for source, count in results.items():
            st.write(
                f"📄 {source}: {count} times"
            )

        st.success(
            f"Total occurrences of '{keyword}': {total_count}"
        )

        st.stop()

    question_embedding = model.encode([question])

    distances, indices = index.search(
        np.array(question_embedding),
        k=3
    )

    st.subheader("Top Results")

    for i, idx in enumerate(indices[0], start=1):

        with st.expander(f"Result {i}", expanded=(i == 1)):

            chunk = chunks[idx]

            st.markdown(
                f"📄 **Source:** {chunk['source']}"
            )

            st.write(chunk["text"])

        st.divider()