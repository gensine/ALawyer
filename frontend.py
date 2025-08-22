#step1 : upload pdf fundtionality 
import streamlit as st
uploaded_file=st.file_uploader("upload PDF ",type="pdf",accept_multiple_files=False)

user_query= st.text_area("enter your prompt ", height=150,placeholder="ask anything")
ask_question = st.button("ASK LAWYER")
if ask_question:
    if uploaded_file:
        st.chat_message("user").write(user_query)

        fixed_response="hio this is a fixed response"
        st.chat_message("AI LAWYER ").write(fixed_response)
    else:
        st.error("kindly upload a pdf first")