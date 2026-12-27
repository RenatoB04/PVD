# Auditoria dos eixos dos gráficos de barras

Verificação automática do código dos gráficos. «Não aplicável» significa que o script não contém gráficos de barras. O contraexemplo com eixo truncado viola a regra de propósito.

| Script | Gráficos de barras | Resultado |
|---|---|---|
| demo_auditor_jet | 0 | não aplicável (sem barras) |
| demo_ciclo | 1 | conforme |
| demo_distritos | 1 | conforme |
| demo_integridade | 1 | conforme |
| p1f1_divergente_variacao | 1 | conforme |
| p1f1_heatmap_sequencial | 0 | não aplicável (sem barras) |
| p1f1_scatter_escalas | 0 | não aplicável (sem barras) |
| p1f2_concelho_mes | 0 | não aplicável (sem barras) |
| p1f2_concelhos | 0 | não aplicável (sem barras) |
| p1f2_dist_distrito | 0 | não aplicável (sem barras) |
| p1f2_dist_regiao | 0 | não aplicável (sem barras) |
| p1f2_distritos | 0 | não aplicável (sem barras) |
| p1f2_forma_regiao | 0 | não aplicável (sem barras) |
| p1f2_hist_total | 0 | não aplicável (sem barras) |
| p1f2_regiao | 1 | conforme |
| p1f2_treemap | 0 | não aplicável (sem barras) |
| p2f1_comparacao_suavizacao | 0 | não aplicável (sem barras) |
| p2f1_regioes_indice | 0 | não aplicável (sem barras) |
| p2f1_scatter_correlacao | 0 | não aplicável (sem barras) |
| p2f1_serie_nacional | 0 | não aplicável (sem barras) |
| p2f2_barras_anual | 1 | conforme |
| p2f2_contraexemplo_truncado | 2 | viola (contraexemplo intencional) |
| p2f2_sobreposicao | 0 | não aplicável (sem barras) |
