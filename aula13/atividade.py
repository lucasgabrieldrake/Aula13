import pandas as pd

df_vendas = pd.read_excel('vendas_roupas.xlsx')

print(df_vendas.head())
print(df_vendas.columns)

print('\nTotal de unidades vendidas:')
print(df_vendas['Unidades Vendidas'].sum())

print('\nMédia dos preços dos produtos:')
print(df_vendas['Preço por Unidade (R$)'].mean())

print('\nMaior faturamento:')
print(df_vendas['Faturamento Total (R$)'].max())

print('\nMenor faturamento:')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nProdutos com avaliação baixa:')
print(df_vendas[df_vendas['Satisfação'] == 'BAIXO'])

print('\nProdutos com avaliação Muito Alto: ')
print(df_vendas[df_vendas['Satisfação'] == 'MUITO ALTO'])

media_faturamento = df_vendas['Faturamento Total (R$)'].mean()
produto_acima_media = df_vendas [df_vendas['Faturamento Total (R$)'] > media_faturamento]
print(produto_acima_media[['Produto', 'Faturamento Total (R$)' ]])