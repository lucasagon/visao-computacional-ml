# Especificação de Experimento e Modelagem: Visão Computacional com Machine Learning

## Pergunta de estudo

Uma CNN pequena consegue classificar a forma e regressar a bounding box com IoU útil em cenas sintéticas 64x64?

## Hipóteses

| Hipótese | Como será testada | Status |
|---|---|---|
| A escolha técnica deste repo altera a métrica de forma visível | JSON e figuras após `src.train` | A validar na execução local |

## Dataset

| Fonte | Volume | Qualidade conhecida |
|---|---|---|
| Cenas RGB sintéticas 64x64 | Amostra reduzida | Adequada ao recorte pedagógico |

## Estratégia de validação

Split interno (holdout ou validation_split) com seed 42. Sem pretensão de leaderboard.

## Decisão de produção

Fora de escopo.
