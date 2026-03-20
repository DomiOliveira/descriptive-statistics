# -*- coding: utf-8 -*-
"""
Created on Fri Apr 18 21:09:55 2025

@author: Domingas Oliveira
"""

#%%
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

#%%
dados_hora = pd.read_csv("dados_horario_preenchido.csv")
dados_hora['datah'] = pd.to_datetime(dados_hora['datah'])
dados_hora['hora'] = dados_hora['datah'].dt.hour
dados_hora_grouped = dados_hora.groupby('hora')[['pm25', 'pm10']].mean().reset_index()

#%% comportamento diário
dados_hora = pd.read_csv("dados_horario_preenchido.csv")
dados_hora['datah'] = pd.to_datetime(dados_hora['datah'])
dados_hora = dados_hora[dados_hora['datah'].dt.year == 2023]
dados_hora['data'] = dados_hora['datah'].dt.date
dados_diarios = dados_hora.groupby('data')[['pm25', 'pm10']].mean().reset_index()

#%% GRÁFICO DE LINHA PERÍODO SECO E CHUVOSO - ÁREA URBANA E PERIURBANA

sns.set_theme(style="ticks", font="Times New Roman", font_scale=1.2)  
plt.rcParams['axes.edgecolor'] = 'black'
plt.rcParams['axes.linewidth'] = 1.5
plt.rcParams['xtick.color'] = 'black'
plt.rcParams['ytick.color'] = 'black'
dados_hora = pd.read_csv("dados_horario_preenchido.csv")
dados_hora['datah'] = pd.to_datetime(dados_hora['datah'])
dados_hora['hora'] = dados_hora['datah'].dt.hour
dados_hora['mes'] = dados_hora['datah'].dt.month
periodo_chuvoso = list(range(12, 13)) + list(range(1, 7))  
periodo_seco = list(range(7, 12))  

dados_hora['Período'] = 'Seco'
dados_hora.loc[dados_hora['mes'].isin(periodo_chuvoso), 'Período'] = 'Chuvoso'
areas_urbanas = ["Caranazal", "Jardim Santarém", "Alvorada", "Maracanã", "São Cristovão",
                 "Caranazal 1", "Amparo", "Santíssimo", "Maracanã 1", "Santarenzinho",
                 "Aldeia", "Diamantino"]

areas_periurbanas = ["Ramal dos Coelhos", "São Pedro", "Alter do Chão 1", "Alter do Chão 2",
                     "Cucurunã", "Alter do Chão 3", "Alter do Chão 4"]

dados_hora['Área'] = 'Geral'
dados_hora.loc[dados_hora['local'].isin(areas_urbanas), 'Área'] = 'Urbana'
dados_hora.loc[dados_hora['local'].isin(areas_periurbanas), 'Área'] = 'Periurbana'

# Função para agrupar dados
def agrupar_por_periodo(df, periodo):
    dados_filtrados = df[df['Período'] == periodo]
    agrupado = dados_filtrados.groupby(['hora', 'Área'])[['pm25', 'pm10']].mean().reset_index()
    dados_geral = dados_filtrados.groupby('hora')[['pm25', 'pm10']].mean().reset_index()
    dados_geral['Área'] = 'Geral'
    return pd.concat([agrupado, dados_geral], ignore_index=True)

dados_chuvoso = agrupar_por_periodo(dados_hora, 'Chuvoso')
dados_seco = agrupar_por_periodo(dados_hora, 'Seco')
y_min = min(dados_chuvoso['pm25'].min(), dados_chuvoso['pm10'].min(),
            dados_seco['pm25'].min(), dados_seco['pm10'].min())
y_max = max(dados_chuvoso['pm25'].max(), dados_chuvoso['pm10'].max(),
            dados_seco['pm25'].max(), dados_seco['pm10'].max())

margin = 0.1 * (y_max - y_min)
y_min = max(0, y_min - margin)
y_max = y_max + margin

fig, axes = plt.subplots(2, 2, figsize=(16, 12), sharex=True)
cores = {"Urbana": "#1f77b4", "Periurbana": "#ff7f0e", "Geral": "#2ca02c"}

# Gráficos PM2.5 - Chuvoso
sns.lineplot(data=dados_chuvoso, x='hora', y='pm25', hue='Área', palette=cores, style='Área',
             markers=True, dashes=False, ax=axes[0, 0], linewidth=2.5, markersize=10)
axes[0, 0].set_title("(A) PM2.5 - Período Chuvoso", fontsize=16)
axes[0, 0].set_ylabel("Concentração de PM2.5 (µg/m³)", fontsize=16, labelpad=10)
axes[0, 0].set_ylim(y_min, y_max)
handles, labels = axes[0, 0].get_legend_handles_labels()
axes[0, 0].legend(handles, labels, title='Área')

# Gráficos PM2.5 - Seco
sns.lineplot(data=dados_seco, x='hora', y='pm25', hue='Área', palette=cores, style='Área',
             markers=True, dashes=False, ax=axes[0, 1], linewidth=2.5, markersize=10)
axes[0, 1].set_title("(B) PM2.5 - Período Seco", fontsize=16)
axes[0, 1].set_ylabel("Concentração de PM2.5 (µg/m³)", fontsize=16, labelpad=10)
axes[0, 1].set_ylim(y_min, y_max)
axes[0, 1].get_legend().remove()

# Gráficos PM10 - Chuvoso
sns.lineplot(data=dados_chuvoso, x='hora', y='pm10', hue='Área', palette=cores, style='Área',
             markers=True, dashes=False, ax=axes[1, 0], linewidth=2.5, markersize=10)
axes[1, 0].set_title("(C) PM10 - Período Chuvoso", fontsize=16)
axes[1, 0].set_ylabel("Concentração de PM10 (µg/m³)", fontsize=16, labelpad=10)
axes[1, 0].set_ylim(y_min, y_max)
axes[1, 0].get_legend().remove()

# Gráficos PM10 - Seco
sns.lineplot(data=dados_seco, x='hora', y='pm10', hue='Área', palette=cores, style='Área',
             markers=True, dashes=False, ax=axes[1, 1], linewidth=2.5, markersize=10)
axes[1, 1].set_title("(D) PM10 - Período Seco", fontsize=16)
axes[1, 1].set_ylabel("Concentração de PM10 (µg/m³)", fontsize=16, labelpad=10)
axes[1, 1].set_ylim(y_min, y_max)
axes[1, 1].get_legend().remove()


ticks = range(0, 24, 2)
for ax in axes.flat:
    ax.set_xticks(ticks)
    ax.set_xticklabels([f'{h:02d}:00' for h in ticks], rotation=45)
    ax.grid(True, axis='y', linestyle='--', alpha=0.3)
    ax.grid(False, axis='x') 
    ax.set_xlabel("Hora do dia", fontsize=16)
    ax.set_facecolor('white')

    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_edgecolor('black')
        spine.set_linewidth(1.5)
    
    ax.tick_params(axis='both', which='major', 
                   length=6, width=1.5, 
                   color='black', labelsize=16)

plt.tight_layout()
plt.savefig("grafico_linha_pt.png", dpi=300, bbox_inches='tight', facecolor='white')
plt.show()