# Programação para Visualização de Dados 2026/2027 — MEI_PVD_27945

Autor: Paulo Bastos, 27945

## Dados

Fonte: E-REDES Open Data, «Consumos faturados por município», licença CC BY 4.0
<https://e-redes.opendatasoft.com>. Dados consultados a 18 de novembro de 2026.

O ficheiro original e o manifesto são guardados em `data/raw/`. A inclusão desses ficheiros no Git está pendente.

## Perguntas

1. Como se distribui o consumo entre distritos e concelhos?
2. Qual é o peso de BT face a MT/AT/MAT?
3. Qual é a tendência e a sazonalidade do consumo desde 2020?
4. Existe associação entre o consumo BT e o consumo MT/AT/MAT por concelho?

## Requisitos

Python 3.14.10. Instalar as dependências com:

```text
python -m pip install -r requirements.txt
```

## Reproduzir as figuras

Sem rede nem chave de API, usando os dados já existentes em `data/clean/`:

```text
python src/reproduce.py --from-clean
```

Para descarregar novamente os dados da E-REDES (requer ligação à Internet):

```text
python src/reproduce.py
```

As figuras são guardadas em `figures/` e o respetivo código em `figures/code/`.

## Gerar novamente com os agentes

Este processo requer uma chave `GOOGLE_API_KEY` no ficheiro `.env`, criado a partir de `.env.example`.

```text
python src/01_clean_llm.py --refresh
python src/parte1_fase1.py
python src/parte1_fase2.py
python src/parte2_fase1.py --refresh-texts
python src/parte2_fase2.py
```

Os resultados dos modelos podem variar. Para repetir as figuras sem voltar a chamar os modelos, o projeto guarda o plano de limpeza, os textos e o código gerado em `data/clean/cleaning_plan.json`, `data/clean/p2f1_texts.json` e `figures/code/`.

## Pastas principais

- `src/`: scripts de extração, limpeza, preparação, agentes e testes.
- `data/clean/`: dados tratados e relatório de qualidade.
- `figures/`: figuras, código, registos e relatórios de acessibilidade das cores.
- `report/`: evidências e decisões do projeto.

## Referência

Wilke, C. O. (2019). *Fundamentals of Data Visualization*.
