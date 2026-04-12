# main.py
from src import WaterTracker

def executar():
    print("💧 Bem-vindo ao AquaTrack! 💧")
    
    # Define uma meta de 2000ml
    meu_tracker = WaterTracker(2000)
    
    # Registra o consumo
    print("Adicionando 500ml de água...")
    meu_tracker.add_water(500)
    
    # Mostra o status
    status = meu_tracker.get_status()
    print(f"Total consumido: {status['total']}ml")
    print(f"Falta para a meta: {status['remaining']}ml")

if __name__ == "__main__":
    executar()