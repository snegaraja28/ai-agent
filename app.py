import streamlit as st
from agent import AIAgent
 
# Page configuration
st.set_page_config(
    page_title="AI Chatbot Agent",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)
 
# Custom CSS for better UI
st.markdown("""
    <style>
        .chat-message {
            padding: 1rem;
            margin: 0.5rem 0;
            border-radius: 0.5rem;
        }
        .user-message {
            background-color: #e3f2fd;
            text-align: right;
            margin-left: 20%;
        }
        .bot-message {
            background-color: #f5f5f5;
            margin-right: 20%;
        }
        .source-badge {
            display: inline-block;
            padding: 0.25rem 0.5rem;
            background-color: #4CAF50;
            color: white;
            border-radius: 0.25rem;
            font-size: 0.75rem;
            margin-top: 0.5rem;
        }
        .title-section {
            text-align: center;
            padding: 2rem 0;
        }
    </style>
""", unsafe_allow_html=True)
 
# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = AIAgent()
 
if 'messages' not in st.session_state:
    st.session_state.messages = []
 
# Header
st.markdown("""
    <div class="title-section">
        <h1>🤖 AI Chatbot Agent</h1>
        <p><em>Your friendly AI assistant powered by open-source models</em></p>
    </div>
""", unsafe_allow_html=True)
 
# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.agent.clear_history()
        st.success("✅ Conversation cleared!")
        st.rerun()
    
    st.divider()
    
    st.subheader("ℹ️ About This Chatbot")
    st.write("""
    **Powered By:**
    - 🤖 FLAN-T5 Small (Text generation)
    - 📚 NLTK (Text processing)
    - 🏠 Runs locally (no cloud API)
    
    **Features:**
    - ✅ Context-aware responses
    - ✅ Conversation history
    - ✅ Instant knowledge base
    - ✅ 100% Free & Open Source
    """)
    
    st.divider()
    
    st.subheader("💡 Example Questions")
    examples = [
        "What is artificial intelligence?",
        "How can I learn Python?",
        "Tell me a programming tip",
        "What is machine learning?",
        "How does deep learning work?",
        "What are neural networks?",
    ]
    for example in examples:
        if st.button(example, use_container_width=True, key=example):
            st.session_state.messages.append({
                "role": "user",
                "content": example
            })
            st.rerun()
 
# Main chat interface
st.markdown("### 💬 Chat")
 
# Display conversation history
message_container = st.container()
 
with message_container:
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(
                f"""<div class="chat-message user-message">
                    <strong>You:</strong><br>{message['content']}
                </div>""",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""<div class="chat-message bot-message">
                    <strong>🤖 Agent:</strong><br>{message['content']}
                    <div class="source-badge">{message.get('source', 'Response')}</div>
                </div>""",
                unsafe_allow_html=True
            )
 
# Input section at bottom
st.divider()
 
col1, col2 = st.columns([5, 1])
 
with col1:
    user_input = st.text_input(
        "Your message:",
        placeholder="Type your question here...",
        label_visibility="collapsed"
    )
 
with col2:
    send_button = st.button("📤 Send", use_container_width=True)
 
# Process input when button is clicked or Enter is pressed
if send_button and user_input.strip():
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    
    # Get agent response
    with st.spinner("🤔 Agent is thinking..."):
        response, source = st.session_state.agent.process_input(user_input)
    
    # Add bot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "source": source
    })
    
    st.rerun()
 
# Footer
st.divider()
st.markdown("""
    <center>
        🔓 <b>Open-source AI</b> • No API keys required • Privacy-first processing<br>
        <small>All conversations stay on your device</small>
    </center>
""", unsafe_allow_html=True)
 