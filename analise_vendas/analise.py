import pandas as pd
import matplotlib.pyplot as plt


# Criando o dataframe


df_vendas = pd.DataFrame({
    'Produto':['Camisa','Mini saia','Calça jeans','Cropped','Saia midi','Short','Bermuda','Calça legging','Camiseta','Body'],
    'Jan':[80,100,95,110,78,103,120,90,100,85],
    'Fev':[100,98,90,130,125,86,93,75,115,90],
    'Mar':[90,84,105,107,99,111,120,91,79,100],
    'Abr':[95,101,89,77,116,123,94,80,110,78],
    'Mai':[105,100,85,92,130,108,110,90,86,104],
    'Jun':[85,86,92,100,107,110,115,102,90,75]})

df_melt = df_vendas.melt(id_vars=['Produto'],var_name='Mês',value_name='Vendas',ignore_index=False)
ordem_meses = ['Jan','Fev','Mar','Abr','Mai','Jun']
df_melt['Mês'] = pd.Categorical(df_melt['Mês'],categories= ordem_meses,ordered=True)
df_melt = df_melt.sort_values('Mês')
#print(df_melt)


# Plotando gráficos para análise
# Evolução das vendas por mês


dados = plt.figure(figsize=(12, 14))
dados.suptitle('Análise vendas 1º semestre')

df_vendas_mes = df_melt.groupby('Mês')['Vendas'].sum()
df_vendas_mes = df_vendas_mes.reset_index()
#print(df_vendas_mes)

plt.subplot(4,1,1)
plt.plot(df_vendas_mes['Mês'],df_vendas_mes['Vendas'],marker='o')
plt.title('Evolução de vendas 1º semestre')
plt.xlabel('Mês')
plt.ylabel('Vendas totais')
plt.axis(ymin=950,ymax=1020)
plt.grid(linestyle='--',alpha=0.4)


# Comparação de vendas por produto 


df_vendas_produto = df_melt.groupby('Produto')['Vendas'].sum()
df_vendas_produto = df_vendas_produto.reset_index()
#print(df_vendas_produto)

plt.subplot(4,1,2)
plt.bar(df_vendas_produto['Produto'],df_vendas_produto['Vendas'],width=0.4,zorder=2)
plt.title('Vendas totais por produto')
plt.xlabel('Produtos')
plt.ylabel('Vendas totais')
plt.xticks(df_vendas_produto['Produto'])
plt.yticks([0,200,400,600])
plt.grid(axis='y',linestyle='--',alpha=0.4,zorder=0)


# Proporção de vendas por mês


plt.subplot(4,1,(3,4))
plt.pie(df_vendas_mes['Vendas'],labels=df_vendas_mes['Mês'],autopct='%1.1f%%',startangle=90)
plt.title('Proporção de vendas no mês de Janeiro')



plt.subplots_adjust(hspace=1.0)
plt.savefig('analise_vendas.png')
plt.show()




