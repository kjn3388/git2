import streamlit as st
import random as rd
import datetime

st.title("로또 번호 생성기")

def generate_lotto_numbers():
    lotto=set()
    while len(lotto) < 6:
        number=rd.randint(1,45)
        lotto.add(number)
    return sorted(list(lotto))

button = st.button("로또 번호 생성")
if button:
    for i in range(1,6):
        st.subheader(f"{i}번째 추천 번호:")
    
        st.write(generate_lotto_numbers())
 
