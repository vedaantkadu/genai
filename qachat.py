from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

#TO ACCESS THE API KEY
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#TO LOAD GEMINI PRO MODEL 
model=genai.GenerativeModel("models/gemini-2.5-pro")
chat=model.start_chat(history=[])

def get_gemini_response(question):
    response=chat.send_message(question,stream=True)
    return response

#initializing the streamlit app
st.set_page_config(page_title="Q&A Demo")
st.header("Q&A Chatbot")

#initializing the session state for the history if it doesn't exist
if "chat_history" not in st.session_state:
    st.session_state['chat_history'] = []

input=st.text_input("Input: ", key="input")
submit=st.button("Ask the Question")

if submit and input:
    response=get_gemini_response(input)
    ##add user query and the response to session chat history
    st.session_state['chat_history'].append(("You",input))
    st.subheader("The Response is")
    for chunk in response:
        st.write(chunk.text)
        st.session_state['chat_history'].append(("Bot", chunk.text))
st.subheader("The chat history is: ")

for role,text in st.session_state['chat_history']:
    st.write(f"{role}:{text}")


