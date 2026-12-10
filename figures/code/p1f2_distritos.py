# Gerado automaticamente pelo grafo LangGraph. Correr a partir da raiz do projeto.
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
DATA_PATH = 'data/clean/f2_distrito.csv'
OUTPUT_PATH = 'figures/p1f2_distritos.png'
Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)

import matplotlib.pyplot as plt
import pandas as pd

# Ler os dados
df = pd.read_csv(DATA_PATH)

# Ordenar por valor (maior no topo para o Cleveland dot plot)
df = df.sort_values(by="total_gwh", ascending=True).reset_index(drop=True)

# Mapeamento de cores por região (Paleta Colorblind-friendly)
cores_regiao = {
    "Norte": "#0072B2",
    "Centro": "#E69F00",
    "Lisboa e Vale do Tejo": "#D55E00",
    "Alentejo": "#009E73",
    "Algarve": "#CC79A7",
}

# Configuração da figura
fig, ax = plt.subplots(figsize=(10, 8))

# Linhas horizontais e pontos para cada distrito
for i, row in df.iterrows():
    ax.hlines(
        y=row["distrito"],
        xmin=0,
        xmax=row["total_gwh"],
        color="#cccccc",
        linestyle="--",
        linewidth=1,
        zorder=1,
    )
    ax.scatter(
        row["total_gwh"],
        row["distrito"],
        color=cores_regiao.get(row["regiao"], "#333333"),
        s=80,
        zorder=2,
        label=row["regiao"],
    )

# Garantir que a legenda mostra apenas uma entrada por região única
handles, labels = ax.get_legend_handles_labels()
by_label = dict(zip(labels, handles))
ax.legend(
    by_label.values(),
    by_label.keys(),
    title="Região",
    loc="center left",
    bbox_to_anchor=(1.02, 0.5),
    frameon=False,
)

# Grelha vertical suave
ax.grid(axis="x", linestyle=":", alpha=0.6, color="#999999", zorder=0)

# Rótulos e título
ax.set_xlabel("Consumo Total (GWh)")
ax.set_ylabel("Distrito")
ax.set_title("Consumo Total de Eletricidade por Distrito (2025)", pad=15)

# Limpar espinhas desnecessárias (Wilke principle)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#cccccc")
ax.spines["bottom"].set_color("#cccccc")

# Ajustar limites do eixo X para dar espaço aos pontos
ax.set_xlim(left=0)

# Gravar figura
plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight")
plt.close()
