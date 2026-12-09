| Problema | Causa | Correção | Impacto |
|---|---|---|---|
| Crítico instável (oscilava PuOr/BrBG) | Críticas falsas e contraditórias | Gravidade, código no contexto, validadores determinísticos | 2 de 3 figuras passaram de `unapproved` a `approved` à 1.ª iteração |
| Histograma saiu como dot plot | Regras validavam viabilidade, não adequação à pergunta | Campo `analysis_type` e regra de compatibilidade | |
| Unidades GWh vs % | Especificação genérica | `unit_of()` | |
| Validador de regex a rejeitar código correto | Regex demasiado rígido | Padrão tolerante e mensagens específicas | |
| Limiar de daltonismo permissivo | ΔE ≥ 10 | ΔE ≥ 20 e redundância | |

