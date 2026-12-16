# Dicionário de dados

- **Fonte:** Google Sheets
- **Atualização:** diária

## Tabela dimensão: tasks
Informações de cada tarefa.

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `id` | Texto | Chave primária da tarefa (original do Google Tasks) | bGs0a1VGV1lPOW5QQ2t6cQ |
| `title` | Texto | Título da tarefa | Verificar chamados |
| `weekly` | Booleano | Indica se é uma tarefa semanal (verdadeiro) ou diária (falso) |  |

## Tabela fato: status
Registros do estado de conclusão de cada tarefa em uma determinada data.

| Coluna | Tipo | Descrição | Exemplo |
| --- | --- | --- | --- |
| `task_id` | Texto | Chave estrangeira da tarefa | bGs0a1VGV1lPOW5QQ2t6cQ |
| `date` | Data | Data de registro | 14/12/2026 |
| `completed` | Booleano | Indica se a tarefa foi concluída na data correspondente |  |