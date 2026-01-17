import streamlit as st

st.title("Hello from chai-streamlit!")
st.subheader("This is a Streamlit app.")
st.text("Welcome to chai-streamlit!")
st.write('chose your favorite fruit:')

fruit = st.selectbox('Pick one', ['Apple', 'Banana', 'Cherry', 'Date'])

st.write('You selected:', fruit)

if fruit:
    st.success("This is a success message from chai-streamlit!")
