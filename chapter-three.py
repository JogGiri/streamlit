import streamlit as st

st.title('chai test poll')
col1, col2 = st.columns(2)

with col1:
    st.header('Masala chai')
    st.image('https://images.pexels.com/photos/230477/pexels-photo-230477.jpeg', width=200)
    vote1 = st.button('Vote for Masala chai')

with col2:
    st.header('Adark chai')
    st.image('https://images.pexels.com/photos/904616/pexels-photo-904616.jpeg', width=200)
    vote2 = st.button('Vote for Adark chai')

if vote1:
    st.success('You voted for Masala chai!')
elif vote2:
    st.success('You voted for Adark chai!')

name = st.sidebar.text_input('Enter your name')
tea = st.sidebar.selectbox('Select your favorite tea', ['Green tea', 'Black tea', 'Oolong tea', 'White tea'])

st.write(f'Hello {name}, your favorite tea is {tea}.')

with st.expander('More about teas'):
    st.write("""
    - **Green Tea**: Rich in antioxidants and has numerous health benefits.
    - **Black Tea**: Strong flavor and higher caffeine content.
    - **Oolong Tea**: A traditional Chinese tea with a unique taste.
    - **White Tea**: The least processed tea, known for its delicate flavor.
    """)