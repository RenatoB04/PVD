# Gerado automaticamente pelo grafo LangGraph. Correr a partir da raiz do projeto.
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
DATA_PATH = 'data/clean/f2_concelho_mes.csv'
OUTPUT_PATH = 'figures/p1f2_concelho_mes.png'
Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)

import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import pandas as pd
import numpy as np
import seaborn as sns

# Leitura dos dados
df = pd.read_csv(DATA_PATH)

# Ordem cronológica dos meses
meses_ordem = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
df["mes_nome"] = pd.Categorical(df["mes_nome"], categories=meses_ordem, ordered=True)

# Agregação para encontrar os 40 concelhos com maior consumo total em 2025
concelhos_totais = df.groupby("concelho")["consumo_gwh"].sum()
top_40_concelhos = concelhos_totais.nlargest(40).index

# Filtrar o DataFrame para o top 40
df_top40 = df[df["concelho"].isin(top_40_concelhos)].copy()

# Criar a tabela pivô (linhas = concelhos ordenados decrescentemente por total, colunas = meses)
pivot_df = df_top40.pivot_table(
    index="concelho", 
    columns="mes_nome", 
    values="consumo_gwh", 
    aggfunc="sum"
)

# Ordenar as linhas pelo valor total decrescente (maior em cima)
totais_top40 = pivot_df.sum(axis=1).sort_values(ascending=False)
pivot_df = pivot_df.loc[totais_top40.index]

# Configuração da figura (Wilke style: limpa, sem excessos)
fig, ax = plt.subplots(figsize=(10, 10))

# Como valores podem conter pequenos resíduos ou zeros, garantimos valores estritamente positivos para LogNorm
pivot_df_pos = pivot_df.clip(lower=1e-3)

# Heatmap com escala logarítmica (LogNorm) e paleta sequencial (viridis)
cax = ax.imshow(
    pivot_df_pos.values, 
    cmap="viridis", 
    norm=mcolors.LogNorm(vmin=pivot_df_pos.values.min(), vmax=pivot_df_pos.values.max()),
    aspect="auto"
)

# Configurar eixos
ax.set_xticks(range(len(meses_ordem)))
ax.set_xticklabels(meses_ordem, fontsize=9)
ax.set_yticks(range(len(pivot_df.index)))
ax.set_yticklabels(pivot_df.index, fontsize=8)

# Rótulos e título
ax.set_xlabel("Mês", fontsize=10)
ax.set_ylabel("Concelho (Top 40 por consumo total)", fontsize=10)
ax.set_title("Evolução Mensal do Consumo de Eletricidade nos 40 Concelhos com Maior Consumo (2025)", fontsize=11, pad=12)

# Barra de cor com rótulo em GWh (estritamente a unidade GWh, conforme instrução)
cbar = fig.colorbar(cax, ax=ax, fraction=0.046, pad=0.04)
cbar.set_label("GWh", fontsize=10)

# Ajustar disposições
plt.tight_layout()

# Gravar a figura
plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight")
plt.close()
