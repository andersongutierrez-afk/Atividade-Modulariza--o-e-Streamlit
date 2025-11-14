import streamlit as st
from backend.f1_buscar_piloto import buscar_piloto_por_numero
from backend.f1_listar_pilotos import listar_pilotos



def main():
    st.title("Consulta Fórmula 1")

    opcao = st.selectbox("Escolha:", ["Buscar piloto", "Listar pilotos"])

    if opcao == "Buscar piloto":
        numero = st.number_input("Número do piloto:", min_value=1, step=1)
        if st.button("Buscar"):
            piloto = buscar_piloto_por_numero(numero)
            if piloto:
                st.write("Nome:", piloto.get("full_name"))
                st.write("Equipe:", piloto.get("team_name"))
                st.write("Número:", piloto.get("driver_number"))
            else:
                st.write("Piloto não encontrado.")
    else:
        if st.button("Carregar lista"):
            dados = listar_pilotos()
            for p in dados:
                st.write(p.get("full_name"), "-", p.get("driver_number"))


if __name__ == "__main__":
    main()
