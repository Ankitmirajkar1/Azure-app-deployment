import streamlit as st
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

# 1. Load environment variables from .env
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

# 2. App Configuration
st.set_page_config(page_title="Groq Quickstart", page_icon="⚡")
st.title("⚡ Groq-Powered AI Assistant")

# 3. Initialize the Model
# You can change the model_name to "llama3-70b-8192" for higher reasoning
llm = ChatGroq(
    temperature=0, 
    groq_api_key=groq_api_key, 
    model_name="openai/gpt-oss-120b"
)

# 4. Simple UI for User Input
user_question = st.text_input("Ask me anything:", placeholder="How do I bake a sourdough bread?")

if user_question:
    with st.spinner("Thinking..."):
        try:
            # Wrap the input in a message object
            messages = [HumanMessage(content=user_question)]
            
            # Get the response
            response = llm.invoke(messages)
            
            # Display the result in a nice box
            st.info("**Response:**")
            st.write(response.content)
            
        except Exception as e:
            st.error(f"An error occurred: {e}")