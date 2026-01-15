import streamlit as st
import numpy as np
import pandas as pd
from datetime import datetime as dt
import datetime

st.title("이건 타이틀")
st.title("캣:😺😺😺")
st.header("캣:😺😺😺")
st.caption("캡션")
st.markdown("**솔**")

sample_code = '''
def hello():
    print("Hello, Streamlit!") 
'''
st.code(sample_code, language='python')

# 마크다운 문법 지원
st.markdown("텍스트의 생상을:red[레드]으로, 그리고 **:blue[파란색]** 볼드체를 설정할 수 있다")
st.markdown("> 인용구도 가능하다")
st.markdown(":green[$\sqrt{x^2 + y^2}$] 수학 수식도 가능하다")
st.latex(r"\int_a^b f(x)dx = F(b) - F(a)")

# dataframe 생성
dataframe = pd.DataFrame({
    "first_column" : [1,2,3,4],
    "second_column" : [10,20,30,40]}
)

#dataframe 출력
st.dataframe(dataframe)

#테이블 출력
st.table(dataframe)

#메트릭
st.metric(label="온도", value="25 °C", delta="1.2 °C")
st.metric(label="삼전", value="140,000", delta="+3800")

#컬럼으로 영역 나누어 표기
col1, col2, col3 = st.columns(3)
col1.metric(label="달러", value="1,471원", delta="+30원")
col2.metric(label="유로", value="1,590원", delta="-20원")   

# 버튼 클릭
button = st.button("네")
if button:
    st.write(":blue[버튼]이 눌렸습니다!")

agreement = st.checkbox("동의합니다")
if agreement:
    st.write("동의하셨습니다")  

# 라디오 버튼
status = st.radio("오늘 기분은?", ("좋음", "보통", "나쁨"))
if status == "좋음":
    st.write("좋은 하루 보내세요!")     

# 셀렉트박스
favourite_color = st.selectbox("좋아하는 색은?", 
                              ["빨강", "파랑", "초록", "노랑"])
st.write("당신이 좋아하는 색은", favourite_color, "입니다")

#멀티 셀렉트박스
hobbies = st.multiselect("취미를 선택하세요", 
                         ["독서", "운동", "게임", "요리"])  
st.write("당신의 취미:", hobbies)   

# 슬라이더
age = st.slider("나이", 0, 120, 25)
st.write("당신의 나이는", age, "입니다")   

value= st.slider("값 선택", 0.0, 100.0, (  25.0, 75.0) )
st.write("선택한 값:", value)  

# 날짜 선택
start_time = st.slider("언제 약속을 잡는게 좋을까?",
                        min_value=dt(2024,1,1),
                        max_value=dt(2026,12,31), 
                        value=(dt(2024,6,1), dt(2024,6,15)),
                        step=datetime.timedelta(days=1),
                        format="YYYY-MM-DD")  
st.write("약속 날짜:", start_time)

#텍스트 입력
title = st.text_input(
label="가고싶은 나라는?",
placeholder="예: 대한민국, 일본, 미국")
st.write("당신이 가고싶은 나라는", title, "입니다")

#숫자 입력
number = st.number_input("몇 개를 구매하시겠습니까?", min_value=1, max_value=100, value=1, step=1)
st.write("구매 개수:", number)

#파일다운로드 버튼
st.download_button(
    label="CSV 파일 다운로드",      
    data=dataframe .to_csv(index=False).encode('utf-8'),
    file_name="sample.csv",
    mime="text/csv")