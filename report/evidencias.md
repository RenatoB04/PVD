# Evidências dos grafos e cadeias

## Grafo gerador → validador → executor → crítico

| Figura | Estado | Iterações | Rejeições do validador | Erros do executor | Reprovações do crítico |
|---|---|---|---|---|---|
| demo_auditor_jet | approved | 2 | 1 | 0 | 0 |
| demo_ciclo | approved | 1 | 0 | 0 | 0 |
| demo_distritos | approved | 2 | 0 | 0 | 1 |
| demo_integridade | approved | 2 | 1 | 0 | 0 |
| p1f1_divergente_variacao | approved | 1 | 0 | 0 | 0 |
| p1f1_heatmap_sequencial | approved | 1 | 0 | 0 | 0 |
| p1f1_scatter_escalas | approved | 1 | 0 | 0 | 0 |
| p1f2_concelho_mes | approved | 2 | 0 | 0 | 1 |
| p1f2_concelhos | approved | 2 | 0 | 0 | 1 |
| p1f2_dist_distrito | approved | 1 | 0 | 0 | 0 |
| p1f2_dist_regiao | approved | 1 | 0 | 0 | 0 |
| p1f2_distritos | approved | 1 | 0 | 0 | 0 |
| p1f2_forma_regiao | approved | 1 | 0 | 0 | 0 |
| p1f2_hist_total | approved | 2 | 1 | 0 | 0 |
| p1f2_regiao | approved | 1 | 0 | 0 | 0 |
| p1f2_treemap | approved | 3 | 0 | 1 | 1 |
| p2f1_comparacao_suavizacao | approved | 1 | 0 | 0 | 0 |
| p2f1_regioes_indice | approved | 1 | 0 | 0 | 0 |
| p2f1_scatter_correlacao | approved | 1 | 0 | 0 | 0 |
| p2f1_serie_nacional | approved | 1 | 0 | 0 | 0 |
| p2f2_barras_anual | approved | 1 | 0 | 0 | 0 |
| p2f2_contraexemplo_truncado | approved | 1 | 0 | 0 | 0 |
| p2f2_sobreposicao | approved | 1 | 0 | 0 | 0 |

## Auditoria de cores (nó P1F1)

| Figura | Invocações | Rejeições |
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

| Figura | Tipo de análise | Geometria | top_n | log | Tentativas |
|---|---|---|---|---|---|
| p1f2_concelho_mes | duas_dimensoes | heatmap | 40 | True | 1 |
| p1f2_concelhos | comparar_categorias | dot_plot | 40 | False | 1 |
| p1f2_dist_distrito | distribuicao_resumo_grupos | boxplot | 0 | False | 2 |
| p1f2_dist_regiao | distribuicao_resumo_grupos | boxplot | 0 | False | 1 |
| p1f2_distritos | comparar_categorias | dot_plot | 0 | False | 2 |
| p1f2_forma_regiao | distribuicao_forma_grupos | violin | 0 | False | 1 |
| p1f2_hist_total | distribuicao_univariada | histogram_density | 0 | True | 1 |
| p1f2_regiao | comparar_categorias | bar | 5 | False | 1 |
| p1f2_treemap | proporcoes_aninhadas | treemap | 0 | False | 1 |

## Prompt chaining (P2F1)

| Texto | Tentativas | Rejeições |
|---|---|---|
| regioes | 1 | 0 |
| scatter | 1 | 0 |
| serie_nacional | 2 | 1 |
