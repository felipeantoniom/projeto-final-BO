#  AquaTrack - Calculadora de Hidratação Modular

O **AquaTrack** é um utilitário simples desenvolvido em Python para auxiliar no monitoramento do consumo diário de água. Ele calcula a meta ideal de hidratação baseada no perfil do usuário (peso e idade) e permite o registro fracionado do consumo até que o objetivo seja atingido.

##  Funcionalidades

- **Cálculo Personalizado**: Define a meta de água usando a recomendação variável por faixa etária (30ml a 40ml por kg).
- **Entrada Flexível**: Aceita números com vírgula ou ponto.
- **Acompanhamento em Tempo Real**: Mostra quanto falta para atingir a meta e a porcentagem de progresso a cada dose registrada.
- **Arquitetura Modular**: Lógica de cálculo separada da interface de usuário.

##  Estrutura do Projeto

O projeto é dividido em dois arquivos para facilitar a manutenção:

1.  **`calculos.py`**: Contém as funções lógicas e validações de dados.
2.  **`main.py`**: Gerencia a interação com o usuário e o fluxo principal do programa.

---

##  Detalhamento Técnico

### 1. Lógica de Cálculo (`calculos.py`)
A função `calcular_meta_agua` utiliza os seguintes parâmetros baseados em diretrizes de saúde para calcular os mililitros (ml) por quilo de peso:

| Faixa Etária | Consumo Recomendado |
| :--- | :--- |
| Menores de 18 anos | 40 ml / kg |
| 18 a 55 anos | 35 ml / kg |
| 55 a 65 anos | 30 ml / kg |
| Acima de 66 anos | 25 ml / kg |

Também inclui a função `obter_numero`, que evita que o programa feche caso o usuário digite letras ou caracteres inválidos por engano.

### 2. Fluxo Principal (`main.py`)
- O programa solicita **Idade**, **Peso** e **Altura**.
- Exibe a meta calculada em Litros e Mililitros.
- Entra em um laço `while` (enquanto), que só termina quando a soma das entradas do usuário for igual ou maior que a meta calculada.

---

##  Como Executar

1. **Pré-requisitos**: Ter o Python 3.x instalado em sua máquina.
2. **Download**: Certifique-se de que os arquivos `main.py` e `calculos.py` estejam na mesma pasta.
3. **Execução**: Abra o terminal ou prompt de comando na pasta do projeto e digite:
   ```bash
   python main.py