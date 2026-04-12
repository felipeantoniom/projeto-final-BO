

def calcular_meta_agua(peso, idade):
    """
    Calcula a meta de água baseada no peso e idade.
    Menores de 17 anos: ~40ml/kg
    18 a 55 anos: ~35ml/kg
    55 a 65 anos: ~30ml/kg
    Acima de 66 anos: ~25ml/kg
    """
    if idade < 18:
        fator = 40
    elif idade <= 55:
        fator = 35
    elif idade <= 65:
        fator = 30
    else:
        fator = 25
    
    # Retorna em mililitros (ml)
    return peso * fator

def obter_numero(mensagem):
    """Garante que o usuário digite um número válido."""
    while True:
        try:
            return float(input(mensagem).replace(',', '.'))
        except ValueError:
            print("Ops! Digite um número válido.")