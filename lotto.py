import streamlit as st
import random as rd

st.title("🎯 로또 번호 생성기")

def generate_lotto_numbers():
    lotto = set()
    while len(lotto) < 6:
        number = rd.randint(1, 45)
        lotto.add(number)
    return sorted(list(lotto))

button = st.button("로또 번호 생성")

if button:
    for i in range(1, 6):
        # 1. 먼저 리스트를 가져옵니다. [7, 19, 22, 25, 29, 38]
        numbers_list = generate_lotto_numbers()
        
        # 2. [핵심] 리스트를 "7 19 22 25 29 38" 이라는 하나의 글자로 합칩니다.
        # map(str, ...)은 숫자를 문자로 바꾸고, " ".join(...)은 사이사이에 공백을 넣습니다.
        numbers_sentence = "  ".join(map(str, numbers_list))
        
        st.subheader(f"{i}번째 추천 번호:")
        
        # 3. 이제 글자(문장)를 출력하면 0:, 1: 같은 기호가 절대 나오지 않습니다.
        st.success(numbers_sentence)

