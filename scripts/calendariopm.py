# -*- coding: utf-8 -*-
"""
Created on Tue Nov 26 15:56:44 2024

@author: 99dom
"""
import pandas as pd
import calmap
import matplotlib.pyplot as plt
import matplotlib as mpl

#pip install calmap

#%%
dados = pd.read_csv("medias_diarias_preenchidos_do_horario.csv")

#%%
df = dados[['data', 'pm25']]

#%%
df.set_index('data', inplace=True)

#%%

df.index = pd.to_datetime(df.index)
#%%

df_2023 = df[df.index.year == 2023]
#%% 
plt.figure(figsize=(16, 12))  
ax = calmap.yearplot(df_2023['pm25'], year=2023, cmap="YlOrBr", fillcolor='#D3D3D3', linewidth=0.5)
plt.title('', fontsize=16)
sm = plt.cm.ScalarMappable(cmap="YlOrBr", norm=mpl.colors.Normalize(vmin=df_2023['pm25'].min(), vmax=df_2023['pm25'].max()))
sm.set_array([])  
plt.colorbar(sm, ax=ax, label='PM2.5 (µg/m³)', orientation='horizontal')
plt.savefig("calendariopm25.png", dpi=300, bbox_inches='tight', pad_inches=0.1)  # Salva o gráfico com alta resolução e margem ajustada
plt.show()
