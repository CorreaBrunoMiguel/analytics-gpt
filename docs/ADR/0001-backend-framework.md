# ADR-001: Escolha do Framework Backend

## Status

Aceito

## Contexto

Precisamos de um framework backend em Python que permita:

- Criação rápida de APIs REST.
- Integração fácil com banco de dados relacional (PostgreSQL).
- Suporte robusto para documentação automática e validação.

## Decisão

Adotaremos **FastAPI** como framework principal do backend.  
Motivos:

- Sintaxe moderna baseada em type hints.
- Documentação automática com Swagger/OpenAPI.
- Performance comparável ao Node/Go em benchmarks.
- Grande adoção na comunidade Python.

## Consequências

- O backend exigirá Python 3.9+ (preferência 3.11).
- Devs precisarão conhecer Pydantic para validações.
- Estrutura inicial do backend seguirá modelo `app/main.py`.
- Se futuramente precisarmos de GraphQL, há suporte via plugins.
