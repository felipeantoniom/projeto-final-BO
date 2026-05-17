import requests

# Coordenadas de Brasília (como exemplo)
latitude = -15.78
longitude = -47.93

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"

print("Enviando requisição para a API...")
resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    temperatura = dados['current_weather']['temperature']
    print(f"Sucesso! A temperatura atual lá é de {temperatura}°C")
else:
    print(f"Erro ao acessar a API. Código de status: {resposta.status_code}")
    