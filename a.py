import streamlit as st
import random
st.title('数字あてゲーム')
if 'answer' not in st.session_state:
    st.session_state.answer=random.randint(1,100)
    st.session_state.count=0
user_input=st.number_input('1から100の間で数字を選んでね',min_value=1,max_value=100)
if st.button('予想する'):
    st.session_state.count+=1

    if user_input==st.session_state.answer:
        st.success(f'{st.session_state.count}回目で正解だよ')
    elif user_input>st.session_state.answer:
        st.warning('もっと小さい数字だよ')
    else:
        st.warning('もっと大きな数字だよ')