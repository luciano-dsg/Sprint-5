import pandas as pd
import plotly.express as px
import streamlit as st

st.header('Análise de anúncios de venda de carros')
st.write('Explore a distribuição de quilometragem e a relação com o preço dos anúncios.')
car_data = pd.read_csv('vehicles.csv') # lendo os dados
hist_button = st.checkbox('Criar histograma') # criar um botão
if hist_button: # se o botão for clicado
    st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros') # escrever uma mensagem

    # criar um histograma
    fig = px.histogram(car_data, x="odometer")
            
    # exibir um gráfico Plotly interativo
    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.checkbox('Criar gráfico de dispersão')

if scatter_button:
    st.write('Criando um gráfico de dispersão entre quilometragem e preço')
    fig_2 = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig_2, use_container_width=True)
