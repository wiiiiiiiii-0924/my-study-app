import streamlit as st
import datetime
import time
import random
import pandas as pd

# 系統敘事與美化
st.set_page_config(page_title="新世界拓荒計畫", page_icon="🧭", layout="wide")
st.markdown("""<style>.main {background-color: #0e1117; color: #ffffff;} .stButton>button {width: 100%; border-radius: 10px; background-color: #2e7d32; color: white;}</style>""", unsafe_allow_html=True)

# 數據初始化
if 'exp' not in st.session_state: st.session_state.exp = 0
if 'diary' not in st.session_state: st.session_state.diary = []
if 'streak' not in st.session_state: st.session_state.streak = 0
if 'last_date' not in st.session_state: st.session_state.last_date = str(datetime.date.today() - datetime.timedelta(days=1))

# 邏輯：連續登入 (CD8)
today = str(datetime.date.today())
if st.session_state.last_date != today:
    yesterday = str(datetime.date.today() - datetime.timedelta(days=1))
    st.session_state.streak = st.session_state.streak + 1 if st.session_state.last_date == yesterday else 1
    st.session_state.last_date = today

st.title("🛡️ 轉學考：新世界拓荒計畫")
st.caption("「你不是在考試，你是在修復通往未來的導航機。」")

with st.sidebar:
    st.header("👤 拓荒者狀態")
    lv = (st.session_state.exp // 500) + 1
    st.subheader(f"LV.{lv} 領航員")
    st.progress(min((st.session_state.exp % 500) / 500, 1.0))
    st.write(f"🔥 連續開拓：{st.session_state.streak} 天")
    exam_date = st.date_input("決戰日期", datetime.date(2026, 7, 1))
    st.metric("距離抵達目的地", f"{(exam_date - datetime.date.today()).days} 天")

col_main, col_reward = st.columns([2, 1])
with col_main:
    st.subheader("⏱️ 能量收集 (專注計時)")
    mode = st.radio("選擇模式", ["微型 (25min)", "深度 (50min)", "極限 (90min)"], horizontal=True)
    if st.button("啟動引擎"):
        mins = int(mode.split('(')[1].split('min')[0])
        bar = st.progress(0)
        for i in range(100):
            time.sleep(mins * 0.6) # 實際環境建議改為真正時間
            bar.progress(i + 1)
        st.session_state.exp += mins * 10
        st.success("⚡ 能量收集完成！")
        st.balloons()

    st.divider()
    st.subheader("📖 知識碎片存檔")
    with st.form("vault", clear_on_submit=True):
        subject = st.selectbox("科目", ["微積分", "英文", "國文", "專業科目"])
        summary = st.text_area("解鎖概念 (一句話解釋它)")
        if st.form_submit_button("存入寶庫"):
            st.session_state.diary.append({"日期": today, "學科": subject, "內容": summary})
            st.session_state.exp += 50
            st.rerun()

with col_reward:
    st.subheader("🎲 補給箱")
    if st.button("消耗 100 EXP 開啟"):
        if st.session_state.exp >= 100:
            st.session_state.exp -= 100
            rewards = ["咖啡之神：休息 15 分", "深蹲 20 下：恢復血流", "音樂藥水：聽首歌", "隨機考古題一題！"]
            st.info(f"🎁 獲得：{random.choice(rewards)}")
        else: st.error("能量不足")

if st.session_state.diary:
    st.table(pd.DataFrame(st.session_state.diary).tail(5))