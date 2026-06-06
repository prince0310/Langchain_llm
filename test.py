import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq 
import os

# format prompt
prompt  = ChatPromptTemplate.from_messages(
    [("system", "You are a helpful assistant."),
    ("user", "Question: {question}")]
)

# initialize llm model
os.environ["GROQ_API_KEY"] = ""
llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)




# output parser will convert machine output to string
output_parsers = StrOutputParser()

# order of operations
chain = prompt | llm | output_parsers

# streamlit app
st.title("LangChain Groq Example")
input_text = st.text_input("please enter input text")

if input_text:
    st.write(chain.invoke({"question": input_text}))