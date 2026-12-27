# Conformidade das paletas de cores

Relatório gerado a partir das paletas encontradas no código das figuras.

| Paleta | Tipo | Critério | Visão normal | Deuteranopia | Protanopia | N.º de figuras | Estado |
|---|---|---|---|---|---|---|---|
| PuOr (divergente) | divergente | ΔE entre extremos | 53.4 conforme | 57.2 conforme | 52.8 conforme | 1 | CONFORME |
| viridis (sequencial) | sequencial | ρ de Spearman (luminosidade face à posição) | 1.0 conforme | 1.0 conforme | 1.0 conforme | 3 | CONFORME |
| hex: #0072B2 #009E73 #CC79A7 #D55E00 #E69F00 | qualitativa (hex) | ΔE mínimo entre cores | 21.6 conforme | 14.8 não conforme | 14.0 não conforme | 10 | ATENÇÃO |
| hex: #0072B2 #D55E00 | qualitativa (hex) | ΔE mínimo entre cores | 62.4 conforme | 56.2 conforme | 49.1 conforme | 2 | CONFORME |
| hex: #0072B2 #009E73 #D55E00 | qualitativa (hex) | ΔE mínimo entre cores | 34.6 conforme | 22.6 conforme | 20.0 conforme | 1 | CONFORME |

Os limiares são heurísticas do projeto, não regras do livro: ΔE ≥ 20.0 entre cores de paletas qualitativas, ΔE ≥ 10.0 entre extremos de paletas divergentes e ρ ≥ 0.98 para a luminosidade de paletas sequenciais. «ATENÇÃO» indica que pelo menos um critério não foi atingido. A simulação segue Machado et al. (2009), através da biblioteca colorspacious, com severidade 100.
