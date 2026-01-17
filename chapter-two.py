import streamlit as st
import datetime

st.title("Welcome to Chapter Two of chai-streamlit!")
st.subheader("Exploring More Streamlit Features")
st.text("This chapter delves deeper into Streamlit's capabilities.")

if st.button('make a choice'):
    st.success("you clicked n button")

add_maslala = st.checkbox('add masala')

if add_maslala:
    st.write('Masala added to your dish!')

dish_type = st.radio('Select your dish type:', ['Vegetarian', 'Non-Vegetarian', 'Vegan'])
st.write('You selected:', dish_type)

flavor = st.selectbox('Choose a flavor:', ['Spicy', 'Sweet', 'Sour', 'Savory'])
st.write('You selected:', flavor)

if flavor == 'Sweet':
    sugar = st.slider('Select sugar spoon:', 0, 1, 5)
    st.write('Sugar spoons selected:', sugar)

serving = st.number_input('Enter the number of servings:', min_value=1, max_value=20, value=2, step=1)
st.write('Number of servings:', serving)

name = st.text_input('Enter your name:')
if name:
    st.write('Hello,', name, '! Welcome to chai-streamlit Chapter Two.')

dob = st.date_input('Select your date of birth:')
st.write('Your date of birth is:', dob)

if dob :
    age =  datetime.date.today().year - dob.year
    st.write('Your age is:', age)