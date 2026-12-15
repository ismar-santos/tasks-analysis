# Análise de Tarefas (Pipeline ETL)

Pipeline de dados desenvolvido em Python para extração, transformação e carga de informações do Google Tasks para o Google Sheets, utilizando APIs REST. Os dados são consumidos por um relatório Power BI para análise e visualização.

## Exemplo de uso



## Fluxo de dados

<img src="images/data_flow.svg" width=500>

## Tecnologias utilizadas

- **Python**: desenvolvimento do pipeline.
- **pandas**: manipulação e transformação dos dados.
- **Google Tasks API**: extração dos dados de tarefas.
- **Google Sheets API**: carga dos dados em uma planilha.
- **OAuth 2.0**: autorização de acesso às APIs.
- **Power BI**: modelagem, análise e visualização dos dados.

## Estrutura do projeto

```text
tasks_analysis/
│
├── google_api_config/          # Arquivos de autenticação das APIs
│   ├── credentials.json
│   ├── token_tasks.json
│   └── token_sheets.json
│
├── images/                     # Imagens utilizadas na documentação
│   └── data_flow.svg
│
├── src/
│   ├── config.py               # Configurações e autenticação das APIs
│   ├── etl.py                  # Implementação das funções de extração, transformação e carga
│   └── main.py                 # Ponto de entrada, orquestração e execução do pipeline
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Etapas do pipeline

### 1. Extração

Os dados das tarefas são obtidos por meio da Tasks API, utilizando autenticação OAuth 2.0.

### 2. Transformação

Os dados extraídos em JSON são processados com pandas, passando pelas seguintes etapas:
- A coluna id é renomeada para conformidade com chave estrangeira.
- É criada uma nova coluna e preenchida com a data atual para referência temporal dos registros.
- A coluna completed, originalmente contendo o datetime da conclusão das tarefas quando concluídas e NaN quanto não são concluídas, é convertida para booleano.

### 3. Carga

O DataFrame resultante é inserido numa planilha por meio da Sheets API, também utilizando autenticação OAuth 2.0.

## Power BI

### Modelo de dados

A planilha é utilizada como fonte para um relatório desenvolvido no Power BI.

--

### Visualização

**Acesso público do relatório**: [Visualizar no Power BI](https://app.powerbi.com/view?r=eyJrIjoiZTljNGQ4ZjYtYzdlMC00YWU4LThlMjUtYzJmMjgzMWFiZDVjIiwidCI6Ijk4YzVhMjdiLTg4MzItNDU4OS1hY2VhLTkyNzI2MmRhM2NkMSJ9)

[Adicionar imagem do relatório]

## Instruções para execução do projeto

### Pré-requisitos

- Python 3.10.7 ou superior.
- Ferramenta de gerenciamento de pacotes pip.
- Um projeto no Google Cloud.
- Conta Google com acesso ao Google Tasks e Google Sheets.

### Criação da lista de tarefas e planilha

1. 

### Autenticação

1. Acesse [Biblioteca de APIs](https://console.cloud.google.com/apis/library) e ative o acesso às APIs do Tasks e Sheets.
2. Acesse [Branding](https://console.cloud.google.com/auth/branding), clique em Começar e preencha as informações. Em Público, selecione Interno.
3. Acesse [Clientes](https://console.cloud.google.com/auth/clients), clique em Criar cliente, escolha Tipo de aplicativo > App para computador, dê um nome e finalize.
4. Baixe o arquivo JSON renomeiando-o para `credentials.json`.

### Instalação e execução

1. Clone o repositório:
```bash
git clone https://github.com/ismar-santos/tasks_analysis.git
cd tasks_analysis
```

2. Crie a pasta `google_api_config` e mova à ela o arquivo `credentials.json`.

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Execute o script principal:
```bash
python src/main.py
```

## Possíveis melhorias

- Implementação de logs e tratamento de falhas.