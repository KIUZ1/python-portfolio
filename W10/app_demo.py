import streamlit as st

# 建立文字輸入框，並將輸入結果存入 name 變數
name = st.text_input("請輸入姓名")

# 判斷是否有輸入內容
if name:
    st.write(f"你好，{name}！")

import streamlit as st

# 定義選項清單
options = ["國文", "英文", "數學"]
# 建立下拉選單
subject = st.selectbox("請選擇科目", options)
st.write(f"你選擇的科目是：{subject}")
mode = st.radio("分析模式：", ["高於門檻", "低於門檻"])
if mode:
    st.write(f"你選擇的分析模式是：{mode}")

threshold = st.slider("分數門檻：", 0, 100, 60)
if threshold:
    st.write(f"你設定的分數門檻是：{threshold}")
    show_only = st.checkbox("只顯示符合條件的學生", value=True)
if show_only:
    st.write("啟動及格篩選模式...")
# 參數：標題, 最小值, 最大值, 預設值, 每次增減量
bonus = st.number_input("加分設定", min_value=0, max_value=100, value=0, step=1)
if bonus:
    st.write(f"你設定的加分是：{bonus}")
import streamlit as st

if st.button("開始分析"):
    st.success("開始執行分析!")
