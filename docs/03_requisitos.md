# Requisitos: Visão Computacional com Machine Learning

## Requisitos Funcionais

| ID | Descrição | Prioridade (MoSCoW) | Origem/Stakeholder | Status |
|---|---|---|---|---|
| RF01 | Treinar detector duas cabeças e reportar acurácia + IoU | Must | Estudo | Atendido |
| RF02 | Persistir métricas e figuras em `outputs/` | Must | Estudo | Atendido |
| RF03 | Documentar execução local no README | Must | Entrega GitHub | Atendido |
| RF04 | Permitir recorte menor via CLI para smoke test | Should | Setup | Atendido |

## Requisitos Não Funcionais

| ID | Descrição | Categoria | Critério de aceite |
|---|---|---|---|
| RNF01 | Rodar sem Colab | Ambiente | CLI local |
| RNF02 | Não versionar artefatos pesados | Repo | `outputs/` no `.gitignore` |
| RNF03 | Viável em CPU com amostra reduzida | Performance | Flags de recorte |
| RNF04 | Tom do autor | Documentação | Sem travessão e sem jargão vazio |

## Perguntas em aberto

Nenhuma bloqueante.
