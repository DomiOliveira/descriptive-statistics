# -*- coding: utf-8 -*-
"""
Created on Fri Dec 13 21:26:37 2024

@author: Domingas Oliveira
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib as mpl

# =======================
# Estilo de visualização
# =======================
mpl.rcParams['font.family'] = 'Times New Roman'
mpl.rcParams['font.size'] = 14
sns.set(style='whitegrid')

# =======================
# Leitura e preparação dos dados
# =======================
dados = pd.read_csv("medias_mensais.csv")

dados['ano_mes'] = pd.to_datetime(dados['ano_mes'])
dados['mes_num'] = dados['ano_mes'].dt.month

meses = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
         "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

dados['mes'] = dados['mes_num'].apply(lambda x: meses[x-1])
dados['mes'] = pd.Categorical(dados['mes'], categories=meses, ordered=True)

# =======================
# Ordem dos locais
# =======================
ordem_local = [
    "Ramal dos Coelhos", "São Pedro", "Alter do Chão 1", "Alter do Chão 2",
    "Cucurunã", "Alter do Chão 3", "Alter do chão 4",
    "Caranazal", "Jardim Santarém", "Alvorada", "São Cristóvão", "Caranazal 1",
    "Amparo", "Santíssimo", "Maracanã", "Santarenzinho", "Aldeia", "Diamantino", "Maracanã 1"
]

codigos = {
    "Ramal dos Coelhos": "PU-01", "São Pedro": "PU-02",
    "Alter do Chão 1": "PU-03", "Alter do Chão 2": "PU-04",
    "Cucurunã": "PU-05", "Alter do Chão 3": "PU-06", "Alter do chão 4": "PU-07",
    "Caranazal": "U-01", "Jardim Santarém": "U-02", "Alvorada": "U-03",
    "São Cristóvão": "U-04", "Caranazal 1": "U-05", "Amparo": "U-06",
    "Santíssimo": "U-07", "Maracanã": "U-08", "Santarenzinho": "U-09",
    "Aldeia": "U-10", "Diamantino": "U-11", "Maracanã 1": "U-12"
}

# Filtro e ordenação
dados = dados[dados['local'].isin(ordem_local)].copy()
dados['local'] = pd.Categorical(dados['local'], categories=ordem_local, ordered=True)
dados['codigo'] = dados['local'].map(codigos)

# =======================
# figura
# =======================
fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(24, 10),
    sharey=True,
    gridspec_kw={'wspace': 0.1}
)

# =======================
# Heatmap PM2.5
# =======================
pm25_pivot = dados.pivot_table(
    index="mes",
    columns="codigo",
    values="pm25",
    aggfunc="mean"
)

sns.heatmap(
    pm25_pivot,
    cmap="YlOrBr",
    annot=True,
    fmt=".1f",
    linewidths=0.5,
    cbar_kws={'label': r'PM$_{2.5}$ (µg/m$^3$)', 'shrink': 0.8},
    ax=ax1,
    vmin=0,
    vmax=70,
    annot_kws={'size': 12}
)

ax1.set_title(r'(A) PM$_{2.5}$', pad=20, fontsize=16)
ax1.set_xlabel('Locations', labelpad=15)
ax1.set_ylabel('Months', labelpad=15)

# =======================
# Heatmap PM10
# =======================
pm10_pivot = dados.pivot_table(
    index="mes",
    columns="codigo",
    values="pm10",
    aggfunc="mean"
)

sns.heatmap(
    pm10_pivot,
    cmap="Oranges",
    annot=True,
    fmt=".1f",
    linewidths=0.5,
    cbar_kws={'label': r'PM$_{10}$ (µg/m$^3$)', 'shrink': 0.8},
    ax=ax2,
    vmin=0,
    vmax=70,
    annot_kws={'size': 12}
)

ax2.set_title(r'(B) PM$_{10}$', pad=20, fontsize=16)
ax2.set_xlabel('Locations', labelpad=15)
ax2.set_ylabel('')

# =======================
# Customizações
# =======================
for ax in [ax1, ax2]:
    ax.set_yticklabels(meses, rotation=0)
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')

    # Linhas sazonais
    ax.axhline(6, color='red', linewidth=1.5, alpha=0.7)
    ax.axhline(11, color='blue', linewidth=1.5, alpha=0.7)

    # Texto das estações
    ax.text(-1.8, 2.5, "Rainy Season", rotation=90,
            va='center', fontweight='bold', color='#2166ac', fontsize=12)

    ax.text(-1.8, 8.5, "Dry Period", rotation=90,
            va='center', fontweight='bold', color='#b2182b', fontsize=12)

    # Divisão urbano/periurbano
    ax.axvline(7, color='black', linewidth=1.5, alpha=0.7)

    # Rótulos inferiores
    ax.text(3.5, -1.2, 'Peri-urban areas',
            ha='center', fontsize=12, fontweight='bold', color='darkgreen')

    ax.text(14, -1.2, 'Urban areas',
            ha='center', fontsize=12, fontweight='bold', color='darkblue')

# =======================
# Legenda dos códigos
# =======================
legenda = [
    plt.Line2D([0], [0], color='w',
               label=f'{cod}: {nome}',
               marker='s', markersize=8,
               markerfacecolor='gray')
    for nome, cod in codigos.items()
]

fig.legend(
    handles=legenda,
    loc='lower center',
    bbox_to_anchor=(0.5, -0.08),
    ncol=4,
    frameon=False,
    fontsize=10
)

# =======================
# Ajustes finais 
# =======================
plt.tight_layout(rect=[0, 0.08, 1, 0.95])

plt.savefig('headmap.png', dpi=600, bbox_inches='tight', facecolor='white')
plt.savefig('headmap.pdf', bbox_inches='tight', facecolor='white')

plt.show()