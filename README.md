# 📊 Dashboard de Análise Exploratória: Dashboard Olist Logistics Insights

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B.svg)](https://streamlit.io/)

## 📝 Descrição
Este projeto é o resultado prático da minha participação na **Imersão Dados da Alura (Edição 2026)**.

Diferente do escopo padrão da imersão, optei por aplicar os conhecimentos adquiridos em um cenário de alta complexidade utilizando o Dataset do [!E-commerce Brasileiro (Olist)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) disponível no Kaggle. Esta escolha teve como objetivo tangibilizar o aprendizado através de um pipeline real de Engenharia de Dados, enfrentando desafios de limpeza, modelagem e visualização de dados operacionais reais.

A aplicação transforma dados brutos em um dashboard executivo, focando em métricas de eficiência logística, sazonalidade e funil de vendas.

### Diferenciais do Projeto
- Dataset Desafiador: Manipulação de múltiplas tabelas relacionais do ecossistema Olist.

- Abordagem de Especialista: Foco em KPIs de negócio como Lead Time e SLA Compliance.

- Arquitetura Modular: Separação clara entre o processamento (Notebooks/ETL) e a camada de entrega (Streamlit).

> **Status do Projeto:** Concluído / Em fase de deploy 🚀

---

## 🛠️ Tecnologias e Ferramentas
* **Linguagem:** Python
* **Manipulação de Dados:** Pandas, NumPy
* **Visualização:** Seaborn, Matplotlib, Plotly
* **Interface/Dashboard:** Streamlit
* **Ambiente de Desenvolvimento:** GitHub Codespaces & `uv` (Fast Python Package Installer)

---

## 🏗️ Estrutura do Repositório
* `app.py`: Arquivo principal contendo a lógica do dashboard Streamlit.
* `notebooks/`: Análises experimentais realizadas durante a imersão.
* `data/`: Extração dos dados que serão utilizados no Dashboard.
* `requirements.txt`: Lista de dependências para reprodução do ambiente.

---

## 🔧 Como Rodar o Projeto

### Pré-requisitos
Ter o Python 3.10+ instalado. Recomendo o uso do **uv** pela velocidade.

```bash
# 1. Clone o repositório
git clone [https://github.com/ingridevv/alura-immersion-data-science.git](https://github.com/ingridevv/alura-immersion-data-science.git)

# 2. Crie o ambiente virtual (usando uv)
uv venv

# 3. Instale as dependências
uv pip install -r requirements.txt

# 4. Execute o dashboard
streamlit run app.py