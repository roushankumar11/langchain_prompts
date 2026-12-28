from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

# model = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
st.header("Research Tool")

user_input = st.text_input("Enter your prompt")

if st.button("Summerize"):
    result = model.invoke(user_input)
    st.write(result.content)
