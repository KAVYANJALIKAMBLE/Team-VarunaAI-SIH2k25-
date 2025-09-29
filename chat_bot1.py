import streamlit as st

# App title
st.set_page_config(page_title="AI Chatbot Demo", page_icon="🤖", layout="centered")
st.title("🤖 AI-driven Chatbot Prototype")

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display conversation
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Type your message..."):
    # Add user message
    st.session_state["messages"].append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    # Dummy AI response (replace with API call for real AI)
    if "hello" in prompt.lower():
        response = "Hello! 👋 I’m your AI chatbot. How can I help you today?"
    elif "water" in prompt.lower():
        response = "💧 Water data insights: Current groundwater level is stable."
    else:
        response = "🤖 I'm still learning! For now, I can respond to basic queries."

    # Add AI response
    st.session_state["messages"].append({"role": "assistant", "content": response})
    st.chat_message("assistant").markdown(response)
