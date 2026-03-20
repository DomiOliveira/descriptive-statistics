# -*- coding: utf-8 -*-
"""
Created on Mon May 12 21:03:10 2025

@author: Domingas Oliveira
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.patches as patches
import numpy as np

dados_hora = pd.read_csv("dados_horario_preenchido.csv")
dados_hora['datah'] = pd.to_datetime(dados_hora['datah'])

# Filtrar para 2023 e criar dados diários
dados_hora = dados_hora[dados_hora['datah'].dt.year == 2023]
dados_hora['data'] = dados_hora['datah'].dt.date
dados_hora['mes'] = dados_hora['datah'].dt.month

# Classificar áreas urbanas e periurbanas
areas_urbanas = ["Caranazal", "Jardim Santarém", "Alvorada", "Maracanã", "São Cristovão",
                 "Caranazal 1", "Amparo", "Santíssimo", "Maracanã 1", "Santarenzinho",
                 "Aldeia", "Diamantino"]

areas_periurbanas = ["Ramal dos Coelhos", "São Pedro", "Alter do Chão 1", "Alter do Chão 2",
                     "Cucurunã", "Alter do Chão 3", "Alter do Chão 4"]

dados_hora['Area'] = 'Urban'
dados_hora.loc[dados_hora['local'].isin(areas_periurbanas), 'Area'] = 'Periurban'

# Criar dados diários
dados_diarios = dados_hora.groupby(['data', 'Area', 'mes'])[['pm25', 'pm10']].mean().reset_index()

sns.set_theme(style="whitegrid", font="Times New Roman")
plt.rcParams.update({
    'axes.titlesize': 12,
    'axes.labelsize': 10,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'axes.linewidth': 0.8,
    'grid.alpha': 0.3
})

#Figura
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5), dpi=600)
fig.subplots_adjust(wspace=0.4, bottom=0.15)

palette = {'Urban': '#3498db', 'Periurban': '#e67e22'}
rainy_color = '#2166ac'  # Azul mais escuro
dry_color = '#d6604d'    # Vermelho mais escuro

# Calcular valor máximo global
y_max = max(dados_diarios['pm25'].max(), dados_diarios['pm10'].max()) * 1.15

def plot_seasonal_boxplot(ax, data, y_var, title):
    sns.boxplot(data=data, x='mes', y=y_var, hue='Area', 
               palette=palette, ax=ax, width=0.6, linewidth=0.7,
               order=range(1,13), fliersize=2.5, whis=1.5)
    
    # Configurações das setas - por período
    rainy_x_text = 0.30
    rainy_x_arrow = 0.26
    dry_x_text = 0.70
    dry_x_arrow = 0.74
    text_y = -0.18  
    
    # Anotação Por período
    ax.annotate('Período chuvoso',
               xy=(rainy_x_arrow, text_y),
               xytext=(rainy_x_text, text_y),
               xycoords='axes fraction', textcoords='axes fraction',
               fontsize=9, color=rainy_color, ha='left', va='center',
               arrowprops=dict(arrowstyle='->', color=rainy_color, lw=1.2, shrinkA=5, shrinkB=5))
    
   
    ax.annotate('Período seco',
               xy=(dry_x_arrow, text_y),
               xytext=(dry_x_text, text_y),
               xycoords='axes fraction', textcoords='axes fraction',
               fontsize=9, color=dry_color, ha='right', va='center',
               arrowprops=dict(arrowstyle='->', color=dry_color, lw=1.2, shrinkA=5, shrinkB=5))
    
    
    
    # Formatação científica
    if y_var == 'pm25':
        y_label = 'PM₂.₅ (µg/m³)'
    elif y_var == 'pm10':
        y_label = 'PM₁₀ (µg/m³)'
    
    ax.set_title(title, pad=10)
    ax.set_xlabel('Meses')
    ax.set_ylabel(y_label)
    ax.set_xticks(range(12))
    ax.set_xticklabels(['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 
                       'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'])
    ax.set_ylim(0, y_max)
    ax.grid(True, axis='y', linestyle=':', linewidth=0.5)
    ax.margins(y=0.15)

# Plotar os gráficos
plot_seasonal_boxplot(ax1, dados_diarios, 'pm25', '(A)')
plot_seasonal_boxplot(ax2, dados_diarios, 'pm10', '(B)')

# Legenda
handles = [
    patches.Patch(facecolor=palette['Urban'], label='Área urbana'),
    patches.Patch(facecolor=palette['Periurban'], label='Área Periurbana')
]

fig.legend(handles=handles, loc='lower center', ncol=2, 
           bbox_to_anchor=(0.5, -0.05), fontsize=9, frameon=False)

for ax in (ax1, ax2):
    ax.tick_params(axis='both', which='major', length=4, width=0.8)
    ax.get_legend().remove()

plt.savefig("boxplot.png", dpi=600, bbox_inches='tight', facecolor='white')
#plt.savefig("boxplot.png", bbox_inches='tight', facecolor='white')
plt.show()

#%% Extrair outliers para visulização

def extrair_valores_outliers(df, coluna_valor):
    outliers_lista = []

    for mes in range(1, 13):
        for area in df['Area'].unique():
            dados_filtrados = df[(df['mes'] == mes) & (df['Area'] == area)][coluna_valor]
            if dados_filtrados.empty:
                continue

            q1 = dados_filtrados.quantile(0.25)
            q3 = dados_filtrados.quantile(0.75)
            iqr = q3 - q1
            limite_inferior = q1 - 1.5 * iqr
            limite_superior = q3 + 1.5 * iqr

            outlier_vals = dados_filtrados[(dados_filtrados < limite_inferior) | (dados_filtrados > limite_superior)]

            for val in outlier_vals:
                outliers_lista.append({
                    'Poluente': coluna_valor.upper(),
                    'Mês': mes,
                    'Área': area,
                    'Valor Outlier': val
                })

    return pd.DataFrame(outliers_lista)

# Extrair outliers de PM2.5 e PM10
outliers_pm25 = extrair_valores_outliers(dados_diarios, 'pm25')
outliers_pm10 = extrair_valores_outliers(dados_diarios, 'pm10')

# Juntar as duas tabelas
outliers_valores = pd.concat([outliers_pm25, outliers_pm10]).sort_values(by=['Poluente', 'Mês', 'Área'])

# Exibir
print(outliers_valores)
