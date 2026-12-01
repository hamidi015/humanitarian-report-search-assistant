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

st.info("""
Example Questions:

• What is multidimensional poverty?

• How many people live in multidimensional poverty?

• What causes migration?

• What are migration pathways?

• How does poverty affect children?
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
    "Ask a question",
    placeholder="What is multidimensional poverty?"
)

if st.button("Search") and question:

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