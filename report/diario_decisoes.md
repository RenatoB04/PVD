# Decisões do projeto

| Problema | Alteração | Resultado |
|---|---|---|
| Crítico instável (alternava entre PuOr e BrBG) | Considerar a gravidade das críticas, incluir o código no contexto e usar validações determinísticas. | Duas de três figuras passaram de não aprovadas para aprovadas à primeira iteração. |
| Histograma escolhido para uma comparação de categorias | Acrescentar o tipo de análise e verificar se a geometria escolhida é adequada à pergunta. | O seletor pode rejeitar gráficos possíveis, mas inadequados à análise. |
| Unidades inconsistentes (GWh e percentagem) | Usar `unit_of()` para escolher a unidade a partir da medida. | As unidades apresentadas correspondem à medida do gráfico. |
| Validador por expressão regular rejeitava código válido | Tornar o padrão mais flexível e apresentar mensagens específicas. | Menos rejeições incorretas de código válido. |
| Limiar de distinção de cores pouco exigente | Aumentar o limiar das paletas qualitativas para ΔE ≥ 20 e usar também redundância visual. | Mais pares de cores semelhantes são assinalados para revisão. |

Os limiares de cor são heurísticas do projeto, não regras retiradas do livro. Os critérios usados estão descritos em `figures/cvd/palette_conformity.md`.

