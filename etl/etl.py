import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv('../data/cars.csv', encoding='latin1')


df = df.dropna()

dim_marca = df[['Make']].drop_duplicates().reset_index(drop=True)
dim_marca['id_marca'] = dim_marca.index + 1

dim_modelo = df[['Model']].drop_duplicates().reset_index(drop=True)
dim_modelo['id_modelo'] = dim_modelo.index + 1

dim_combustivel = df[['Fuel']].drop_duplicates().reset_index(drop=True)
dim_combustivel['id_combustivel'] = dim_combustivel.index + 1

dim_tempo = df[['Year']].drop_duplicates().reset_index(drop=True)
dim_tempo['id_tempo'] = dim_tempo.index + 1

fato = df.merge(dim_marca, on='Make')          .merge(dim_modelo, on='Model')          .merge(dim_combustivel, on='Fuel')          .merge(dim_tempo, on='Year')

fato = fato[['id_marca','id_modelo','id_combustivel','id_tempo','MSRP','HP','MPG']]

engine = create_engine('postgresql://postgres:lorenzo@localhost:5432/car_dw')

dim_marca.to_sql('dim_marca', engine, if_exists='replace', index=False)
dim_modelo.to_sql('dim_modelo', engine, if_exists='replace', index=False)
dim_combustivel.to_sql('dim_combustivel', engine, if_exists='replace', index=False)
dim_tempo.to_sql('dim_tempo', engine, if_exists='replace', index=False)
fato.to_sql('fato_carro', engine, if_exists='replace', index=False)

print("ETL concluído!")
