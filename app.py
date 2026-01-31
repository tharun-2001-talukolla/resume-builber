import streamlit as st
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Tharun's Portfolio",
    page_icon="🤖",
    layout="wide",
)

# --- CUSTOM STYLING (To make it attractive) ---
st.markdown("""
    <style>
    .small-font { font-size:14px !important; color: #666; }
    .highlight { background-color: #f0f2f6; padding: 5px 10px; border-radius: 5px; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (PROFILE & CONTACT) ---
with st.sidebar:
    if os.path.exists("profile.jpg"):
        st.image("profile.jpg", width=150)
    else:
        st.warning("⚠ Please save your photo as 'profile.jpg'")

    st.markdown("### 📞 Contact Info")
    st.write("📱 9392617311")
    st.write("📧 talukollatharun24@gmail.com")
    st.write("📍 Warangal, Telangana")
    
    st.divider()
    
    st.markdown("### 🔗 Socials")
    st.markdown("[LinkedIn Profile](https://www.linkedin.com/in/talukolla-tharun-85b290251)")
    st.markdown("[GitHub Profile](https://github.com/tharun-2001-talukolla)")
    
    st.divider()
    
    # Simple Resume Download Button (Placeholder)
    with open("app.py", "rb") as file:
        st.download_button(
            label="📄 Download Resume",
            data=file,
            file_name="Tharun_CV.pdf",
            mime="application/pdf",
            help="Upload your actual PDF to enable this!"
        )

# --- MAIN HERO SECTION ---
col1, col2 = st.columns([3, 1])
with col1:
    st.title("Talukolla Tharun")
    st.markdown("### 🤖 AI Researcher | Medical LLM Specialist")
    st.info("""
    **Current Focus:** Developing **Retrieval-Augmented Generation (RAG)** systems for **Medical LLMs** to improve healthcare diagnostics.
    Currently working on domain-specific language models at **NIT Warangal**.
    """)

# --- WORK EXPERIENCE (NEW SECTION) ---
st.header("💼 Experience")

st.subheader("Research Intern | National Institute of Technology (NIT) Warangal")
st.write("**Guide:** Dr. Chanchal Suman | *Dec 2025 - Present*")
st.markdown("""
- **Domain:** Natural Language Processing (NLP) & Medical AI.
- **Key Project:** Building a **Medical Question-Answering System** using **RAG** (Retrieval-Augmented Generation).
- **Tech:** Fine-tuning Large Language Models (LLMs) on clinical datasets, LangChain, FAISS Vector DB.
""")

st.divider()

# --- SKILLS (UPDATED WITH LLMS) ---
st.header("🛠 Technical Skills")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🧠 Generative AI & NLP")
    st.markdown("""
    - **Architectures:** LLMs (Llama, Mistral), Transformers, BERT.
    - **Techniques:** RAG (Retrieval-Augmented Generation), Prompt Engineering, Fine-tuning (LoRA/QLoRA).
    - **Medical AI:** Clinical Entity Recognition, Medical QA Systems.
    """)

with col2:
    st.markdown("#### 💻 Core Stack")
    st.markdown("""
    - **Languages:** Python, SQL, C++.
    - **Libraries:** LangChain, Hugging Face, TensorFlow, Keras, PyTorch.
    - **Data Ops:** NumPy, Pandas, Vector Databases (FAISS, ChromaDB).
    """)

st.divider()

# --- PROJECTS ---
st.header("🚀 Key Projects")

# Project 1: Medical RAG (New)
st.subheader("1. Medical QA Bot with RAG")
st.markdown("**Tech:** *LangChain, OpenAI/Llama, FAISS*")
st.write("Developing a system that retrieves accurate medical knowledge from textbooks to answer clinical queries, reducing hallucinations in LLMs.")

# Project 2: Potato Disease
st.subheader("[2. Potato Disease Classification (CNN)](https://github.com/tharun-2001-talukolla/potato-plant-disease-using-cnn)")
st.markdown("**Tech:** *TensorFlow, Keras, Streamlit*")
st.write("Built a CNN model to classify potato leaf diseases with high accuracy and deployed it as a web app.")

# Project 3: Movie Recommendation
st.subheader("[3. Movie Recommendation System](https://github.com/tharun-2001-talukolla/-movie-recommendation-system)")
st.markdown("**Tech:** *Cosine Similarity, Pandas*")
st.write("Designed a content-based recommendation engine suggesting movies based on plot keywords and genres.")

st.divider()

# --- EDUCATION ---
st.header("🎓 Education")
st.markdown("**M.Sc. Computer Science (AI)** | *Central University of Rajasthan* | **CGPA: 7.10**")
st.markdown("**B.Sc. Computer Science** | *Kakatiya University* | **CGPA: 7.0**")