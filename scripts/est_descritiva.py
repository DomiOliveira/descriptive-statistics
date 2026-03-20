# -*- coding: utf-8 -*-
"""
Created on Sat Apr 26 15:33:41 2025

@author: Domingas Oliveira
"""

#%%
import pandas as pd

#%%
dados_hora = pd.read_csv("dados_horario_preenchido.csv")

dados_hora['datah'] = pd.to_datetime(dados_hora['datah'])

dados_hora = dados_hora[dados_hora['datah'].dt.year == 2023]

dados_hora['data'] = dados_hora['datah'].dt.date
dados_hora['mes'] = dados_hora['datah'].dt.month

periodo_chuvoso = list(range(1, 7))   # Janeiro a Junho
periodo_seco = list(range(7, 13))     # Julho a Dezembro


dados_hora['Período'] = 'Seco'
dados_hora.loc[dados_hora['mes'].isin(periodo_chuvoso), 'Período'] = 'Chuvoso'

#%% Definir áreas urbanas e periurbanas
areas_urbanas = ["Caranazal", "Jardim Santarém", "Alvorada", "Maracanã", "São Cristovão",
                 "Caranazal 1", "Amparo", "Santíssimo", "Maracanã 1", "Santarenzinho",
                 "Aldeia", "Diamantino"]

areas_periurbanas = ["Ramal dos Coelhos", "São Pedro", "Alter do Chão 1", "Alter do Chão 2",
                     "Cucurunã", "Alter do Chão 3", "Alter do Chão 4"]

dados_hora['Área'] = 'Urbana'
dados_hora.loc[dados_hora['local'].isin(areas_periurbanas), 'Área'] = 'Periurbana'


#%% Agrupar  média diária de PM2.5 e PM10
dados_diarios = dados_hora.groupby(['data', 'Área', 'Período'])[['pm25', 'pm10', 'temp', 'ur']].mean().reset_index()

#%% Estatísticas descritivas
estatisticas = dados_diarios.groupby(['Área', 'Período'])[['pm25', 'pm10', 'temp', 'ur']].describe().round(2)

print(estatisticas)

estatisticas.to_excel("estatistica_geral.xlsx")



