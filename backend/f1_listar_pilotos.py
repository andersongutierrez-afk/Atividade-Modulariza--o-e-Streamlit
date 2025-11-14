import requests

def listar_pilotos():
    url = "https://api.openf1.org/v1/drivers?session_key=9158"
    try:
        r = requests.get(url)
        r.raise_for_status()
        return r.json()
    except:
        return []
