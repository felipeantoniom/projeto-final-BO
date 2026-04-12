# main.py
from __init__ import calcular_meta_agua, obter_numero

def executar():
    print("--- 💧 Calculadora de Hidratação 💧 ---")
    
    # Coleta de dados
    idade = int(obter_numero("Digite sua idade: "))
    peso = obter_numero("Digite seu peso (kg): ")
    # A altura é solicitada conforme seu pedido, embora a fórmula padrão foque em peso/idade
    altura = obter_numero("Digite sua altura (m): ")

    meta_ml = calcular_meta_agua(peso, idade)
    meta_litros = meta_ml / 1000

    print(f"\nSua meta diária é de: **{meta_litros:.2f}L** ({meta_ml:.0f}ml)")
    print("-" * 40)

    consumo_atual = 0.0

    while consumo_atual < meta_ml:
        print(f"\nFaltam {max(0, (meta_ml - consumo_atual)):.0f}ml para atingir o objetivo.")
        dose = obter_numero("Quanto de água você bebeu agora (em ml)? ")
        
        consumo_atual += dose
        
        progresso = (consumo_atual / meta_ml) * 100
        print(f"Progresso: {min(100, progresso):.1f}% concluído.")

    print("\n🎉 Parabéns! Você atingiu sua meta de hidratação hoje!")

if __name__ == "__main__":
    executar()