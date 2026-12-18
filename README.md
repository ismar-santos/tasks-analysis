# Análise de Tarefas - Pipeline ETL

Pipeline de dados desenvolvido em Python para extração, transformação e carga de informações do Google Tasks para o Google Sheets, utilizando APIs REST. Os dados são consumidos por um relatório Power BI para análise e visualização.

## Resultado final

![Relatório](docs/images/report.png)

## Utilidade

Imagine que você tem uma lista no Google Tasks contendo tarefas diárias e semanais, sejam profissionais ou pessoais. Por meio do relatório, o projeto permite:

- **Acompanhar o desempenho:** verificar taxas de conclusão das tarefas.
- **Identificar dificuldades:** visualizar quais tarefas são mais negligenciadas.

Dessa forma, o projeto transforma registros de atividades cotidianas em informações que auxiliam na avaliação da **produtividade**, realização de **objetivos** e tomada de **decisões**.

## Perguntas que o projeto responde

Pergunta principal:
> Como foi o desempenho da conclusão de tarefas nos últimos dias?

Para respondê-la, dividimos em perguntas mais específicas e objetivas:

> Qual o percentual de tarefas diárias/semanais/gerais concluídas nos últimos 7 dias?<br>
> Quais são as tarefas diárias menos concluídas nos últimos 7 dias?<br>
> Quais são as tarefas semanais menos concluídas nos últimos 30 dias?

Observe que há 5 perguntas específicas no total.

## Tecnologias utilizadas

- **Python**: desenvolvimento do pipeline.
- **pandas**: manipulação e transformação dos dados.
- **Google Tasks API**: extração dos dados de tarefas.
- **Google Sheets API**: carga dos dados em uma planilha.
- **OAuth 2.0**: autorização de acesso às APIs.
- **Power BI**: modelagem, análise e visualização dos dados.

## Fluxo de dados

<p align="center">
    <img src="docs/images/data_flow.svg" width=750>
</p>

## Estrutura do projeto

```text
tasks_analysis/
|
├── docs/                       
│   ├── images/                 # Imagens da documentação
│   │   ├── data_flow.svg
│   │   ├── data_model.png
│   │   └── report.png
│   └── data_dictionary.md      # Dicionário de dados
|
├── src/
│   ├── config.py               # Configurações e autenticação das APIs
│   ├── etl.py                  # Implementação das funções de extração, transformação e carga
│   └── main.py                 # Ponto de entrada, orquestração e execução do pipeline
|
├── google_api_config/          # Arquivos de autenticação das APIs (pasta não versionada)
│   ├── credentials.json
│   ├── token_tasks.json
│   └── token_sheets.json
|
├── tasks.pbix                  # Relatório Power BI (modelo de dados, medidas DAX e visualizações)
├── .gitignore
├── README.md
└── requirements.txt
```

## Etapas do pipeline

### 1. Extração

Os dados das tarefas são obtidos por meio da Tasks API, utilizando autenticação OAuth 2.0.

### 2. Transformação

Os dados extraídos em JSON são processados com pandas, passando pelas seguintes etapas:
- A coluna `id` é renomeada para conformidade com chave estrangeira.
- É criada uma nova coluna e preenchida com a data atual para referência temporal dos registros.
- A coluna `completed`, originalmente contendo o datetime da conclusão das tarefas quando concluídas e valor nulo quando não são concluídas, é convertida para booleano.

### 3. Carga

O DataFrame resultante é inserido numa planilha por meio da Sheets API, também utilizando autenticação OAuth 2.0.

## Power BI

### Relatório

A planilha é utilizada como fonte de dados para um relatório desenvolvido no Power BI. O arquivo .pbix está disponível no repositório para consulta da modelagem, medidas DAX e visualizações desenvolvidas, além de permitir a reprodução do projeto.

### Modelo de dados

<p align="center">
    <img src="docs/images/data_model.png" width=750>
</p>

## Instruções para execução

### Pré-requisitos

- Python 3.10.7 ou superior.
- Ferramenta de gerenciamento de pacotes pip.
- Projeto no Google Cloud.
- Conta Google com acesso ao Google Tasks e Google Sheets.
- Lista no Google Tasks com tarefas.
- Planilha no Google Sheets com as abas tasks e status de acordo com `docs/data_dictionary.md`.
- Informações das tarefas inseridas na tabela da aba tasks.
- Planilha configurada como fonte de dados no relatório Power BI.

### Autenticação

1. Acesse [Biblioteca de APIs](https://console.cloud.google.com/apis/library) e ative o acesso às APIs do Tasks e Sheets.
2. Acesse [Branding](https://console.cloud.google.com/auth/branding), clique em Vamos começar e preencha as informações. Em Público, selecione Interno.
3. Acesse [Clientes](https://console.cloud.google.com/auth/clients), clique em Criar cliente, escolha Tipo de aplicativo > App para computador, dê um nome e finalize.
4. Baixe o arquivo JSON renomeiando-o para `credentials.json`.

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/ismar-santos/tasks_analysis.git
cd tasks_analysis
```

2. Crie a pasta `google_api_config` e mova à ela o arquivo `credentials.json`.

3. Em `src/config.py` atribua os ids da lista de tarefas e da planilha às constantes `TASKLIST_ID` e `SPREADSHEET_ID`, respectivamente.

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

5. Execute o script principal:
```bash
python src/main.py
```

### Automatização

1. Agende uma execução diária do passo 5.
2. Para um horário posterior, agende uma atualização diária da fonte de dados no Power BI service.

## Possíveis melhorias

- Implementar logs e tratamento de falhas.
- Automatizar utilizando GitHub Actions ou servidor na nuvem.
- Facilitar configuração e instalação do projeto
- Adicionar análises temporais.

## Contato

ismar1875@gmail.com<br>
[LinkedIn](https://www.linkedin.com/in/ismar-santos/)