import streamlit as st
from plant_data import PLANTS, get_plant_answer

st.set_page_config(
    page_title="PlantCare AI Chatbot",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp { background: #f5faf5; }
    [data-testid="stSidebar"] { background: #eaf4eb; }
    .hero {
        background: linear-gradient(120deg, #174b32, #3f8b5c);
        padding: 2rem;
        border-radius: 18px;
        color: white;
        margin-bottom: 1rem;
    }
    .hero h1 { color: white; margin-bottom: .3rem; }
    .hero p { color: #e5f4e8; margin-bottom: 0; }
    .plant-card {
        background: white;
        border: 1px solid #dcebdd;
        border-radius: 14px;
        padding: 1rem;
        min-height: 145px;
        margin-bottom: .7rem;
    }
    .small-note { color: #637568; font-size: .85rem; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🌱 PlantCare Assistant</h1>
    <p>Your friendly plant-care helper — ask about watering, sunlight, soil, and common plant problems.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("🌿 PlantCare")
    st.write("A simple plant-care chatbot that works without an API key.")
    st.divider()
    st.subheader("Try asking")
    suggestions = [
        "How often should I water Aloe Vera?",
        "Why are my plant leaves yellow?",
        "What sunlight does a Peace Lily need?",
        "My plant is wilting. What should I do?",
        "How can I prevent pests?"
    ]
    for question in suggestions:
        if st.button(question, use_container_width=True):
            st.session_state.pending_question = question
    st.divider()
    st.caption("This chatbot uses built-in rules and plant-care information. It is not connected to an online AI model.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! 👋 I'm PlantCare. Ask me about your plant, watering, sunlight, soil, or leaf problems."}
    ]

# Chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🌱" if message["role"] == "assistant" else "🙂"):
        st.markdown(message["content"])

# Handle sidebar suggestion
pending = st.session_state.pop("pending_question", None)
prompt = st.chat_input("Ask a plant-care question...")
if pending:
    prompt = pending

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🙂"):
        st.markdown(prompt)

    answer = get_plant_answer(prompt)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant", avatar="🌱"):
        st.markdown(answer)

st.divider()
st.subheader("🪴 Popular plant care guides")
columns = st.columns(3)
emoji = ["🌵", "🍃", "🪴", "🌼", "🌿", "🌱"]
for index, plant in enumerate(PLANTS):
    with columns[index % 3]:
        st.markdown(f"""
        <div class="plant-card">
            <div style="font-size:1.7rem">{emoji[index % len(emoji)]}</div>
            <b>{plant['name']}</b>
            <p class="small-note">☀️ {plant['light']}</p>
        </div>
        """, unsafe_allow_html=True)

st.caption("🌱 PlantCare gives general educational guidance. Check your plant's specific needs and local growing conditions.")
