import os
import streamlit as st
from dotenv import load_dotenv
from langchain_community.llms import Ollama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# --- SETUP ---
load_dotenv()

# LangSmith / Tracing Setup
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "Q&A Chatbot With OLLAMA"

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Pro Q&A ChatBot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS ---
st.markdown("""
<style>
    html, body, [class*="st-"] { font-family: 'Inter', sans-serif; }
    .stApp { background-color: #f0f2f6; }
    h1 { text-align: center; color: #1e293b; font-weight: 700; }
    .stChatMessage { border-radius: 0.75rem; padding: 1rem; }
    div[data-testid="stChatMessage"]:has(span[data-testid="chat-avatar-user"]) {
        background-color: #dbeafe; border: 1px solid #bfdbfe;
    }
    div[data-testid="stChatMessage"]:has(span[data-testid="chat-avatar-assistant"]) {
        background-color: #fef9c3; border: 1px solid #fde68a;
    }
    .footer { text-align: center; padding: 10px; font-size: 14px; color: #64748b; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# --- PROMPT TEMPLATE ---
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Be precise and clear."),
    ("user", "Question: {question}")
])


# --- RESPONSE GENERATOR ---
@st.cache_resource(show_spinner=False)
def init_chain(model_name: str, temperature: float):
    """Initialize the LangChain pipeline once per session."""
    llm = Ollama(model=model_name, temperature=temperature)
    output_parser = StrOutputParser()
    return prompt | llm | output_parser


def generate_response(chain, question: str, max_tokens: int):
    try:
        answer = chain.invoke({"question": question})
        return answer[:max_tokens]  # enforce token length safety
    except Exception as e:
        return f"⚠️ Error: {str(e)}"


# --- SIDEBAR CONFIG ---
with st.sidebar:
    st.header("⚙️ Configuration")
    selected_model = st.selectbox("Choose Ollama Model", ["gemma:2b", "llama3", "mistral", "phi3"])
    temperature = st.slider("🌡️ Temperature", 0.0, 1.0, 0.7, step=0.05)
    max_tokens = st.slider("📝 Max Tokens", 50, 500, 200, step=10)

    if st.button("🔄 Reset Chat"):
        st.session_state.messages = []

    st.info("Adjust creativity (temperature) and max response length (tokens).")


# --- MAIN APP ---
st.title("🤖 Pro Q&A ChatBot")
st.markdown("<p style='text-align:center;color:#475569;'>Ask me anything. Powered by Ollama + LangChain.</p>", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hi! How can I help you today?"}]

# Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🧑" if msg["role"] == "user" else "🤖"):
        st.markdown(msg["content"])

# Handle input
if user_input := st.chat_input("Type your question here..."):
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user", avatar="🧑"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            chain = init_chain(selected_model, temperature)
            response = generate_response(chain, user_input, max_tokens)
            st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})


# --- FOOTER ---
st.markdown('<div class="footer">Made with ❤️ by Shivam</div>', unsafe_allow_html=True)
