# 📊 Pipeline Full-Stack de Dados: Mercado de Trabalho (Júnior e Estágio)

## 🎯 Sobre o Projeto
Este projeto é um pipeline completo de Engenharia e Análise de Dados construído do zero. O objetivo é mapear, extrair e analisar de forma automatizada as vagas de entrada (Estágio e Júnior) na área de dados, identificando quais são as Hard Skills mais exigidas pelo mercado atual.

Foi desenvolvida uma arquitetura *End-to-End*: desde a raspagem dos dados na web, passando pela modelagem em um Banco de Dados Relacional, até a visualização interativa em um Dashboard de Business Intelligence.

## 🏗️ Arquitetura e Tecnologias
O fluxo de dados foi construído utilizando as seguintes ferramentas:

* **Python (Pandas, BeautifulSoup):** Web Scraping e tratamento inicial (ETL).
* **MySQL (PyMySQL, SQLAlchemy):** Armazenamento estruturado dos dados raspados.
* **Microsoft Power BI:** Conexão direta ao banco via DAX/Power Query para modelagem e criação do Dashboard.

## 💡 Principais Insights Descobertos
Através do tratamento de linguagem natural nas descrições das vagas, o pipeline revelou que:
1. **Excel ainda é o Rei:** Apesar do *hype* em novas ferramentas, o Excel lidera como o requisito mais cobrado para posições iniciais.
2. **Power BI consolida o 2º lugar:** Fortemente exigido para a estruturação de relatórios.
3. **Python e SQL:** Seguem como diferenciais técnicos fortíssimos logo na sequência.
4. **Concentração Geográfica:** O mapa de calor mostra que as oportunidades seguem fortemente concentradas no eixo Sudeste (SP/RJ/MG).

## 🚀 Como Executar o Projeto

### Pré-requisitos
* Python 3.x
* Servidor MySQL rodando localmente (porta 3306)
* Power BI Desktop (com MySQL Connector/NET instalado)

### Passo a Passo
1. Clone o repositório:
`git clone https://github.com/SEU-USUARIO/pipeline-vagas-dados.git`

2. Instale as dependências do Python:
`pip install -r requirements.txt`

3. Crie o banco de dados no MySQL:
`CREATE DATABASE vagas_db;`

4. Configure sua senha do root no arquivo `scraper/limpeza.py` e rode o script:
`python scraper/limpeza.py`

5. Abra o arquivo `dashboard/dashboard_vagas.pbix` no Power BI e atualize a fonte de dados com suas credenciais locais.

## 👨‍💻 Autor
Desenvolvido por **[Gustavo Birto]**
[https://www.linkedin.com/in/gustavo-brito-a698692b2/]