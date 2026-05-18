
import streamlit as st

st.title("Contoh Program Streamlit!")
with st.form("my_form"):
    name = st.text_input("Nama Lengkap")
    jenis_kelamin = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
    submit_button = st.form_submit_button("Kirim")