# entrega-intermediaria

https://felipeantoniom.github.io/projeto-final-BO/
usei o github pages para subir o branch da atividade intermediaria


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




