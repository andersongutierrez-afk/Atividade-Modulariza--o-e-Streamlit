import requests

def buscar_piloto_por_numero(numero):
    url = f"https://api.openf1.org/v1/drivers?driver_number={numero}&session_key=9158"
    try:
        r = requests.get(url)
        r.raise_for_status()
        dados = r.json()
        return dados[0] if dados else None
    except:
        return None
