# status-page

Verificador simples de disponibilidade de sites, escrito em Python. Faz uma requisição HTTP para cada site da lista e informa se ele respondeu com sucesso.

Projeto pessoal para praticar automação e DevOps; a ideia é evoluir para uma status page publicada via GitHub Actions e GitHub Pages.

## Como funciona

`checker.py` percorre a lista `sites` e, para cada URL, considera o site funcionando quando a resposta tem status 200. Qualquer outro status, ou falha de conexão, é reportado como problema.

## Como rodar

```bash
pip install requests
python checker.py
```

## Próximos passos

- Ler a lista de sites de um arquivo de configuração
- Definir timeout nas requisições
- Gerar uma página HTML com o resultado
- Rodar a verificação de forma agendada com GitHub Actions e publicar no GitHub Pages
