from google import genai
import streamlit as st

client = genai.Client(
    api_key="YOUR_API_KEY"
)

st.title("🤖 Gemini Chatbot")

question = st.text_input("Ask Gemini")

if st.button("Send"):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )

    st.write(response.text)
  