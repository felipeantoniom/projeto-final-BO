# entrega-intermediaria

https://felipeantoniom.github.io/projeto-final-BO/
usei o github pages para subir o branch da atividade intermediaria

### 1. Integração com API Externa (Open-Meteo) 
A hidratação ideal varia de acordo com o clima. O AquaTrack agora consome a API pública e gratuita **Open-Meteo** para verificar a temperatura local do usuário.
- **Regra de Negócio:** Se a temperatura atual for igual ou superior a 30°C, o sistema adiciona automaticamente **500ml** à meta diária de ingestão de água.
- **Resiliência:** Caso a API falhe ou o usuário esteja offline, o sistema trata o erro silenciosamente e mantém a meta padrão de hidratação.

### 2. Testes de Integração Automatizados 
Para garantir a qualidade do software e assegurar que a comunicação com o serviço externo funcione corretamente sem depender da internet, implementamos testes de integração.
- Utilização da biblioteca `unittest.mock` do Python para simular a resposta HTTP (Mock) da API Open-Meteo.
- Validação do fluxo de extração de dados JSON.

### 3. rodar test na maquina 
- pip install requests
- python -m unittest .\testar_api.py


#  AquaTrack - Controle de Hidratação Diária

O **AquaTrack** é uma aplicação simples via linha de comando (CLI) desenvolvida em Python. O objetivo do projeto é ajudar os usuários a registrarem e monitorarem seu consumo de água diário em relação a uma meta estabelecida, resolvendo a dificuldade comum de metrificar a hidratação ao longo do dia.

Este projeto foi construído com foco em **boas práticas de engenharia de software**, incluindo organização de diretórios, testes automatizados, padronização de código (linting) e Integração Contínua (CI).

---

##  Funcionalidades

* Definição de meta diária de hidratação (em ml).
* Registro de consumo de água.
* Cálculo automático do volume consumido e do quanto falta para atingir a meta.
* Validação de entradas (impede o registro de valores negativos).

---

##  Tecnologias Utilizadas

* **Python 3.10+**: Linguagem principal do projeto.
* **Pytest**: Para execução de testes unitários.
* **Flake8**: Para linting e garantia do padrão PEP 8.
* **GitHub Actions**: Para pipeline de Integração Contínua (CI).

---

##  Estrutura do Projeto

O repositório está organizado da seguinte forma:

```text
aquatrack/
├── .github/workflows/ci.yml # Configuração da pipeline de CI (GitHub Actions)
├── src/
│   ├── __init__.py          # Transforma o diretório em um pacote
│   └── tracker.py           # Lógica principal (Classe WaterTracker)
├── tests/
│   └── test_tracker.py      # Testes unitários do projeto
├── main.py                  # Ponto de entrada da aplicação
├── requirements.txt         # Dependências do projeto
└── README.md                # Documentação




