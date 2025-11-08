# 安裝 Streamlit
# pip install streamlit pandas

import streamlit as st
import pandas as pd
import os

st.title("受災戶 / 志工資料登記表單")

# 選擇身份
role = st.selectbox("身份", ["受災戶", "志工"])

# 輸入基本資料
name = st.text_input("姓名")
phone = st.text_input("電話")
line_id = st.text_input("Line ID")

# CSV 檔案路徑
csv_file = "volunteer_data.csv"

# 按鈕提交資料
if st.button("送出"):
    if name and phone:  # 簡單驗證必填欄位
        new_data = pd.DataFrame([[role, name, phone, line_id]],
                                columns=["身份", "姓名", "電話", "Line ID"])
        # 如果 CSV 不存在，新增檔案；否則附加
        if os.path.exists(csv_file):
            new_data.to_csv(csv_file, mode='a', index=False, header=False, encoding='utf-8-sig')
        else:
            new_data.to_csv(csv_file, index=False,encoding='utf-8-sig')
        st.success(f"✅ 已收到資料：{role} - {name}")
    else:
        st.error("請填寫姓名與電話")

# 顯示已收集資料
if st.checkbox("顯示已登記資料"):
    if os.path.exists(csv_file):
        df = pd.read_csv(csv_file)
        st.dataframe(df)
    else:
        st.info("目前尚無資料")
