# Runbook: Experimento local, Visão Computacional com Machine Learning

> Status: `ativo`
> Última atualização: 2026-08-24, por Lucas
> Tags: `#cli` `#local`

## Objetivo

Treinar e regenerar métricas/figuras.

## Pré-requisitos

Python 3.10+ e `requirements.txt`.

## Procedimento

1. Ativar o venv e instalar deps.
2. Na raiz, `python -m src.train`.
3. Conferir `outputs/`.
4. Opcional: `python -m src.evaluate`.

## Problemas comuns

| Sintoma | Causa provável | Ação |
|---|---|---|
| `ModuleNotFoundError: src` | cwd errada | Volte para a raiz do repo |
| Download lento | Keras/TF baixando dataset | Esperar a primeira vez |
| OOM / treino lento | amostra grande | Use as flags de recorte do README |

## Rollback

Apagar `outputs/` e rerodar o treino.
