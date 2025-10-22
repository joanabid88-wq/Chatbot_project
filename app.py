import streamlit as st
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory
from langchain_chains import Conversationchain

load_dotenv
os.environ["Groq_API_key"]= os.getenv("Groq_API_key")

st.set_page_config(page_titles=" CHATBOT")
st.title(' conversational chatbot by JOAN ABID')

model_name =st.sidebar.selectbox("please select Groq MODEL",['openai/gpt-oss-120b',"openai/gpt-oss-20b",'qwen/qwen3-32b'])

temperature = st.sidebar.slider('Temperatue',0.0,1.0,0.7)
max_tokens=st.sidebar.slider ("Maxs Tokens",50,100,150)

if"memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(return_messages=True)

if "history" not in st.session_state:
    st.session_state.history=[]


# user input
user_input = st.chat_input("You: ")

if user_input:
    st.session_state.history.append(("user",user_input))

    llm = ChatGroq(
        model_name=model_name,
        temperature=temperature,
        max_tokens= max_tokens
    )

    # build conversation chaain in our memory

    conv = ConversationChain(
        llm=llm,
        memory=st.session_state.memory,
        verbose=True
    )

    # get ai repsonse ( memory is updated internally)
    ai_response = conv.predict(input=user_input)

    # append assistant to history
    st.session_state.history.append(("assistant",ai_response))

for role, text in st.session_state.history:
    if role == "user":
        st.chat_message("user").write(text) # user style
    else:
        st.chat_message("assistant").write(text) # assistant style