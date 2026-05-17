import requests

def buscar_temperatura_atual(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    resposta = requests.get(url)
    
    if resposta.status_code == 200:
        dados = resposta.json()
        return dados['current_weather']['temperature']
    return None # Caso a API falhe, a meta de água segue o padrão normal