# Gerado automaticamente pelo grafo LangGraph. Correr a partir da raiz do projeto.
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
DATA_PATH = 'data/clean/p1_concelho_2025.csv'
OUTPUT_PATH = 'figures/p1f2_concelhos.png'
Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)

import matplotlib.pyplot as plt
import pandas as pd

# Ler os dados
df = pd.read_csv(DATA_PATH)

# Selecionar os 40 concelhos com maior consumo total_gwh, ordenados do menor para o maior
# para que o maior fique no topo no gráfico de dispersão com eixo y invertido ou ordenação correta.
df_top40 = df.nlargest(40, "total_gwh").sort_values("total_gwh", ascending=True)

# Cores especificadas para as regiões
cores_regioes = {
    "Norte": "#0072B2",
    "Centro": "#E69F00",
    "Lisboa e Vale do Tejo": "#D55E00",
    "Alentejo": "#009E73",
    "Algarve": "#CC79A7",
}

# Criar a figura
fig, ax = plt.subplots(figsize=(10, 12))

# Desenhar linhas horizontais ténues e pontos
for idx, row in df_top40.reset_index(drop=True).iterrows():
    cor = cores_regioes.get(row["regiao"], "#333333")
    ax.hlines(
        y=idx, xmin=0, xmax=row["total_gwh"], color="#cccccc", linewidth=1, zorder=1
    )
    ax.scatter(
        row["total_gwh"],
        idx,
        color=cor,
        s=40,
        zorder=2,
    )

# Configurar o eixo Y com os nomes dos concelhos
ax.set_yticks(range(len(df_top40)))
ax.set_yticklabels(df_top40["concelho"], fontsize=9)

# Rótulos e título
ax.set_xlabel("GWh", fontsize=11)
ax.set_ylabel("Concelho", fontsize=11)
ax.set_title(
    "Os 40 concelhos com maior consumo de eletricidade em 2025",
    fontsize=13,
    pad=15,
    fontweight="bold",
    loc="left",
)

# Grelha suave apenas no eixo X
ax.grid(axis="x", linestyle="--", alpha=0.5, color="#cccccc")
ax.grid(axis="y", visible=False)

# Remover contornos desnecessários
for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)

# Legenda fora da área dos dados
handles = [
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=color, markersize=8, label=regiao)
    for regiao, color in cores_regioes.items()
]
ax.legend(
    handles=handles,
    title="Região",
    loc="center left",
    bbox_to_anchor=(1.02, 0.5),
    frameon=False,
)

# Ajustar limites do eixo X para começar em zero
ax.set_xlim(left=0)

plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight")
plt.close()
