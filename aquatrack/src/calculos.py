def calcular_meta_agua(peso, idade):
    # Usando a média de 35ml por kg
    fator = 35
    if idade > 65: fator = 30
    elif idade < 18: fator = 40
    
    return peso * fator

def obter_numero(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(',', '.'))
        except ValueError:
            print("❌ Por favor, digite um número válido.")