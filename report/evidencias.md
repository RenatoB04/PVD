# Evidências dos grafos e cadeias

Resumo gerado a partir dos registos guardados em `figures/logs/`.
As iterações são as tentativas do fluxo; rejeições e reprovações contam os eventos registados por cada componente.

## Grafo gerador → validador → executor → crítico

| Figura | Estado | Iterações | Rejeições do validador | Erros do executor | Reprovações do crítico |
|---|---|---|---|---|---|
| demo_auditor_jet | aprovado | 2 | 1 | 0 | 0 |
| demo_ciclo | aprovado | 1 | 0 | 0 | 0 |
| demo_distritos | aprovado | 2 | 0 | 0 | 1 |
| demo_integridade | aprovado | 2 | 1 | 0 | 0 |
| p1f1_divergente_variacao | aprovado | 1 | 0 | 0 | 0 |
| p1f1_heatmap_sequencial | aprovado | 1 | 0 | 0 | 0 |
| p1f1_scatter_escalas | aprovado | 1 | 0 | 0 | 0 |
| p1f2_concelho_mes | aprovado | 2 | 0 | 0 | 1 |
| p1f2_concelhos | aprovado | 2 | 0 | 0 | 1 |
| p1f2_dist_distrito | aprovado | 1 | 0 | 0 | 0 |
| p1f2_dist_regiao | aprovado | 1 | 0 | 0 | 0 |
| p1f2_distritos | aprovado | 1 | 0 | 0 | 0 |
| p1f2_forma_regiao | aprovado | 1 | 0 | 0 | 0 |
| p1f2_hist_total | aprovado | 2 | 1 | 0 | 0 |
| p1f2_regiao | aprovado | 1 | 0 | 0 | 0 |
| p1f2_treemap | aprovado | 3 | 0 | 1 | 1 |
| p2f1_comparacao_suavizacao | aprovado | 1 | 0 | 0 | 0 |
| p2f1_regioes_indice | aprovado | 1 | 0 | 0 | 0 |
| p2f1_scatter_correlacao | aprovado | 1 | 0 | 0 | 0 |
| p2f1_serie_nacional | aprovado | 1 | 0 | 0 | 0 |
| p2f2_barras_anual | aprovado | 1 | 0 | 0 | 0 |
| p2f2_contraexemplo_truncado | aprovado | 1 | 0 | 0 | 0 |
| p2f2_sobreposicao | aprovado | 1 | 0 | 0 | 0 |

## Auditoria de cores (nó P1F1)

| Figura | Chamadas | Rejeições |
|---|---|---|
| demo_auditor_jet | 2 | 1 |
| p1f1_divergente_variacao | 1 | 0 |
| p1f1_heatmap_sequencial | 1 | 0 |
| p1f1_scatter_escalas | 1 | 0 |
| p1f2_concelho_mes | 2 | 0 |
| p1f2_concelhos | 2 | 0 |
| p1f2_dist_distrito | 1 | 0 |
| p1f2_dist_regiao | 1 | 0 |
| p1f2_distritos | 1 | 0 |
| p1f2_forma_regiao | 1 | 0 |
| p1f2_hist_total | 2 | 0 |
| p1f2_regiao | 1 | 0 |
| p1f2_treemap | 3 | 0 |
| p2f1_comparacao_suavizacao | 1 | 0 |
| p2f1_regioes_indice | 1 | 0 |
| p2f1_scatter_correlacao | 1 | 0 |
| p2f1_serie_nacional | 1 | 0 |
| p2f2_barras_anual | 1 | 0 |
| p2f2_contraexemplo_truncado | 1 | 0 |
| p2f2_sobreposicao | 1 | 0 |

## Seletor de geometria (P1F2)

| Figura | Tipo de análise | Tipo de gráfico | Máximo de categorias | Escala logarítmica | Tentativas |
|---|---|---|---|---|---|
| p1f2_concelho_mes | duas dimensões | mapa de calor | 40 | sim | 1 |
| p1f2_concelhos | comparação de categorias | gráfico de pontos | 40 | não | 1 |
| p1f2_dist_distrito | distribuição resumida por grupos | diagrama de caixa | 0 | não | 2 |
| p1f2_dist_regiao | distribuição resumida por grupos | diagrama de caixa | 0 | não | 1 |
| p1f2_distritos | comparação de categorias | gráfico de pontos | 0 | não | 2 |
| p1f2_forma_regiao | distribuição da forma por grupos | gráfico de violino | 0 | não | 1 |
| p1f2_hist_total | distribuição de uma variável | histograma com densidade | 0 | sim | 1 |
| p1f2_regiao | comparação de categorias | gráfico de barras | 5 | não | 1 |
| p1f2_treemap | proporções por níveis | mapa de árvore | 0 | não | 1 |

## Encadeamento de instruções (P2F1)

| Texto | Tentativas | Rejeições |
|---|---|---|
| regioes | 1 | 0 |
| scatter | 1 | 0 |
| serie_nacional | 2 | 1 |
