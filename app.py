import streamlit as st

# Importa os outros apps
from produtos import main as produtos_app
from f1 import main as f1_app

st.title("Aplicação Web Principal")

menu = st.sidebar.selectbox("Escolha a aplicação:", ["Produtos", "Fórmula 1"])

if menu == "Produtos":
    produtos_app()  # chama a função main do produtos.py
elif menu == "Fórmula 1":
    f1_app()        # chama a função main do f1.py
