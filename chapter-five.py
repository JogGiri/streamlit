import streamlit as st
import requests


st.title('Currency Exchange Rate converter')
amount = st.number_input('Enter amount in INR', min_value=1)
target_currency = st.selectbox('Select currency', ['USD', 'EUR', 'GBP', 'JPY', 'AUD', 'CAD', 'CHF', 'CNY', 'SEK', 'NZD'])

if st.button('Convert'):
    url = 'https://api.exchangerate-api.com/v4/latest/INR'
    response = requests.get(url)

    if response.status_code == 200:
        response_data = response.json()
        rate = response_data['rates'][target_currency]
        converted = rate * amount
        st.success(f'{amount} INR is equal to {converted:.2f} {target_currency}')

    else:
        st.error('Failed to retrieve exchange rates. Please try again later.')
        st.stop()