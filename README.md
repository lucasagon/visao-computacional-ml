# Visão Computacional com Machine Learning

Classificar um recorte já tratado é aprendizado de imagem. Localizar o objeto na cena é visão. Este repositório gera imagens 64x64 com uma forma colorida (círculo, quadrado, triângulo) e pede duas saídas: classe e bounding box.

A cena é sintética de propósito. Ground truth perfeito, sem download, sem anotações sujas. O modelo é uma CNN pequena com cabeça de classificação e cabeça de regressão. A métrica que importa além da acurácia é IoU.

O limite é claro: uma forma por imagem, fundo simples, sem oclusão. Serve para montar o loop de detecção, não para competir com YOLO.

## O que foi feito

- Gerador em `src/data.py` (Pillow).
- CNN Keras com `cls` (softmax) e `bbox` (sigmoid em 4 coordenadas normalizadas).
- Relatório de acurácia e IoU médio.
- Grade de predição com caixa verde (gt) e vermelha (pred).

## Estrutura

```text
.
├── src/
│   ├── data.py      # cenas sintéticas
│   ├── model.py     # detector duas cabeças
│   ├── train.py
│   ├── evaluate.py
│   └── plots.py
├── docs/
├── requirements.txt
└── README.md
```

## Como rodar localmente

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m src.train
python -m src.evaluate
```

Smoke test:

```bash
python -m src.train --epochs 2 --n-train 400 --n-test 100
```

Pesos vão para `outputs/detector.keras` (ignorado pelo Git).

## Resultados esperados

Acurácia de classe sobe rápido porque as formas são distintas. IoU demora mais: a caixa precisa encostar na forma, não só acertar o rótulo. Se o IoU médio ficar baixo, o próximo passo natural é aumentar épocas ou o peso da loss de bbox.

## Limitações

- Uma instância por imagem.
- Sem oclusão, sem fundo fotográfico.
- Sem NMS, âncoras ou detector de múltiplos objetos.
- Sem produção.

## Referências

- Redmon et al., YOLO (contexto de detecção, não usado aqui).
- IoU como métrica de localização.
