import pandas as pd
from pathlib import Path

# 1. Ler os arquivos
pasta_dados = Path(__file__).resolve().parent / 'dados_olist'
pedidos = pd.read_csv(pasta_dados / 'olist_orders_dataset.csv')
reviews = pd.read_csv(pasta_dados / 'olist_order_reviews_dataset.csv')
clientes = pd.read_csv(pasta_dados / 'olist_customers_dataset.csv')

print("Pedidos:", pedidos.shape)
print("Reviews:", reviews.shape)
print(pedidos.head(3))
print(pedidos.dtypes)

# 2. Exercício 1 - Quantos pedidos tem?
print("\nTotal de pedidos:", len(pedidos))

# 3. Exercício 2 - Qual a nota média?
print("\nNota média:", reviews['review_score'].mean())

# 4. Exercício 3 - Quantos deram nota 5? E nota 1?
print(reviews['review_score'].value_counts())

# 5. Exercício 4 - Qual estado mais compra? (Java: seria um GROUP BY)
print("\nTop 5 estados:")
print(clientes['customer_state'].value_counts().head(5))

# 6. Exercício 5 - Juntar as tabelas (JOIN em Java seria um loop duplo, aqui é 1 linha)
df = pedidos.merge(reviews, on='order_id', how='inner')
df = df.merge(clientes, on='customer_id', how='inner')
print("\nTabela juntada:", df.shape)
print(df[['order_id', 'customer_state', 'review_score']].head())

# 7. Desafio final do dia 2
# Qual estado tem a PIOR nota média?
print("\nPior nota média por estado:")
print(df.groupby('customer_state')['review_score'].mean().sort_values().head(5))