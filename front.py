import streamlit as st
import requests


api_url = 'http://127.0.0.1:8000/predict'

st.title('Mushroom')
cap_shape = st.number_input('cap_shape',min_value=0.0, step=0.1)
cap_surface = st.number_input('cap_surface', min_value=0.0, step=0.1)
odor = st.number_input('odor', min_value=0.0, step=0.1)
bruises = st.number_input('bruises', min_value=0.0, step=0.0)
cap_color = st.selectbox('cap_color', ['dark', 'green', 'purple'])


data = {
    'cap_shape': cap_shape,
    'cap_surface': cap_surface,
    'odor': odor,
    'bruises': bruises,
    'cap_color': cap_color
}


if st.button('Predict'):
    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Answer: {result.get('Answer')}")
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error('Ошибка подключения к API')