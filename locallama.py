from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

# Set OpenAI API key if available
api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    os.environ["OPENAI_API_KEY"] = api_key



# Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please response to the user queries"),
        ("user", "Question :{question}"),
    ]
)


#streamlit app

st.title("Langchain Demo with Local Llama API")
input_text= st.text_input("Search the topic u want")

# Local Llama LLm

llm= Ollama(model="llama3")
output_parser = StrOutputParser()
chain= prompt | llm | output_parser


if input_text:
    st.write(chain.invoke({"question": input_text}))


