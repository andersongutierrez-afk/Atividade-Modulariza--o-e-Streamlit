import streamlit as st
from backend.cadastrar_produto import cadastrar
from backend.listar_produtos import listar
from backend.atualizar_produtos import atualizar
from backend.deletar_produtos import deletar



def main():
    st.title("Sistema de Produtos")

    menu = st.selectbox("Escolha:", ["Cadastrar", "Listar", "Atualizar", "Deletar"])

    if menu == "Cadastrar":
        nome = st.text_input("Nome")
        preco = st.number_input("Preço", min_value=0.0, step=0.5)
        estoque = st.number_input("Estoque", min_value=0, step=1)
        if st.button("Salvar"):
            cadastrar(nome, preco, estoque)
            st.write("Produto cadastrado.")

    elif menu == "Listar":
        dados = listar()
        st.table(dados)

    elif menu == "Atualizar":
        dados = listar()
        ids = [d[0] for d in dados]

        id_sel = st.selectbox("ID:", ids)
        nome = st.text_input("Novo nome")
        preco = st.number_input("Novo preço", min_value=0.0)
        estoque = st.number_input("Novo estoque", min_value=0)

        if st.button("Atualizar"):
            atualizar(id_sel, nome, preco, estoque)
            st.write("Atualizado.")

    elif menu == "Deletar":
        dados = listar()
        ids = [d[0] for d in dados]

        id_sel = st.selectbox("ID:", ids)
        if st.button("Deletar"):
            deletar(id_sel)
            st.write("Removido.")

if __name__ == "__main__":
    main()
