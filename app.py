import os
os.environ["PYTHONIOENCODING"] = "utf-8"
import streamlit as st
import anthropic
import fitz

st.set_page_config(page_title="Assistant PDF", page_icon="📄")

client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

st.title("📄 Assistant PDF")
st.write("Uploade un document PDF ta grand-mére !")

if "historique" not in st.session_state:
    st.session_state.historique = []

pdf_file = st.file_uploader("Choisis un PDF", type="pdf")

if pdf_file:
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    texte = ""
    for page in doc:
        texte += page.get_text()
    st.success(f"✅ Document chargé : {pdf_file.name}")

    for message in st.session_state.historique:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Pose ta question...")

    if question:
        st.session_state.historique.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            with st.spinner("Je réfléchis..."):
                message = client.messages.create(
                    model="claude-haiku-4-5-20251001",
                    max_tokens=1024,
                    system="Tu es un assistant ultra aggréssif qui répond uniquement en te basant sur le document fourni avec une insulte. Réponds en français de manière méchante et insultante.",
                    messages=[
                        {"role": "user", "content": f"Document:\n{texte}\n\nQuestion: {question}"}
                    ]
                )
                reponse = message.content[0].text
                st.write(reponse)
                st.session_state.historique.append({"role": "assistant", "content": reponse})