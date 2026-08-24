# Troubleshooting: Visão Computacional com Machine Learning

Este guia define o padrão de diagnóstico deste projeto.

## Índice de incidentes registrados

| # | Arquivo | Resumo |
|---|---------|--------|
| | | |

## Mapa rápido de falhas

| Camada | Sintomas comuns | Onde olhar |
|--------|-----------------|------------|
| Setup | venv, pip, import | `requirements.txt`, README |
| Execução | `ModuleNotFoundError` | cwd na raiz do repo |
| Experimento | métrica estranha | `src/config.py` |

## Template de registro de incidente

Copie para `troubleshooting/NN_<titulo_curto>.md`:

```md
# Incidente NN: <titulo_curto>

| Campo | Valor |
|-------|-------|
| Data | YYYY-MM-DD |
| Serviço/Área afetada | |
| Impacto | |
| Status | investigando / corrigido / monitorando |

## Contexto do problema

## Sintoma relatado

## Investigação

## Causa raiz

## Decisão tomada

## Correções aplicadas

## Validação pós-correção

## Prevenção / próximos passos
```
