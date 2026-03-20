# -*- coding: utf-8 -*-
"""
Created on Wed May 28 10:42:40 2025

@author: Domingas Oliveira
"""

#%% 
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import MaxNLocator
import numpy as np

#%% dados de temperatura e umidade
df_temp_ur = pd.read_csv("medias_mensais_temp_ur.csv")
df_temp_ur['ano_mes'] = pd.to_datetime(df_temp_ur['ano_mes'])

#%% dados de precipitação
df_prec = pd.read_csv("254000_Chuvas_2023.csv", sep=';', decimal=',')
df_prec['Data'] = pd.to_datetime(df_prec['Data'], format="%d/%m/%Y")
df_prec['ano_mes'] = df_prec['Data'].dt.to_period('M').dt.to_timestamp()
df_prec_mensal = df_prec.groupby('ano_mes')['Total'].sum().reset_index()

#%% Merge de temp/ur com precipitação
df_merged = pd.merge(df_temp_ur, df_prec_mensal, on='ano_mes', how='inner')
df_merged.rename(columns={'Total': 'precipitacao_mm'}, inplace=True)

#%% dados de queimadas
df_queimadas = pd.read_excel("Domingas queimadas.xlsx")
df_queimadas['ano_mes'] = pd.to_datetime('2023-' + df_queimadas['mes'].astype(str).str.zfill(2))
df_queimadas.rename(columns={'queimadas - 2023': 'queimada'}, inplace=True)

#%% Merge final com queimadas
df_final = pd.merge(df_merged, df_queimadas[['ano_mes', 'queimada']], on='ano_mes', how='left')

#%% Gráfico com quatro variáveis e três eixos Y

plt.style.use('seaborn-v0_8-white')
plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman'],
    'mathtext.fontset': 'stix',
    'font.size': 11,
    'axes.labelsize': 11,
    'axes.titlesize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'axes.linewidth': 1.0,
    'grid.linewidth': 0.5,
    'lines.linewidth': 1.8,
    'figure.dpi': 600,
    'savefig.dpi': 600,
    'savefig.format': 'tiff',
    'savefig.bbox': 'tight'
})

fig, ax1 = plt.subplots(figsize=(9, 4.5))  # Temperatura
ax2 = ax1.twinx()  # Umidade
ax3 = ax1.twinx()  # Precipitação
ax4 = ax1.twinx()  # Queimadas (eixo adicional à esquerda)

# Deslocamento dos eixos
ax3.spines['right'].set_position(('outward', 50))
ax4.spines['left'].set_position(('outward', 50))
ax4.yaxis.set_label_position('left')
ax4.yaxis.set_ticks_position('left')

temp_color = '#d62728'
ur_color = '#2ca02c'
prec_color = '#1f77b4'
queimada_color = 'orange'

# Temperatura
temp_line = ax1.plot(df_final['ano_mes'], df_final['temp'], color=temp_color, marker='o',
                     markersize=5, label='Temperatura (°C)', zorder=4)
ax1.set_ylabel('Temperatura (°C)', color=temp_color)
ax1.tick_params(axis='y', colors=temp_color)
ax1.set_xlabel('2023')
ax1.grid(axis='y', linestyle=':', alpha=0.6)

# Umidade
ur_line = ax2.plot(df_final['ano_mes'], df_final['ur'], color=ur_color, marker='D',
                   markersize=5, label='Umidade relativa (%)', zorder=3)
ax2.set_ylabel('Umidade relativa (%)', color=ur_color)
ax2.tick_params(axis='y', colors=ur_color)

# Precipitação
ax3.bar(df_final['ano_mes'], df_final['precipitacao_mm'], width=15, color=prec_color,
        alpha=0.85, edgecolor=prec_color, label='Precipitação (mm)', zorder=1)
ax3.set_ylabel('Precipitação (mm)', color=prec_color)
ax3.tick_params(axis='y', colors=prec_color)

# Queimadas 
queimada_line = ax4.plot(df_final['ano_mes'], df_final['queimada'], color=queimada_color,
                         marker='s', linestyle='-', markersize=5, label='Incêndios florestais', zorder=2)
ax4.set_ylabel('Incêndios florestais', color=queimada_color)
ax4.tick_params(axis='y', colors=queimada_color)

#  para não confundir
ax1.yaxis.set_tick_params(labelright=False)

# 12 meses
ax1.set_xticks(pd.date_range(start='2023-01-01', end='2023-12-01', freq='MS'))
ax1.set_xticklabels(['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun',
                     'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'])

# Legenda
handles = temp_line + ur_line + queimada_line + [plt.Rectangle((0, 0), 1, 1, fc=prec_color, alpha=0.85)]
labels = ['Temperatura (°C)', 'Umidade relativa (%)', 'Incêndios florestais', 'Precipitação (mm)']
ax1.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.5, 1.15),
           ncol=4, frameon=False, fontsize=10)

# Layout
plt.subplots_adjust(top=0.85, bottom=0.15, left=0.15, right=0.85)
plt.savefig('2grafico_climatico_4_variaveis_eixo_queimada_separado-PT.png', dpi=600)
# plt.savefig('grafico_climatico.pdf', dpi=600)
plt.show()
