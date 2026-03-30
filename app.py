import streamlit as st
import pandas as pd
import requests

# Caching data to improve performance
@st.cache_data
def load_data():
    url = 'https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd'
    response = requests.get(url)
    data = response.json()
    return pd.DataFrame(data)

# Error handling for data loading
try:
    df = load_data()
except Exception as e:
    st.error('Failed to load data: {}'.format(e))
    st.stop()

# Title for the dashboard
st.title('Enhanced Cryptocurrency Dashboard')

# User controls for filtering and sorting
st.sidebar.header('User Input Features')
selected_coin = st.sidebar.selectbox('Select Coin:', df['name'])

# Filtering dataframe based on user input
filtered_data = df[df['name'] == selected_coin]

# Sorting options
sort_by = st.sidebar.selectbox('Sort By:', ['Market Cap', 'Current Price'])
if sort_by == 'Market Cap':
    filtered_data = filtered_data.sort_values(by='market_cap', ascending=False)
else:
    filtered_data = filtered_data.sort_values(by='current_price', ascending=False)

# Display the filtered and sorted data
st.subheader('Selected Coin Details')
st.write(filtered_data)

# Detailed analysis of selected coin
coin_info = requests.get(f'https://api.coingecko.com/api/v3/coins/{selected_coin.lower()}')
info_data = coin_info.json()

st.subheader('Detailed Analysis')
st.write(info_data)