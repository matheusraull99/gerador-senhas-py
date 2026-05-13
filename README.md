# Gerador de Senhas

> 🟢 Júnior — Gerador de senhas seguras com análise de força

## Diagrama

```mermaid
flowchart TD
    A([CLI args]) --> B[Montar pool de caracteres]
    B --> C[Gerar N senhas com secrets]
    C --> D[Calcular força]
    D --> E[Exibir tabela]
    E --> F[Copiar última para clipboard]
```

## Tecnologias

- Python 3.11+
- secrets (stdlib)
- pyperclip

## Como usar

```bash
pip install -r requirements.txt
python main.py -l 20 -n 3
python main.py --no-symbols -l 12
```

## Estrutura

```
gerador-senhas-py/
├── main.py
└── requirements.txt
```
