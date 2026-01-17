import streamlit as st
import pandas as pd

st.title('Data Reading Example')

uploaded_file = st.file_uploader('Upload your CSV file', type=['csv'])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader('Uploaded Data')
    st.write('Data Preview:')
    st.dataframe(df.head())

    st.write('Data Summary:')
    st.write(df.describe())

if uploaded_file:
    st.subheader('Column Selection')
    columns = df.columns.tolist()
    # selected_columns = st.multiselect('Select columns to display', columns, default=columns)
    locations = df['outlet_location'].unique()

    if locations:
        selected_location = st.selectbox('Select an outlet location', locations)
        filtered_df = df[df['outlet_location'] == selected_location]
        st.write('Selected Data:')
        st.dataframe(filtered_df)