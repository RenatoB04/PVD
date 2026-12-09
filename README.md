# Programação para Visualização de Dados 2026/2027: MEI_PVD_NumeroEstudante

Autor: Paulo Bastos 27945

## Dados
E-REDES Open Data, "Consumos faturados por município" (CC BY 4.0),
https://e-redes.opendatasoft.com. Acedido em DATA. Manifesto: data/raw/manifest.json.

## Perguntas analíticas
1. Como se distribui o consumo entre distritos e concelhos?
2. Qual o peso de BT vs MT/AT/MAT?
3. Qual a tendência e a sazonalidade do consumo desde 2020?
4. Existe associação entre o consumo BT e o MT/AT/MAT por concelho?

## Requisitos
Python X.Y. `pip install -r requirements.txt`

## Reproduzir as figuras (sem LLM, sem chave de API)
    python src/reproduce.py --from-clean     # sem rede
    python src/reproduce.py                  # com extração da E-REDES (requer rede)
As figuras ficam em figures/, o código final de cada uma em figures/code/.

## Regenerar com os agentes (requer GOOGLE_API_KEY no .env)
Copiar .env.example para .env e preencher a chave.
    python src/01_clean_llm.py --refresh
    python src/parte1_fase1.py
    python src/parte1_fase2.py
    python src/parte2_fase1.py --refresh-texts
    python src/parte2_fase2.py
Os resultados dos LLM não são determinísticos (o modelo usado ignora a temperatura). A reprodutibilidade
garante-se pelos artefactos guardados: data/clean/cleaning_plan.json, data/clean/p2f1_texts.json e
figures/code/*.py.

## Estrutura
- src/: extração, limpeza, preparação, agentes (src/agents/), geradores de figuras e testes
- src/agents/graph.py: grafo LangGraph (gerador, validador, executor, crítico)
- src/agents/audit_color.py (P1F1), chart_selector.py (P1F2), trend_captions.py (P2F1), integrity_check.py (P2F2)
- figures/, figures/code/, figures/logs/, figures/cvd/
- report/: evidências e diário de decisões

## Bibliotecas e referências
pandas, numpy, matplotlib, seaborn, scipy, statsmodels, squarify, joypy, colorspacious, langchain,
langgraph, langchain-google-genai, pydantic. Wilke, C. O. (2019), Fundamentals of Data Visualization.

Python 3.14.10