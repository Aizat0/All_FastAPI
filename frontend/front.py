import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from bank_front import check_bank
from titanic_front import check_titanic
from mushrooms_front import check_mushrooms
from avocado_front import check_avacado
from diabetes_front import check_diabetes
from telecom_front import check_telecom
from house_front import check_house
from student_front import check_student

with st.sidebar:
    name = st.radio('ML model:', ['Info', 'Bank', 'Titanic', 'Mushrooms',
                                  'Avocado', 'Diabetes', 'Telecom', 'House', 'Student'])


if name == 'Info':
    st.title('Welcome')
    st.text('Student - предсказание успеваемости студентов')
    st.text('Bank - банковская аналитика')
    st.text('Titanic - предсказание выживаемости на Титанике')
    st.text('House - предсказание стоимости недвижимости')
    st.text('Diabetes - диогностика диабета')
    st.text('Telecom - отток клиентов телекома')
    st.text('Mushrooms - классификация грибов')
    st.text('Avocado - предсказание цен на авакадо')

elif name == 'Bank':
    check_bank()

elif name == 'Titanic':
    check_titanic()

elif name == 'Mushroom':
    check_mushrooms()

elif name == 'Avacado':
    check_avacado()

elif name == 'Diabetes':
    check_diabetes()

elif name == 'Telecom':
    check_telecom()

elif name == 'House':
    check_house()

elif name == 'Student':
    check_student()
