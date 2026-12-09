import streamlit as st
from groq import Groq
st.title("Summarize")
client = Groq(api_key=st.secrets["api_key"])
text = st.text_area("Enter your text")
if st.button("Summarize"):
    if len(text.split()) < 10:
        st.warning("Text is short")
    else:
        with st.spinner("summarizing...."):
            response = client.chat.completions.create(model="openai/gpt-oss-120b",messages=[{"role":"system","content":"you are a helpful assistant summarize the text in the same language in 5 or 8 sentences"} ,{"role":"user", "content":text}])
            st.success(response.choices[0].message.content)
