# Relatório de qualidade dos dados

## Resumo
- Linhas brutas: 310,745
- Linhas finais (grão freguesia): 310,745
- Linhas agregadas por concelho: 38,225
- Período: 2020-11 a 2026-07
- Distritos: 18
- Concelhos distintos no ficheiro por freguesia (inclui 'OUTROS'): 296
- Concelhos (sem 'OUTROS'): 278
- Registos sem freguesia: 1,644
- Removidas por data/consumo inválidos: 0
- Linhas 'OUTROS' (marcadas, excluídas do agregado por concelho): 1,730
- Valores negativos: 395 (ação: substituir por nulo)
- Duplicados exatos removidos: 0
- Chaves repetidas (data, freguesia, tensão): 0

As linhas 'OUTROS' são agregados residuais sem identificação de concelho e não entram no ficheiro agregado por concelho.

## Decisões do LLM sobre as colunas
| Coluna bruta | Ação | Nome final | Justificação |
|---|---|---|---|
| data | renomear | data | Manter coluna de referência temporal. |
| distrito | renomear | distrito | Identificação geográfica de distrito. |
| coddistrito | renomear | cod_distrito | Normalização do nome da coluna. |
| concelho | renomear | concelho | Identificação geográfica de concelho. |
| coddistritoconcelho | renomear | cod_concelho | Normalização do nome da coluna. |
| freguesia | renomear | freguesia | Identificação geográfica de freguesia. |
| coddistritoconcelhofreguesia | renomear | cod_freguesia | Normalização do nome da coluna. |
| nivel_de_tensao | renomear | nivel_tensao | Normalização do nome da coluna. |
| energia_ativa_kwh | renomear | consumo_kwh | Normalização do nome da coluna. |
| ano | remover | - | Redundante, derivável da coluna data. |
| mes | remover | - | Redundante, derivável da coluna data. |
| mes_int | remover | - | Redundante, derivável da coluna data. |

## Observações sugeridas pelo LLM

Estas observações são sugestões do modelo e não substituem a validação dos dados.

- Presença de valores negativos no consumo, possivelmente associados a acertos de faturação ou injeção na rede, que devem ser tratados como nulos.
- A coluna freguesia apresenta valores nulos, sugerindo falta de granularidade em certos registos.
- Os prefixos 'OUTROS' indicam a existência de consumos agregados que não permitem a desagregação ao nível do concelho.
- A estrutura de códigos de distrito e concelho apresenta inconsistências de preenchimento (ex: '10--'), exigindo limpeza de caracteres especiais.
- O conjunto de dados cobre um período temporal extenso, sendo necessário garantir a consistência do formato da data.
- A elevada cardinalidade na coluna de consumo sugere dados de faturação reais e não estimativas arredondadas.
