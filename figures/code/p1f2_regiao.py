# Gerado automaticamente pelo grafo LangGraph. Correr a partir da raiz do projeto.
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
DATA_PATH = 'data/clean/f2_regiao.csv'
OUTPUT_PATH = 'figures/p1f2_regiao.png'
Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)

import matplotlib.pyplot as plt
import pandas as pd

# Ler os dados
df = pd.read_csv(DATA_PATH)

# Agrupar e ordenar para obter as 5 regiões com maior consumo, da menor para a maior (para o barh ficar com a maior no topo)
df_top5 = df.nlargest(5, "total_gwh").sort_values("total_gwh", ascending=True)

# Cores especificadas para as regiões
cores_regioes = {
    "Norte": "#0072B2",
    "Centro": "#E69F00",
    "Lisboa e Vale do Tejo": "#D55E00",
    "Alentejo": "#009E73",
    "Algarve": "#CC79A7",
}

cores = [cores_regioes.get(reg, "#0072B2") for reg in df_top5["regiao"]]

# Configuração da figura
fig, ax = plt.subplots(figsize=(10, 6))

# Criar barras horizontais
bars = ax.barh(df_top5["regiao"], df_top5["total_gwh"], color=cores)

# Definir limites do eixo X para começar em zero e dar folga para os rótulos
max_val = df_top5["total_gwh"].max()
ax.set_xlim(0, max_val * 1.15)

# Adicionar os valores junto a cada barra
for bar in bars:
    width = bar.get_width()
    ax.text(
        width + (max_val * 0.02),
        bar.get_y() + bar.get_height() / 2,
        f"{width:,.1f} GWh",
        ha="left",
        va="center",
        fontsize=10,
        color="#333333",
    )

# Estética e formatação inspirada em Claus Wilke
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#CCCCCC")
ax.spines["bottom"].set_color("#CCCCCC")

ax.xaxis.grid(True, linestyle="--", alpha=0.5, color="#CCCCCC")
ax.set_axisbelow(True)

ax.set_xlabel("Consumo total (GWh)", fontsize=11, labelpad=10)
ax.set_ylabel("", fontsize=11)

# Título informativo
plt.title(
    "Consumo total de eletricidade por região em 2025 (Top 5)",
    fontsize=14,
    pad=15,
    fontweight="bold",
    loc="left",
)

plt.tight_layout()

# Guardar figura
plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight")
plt.close()
