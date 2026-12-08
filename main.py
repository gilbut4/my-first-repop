import streamlit as st

st.title("🐣 병아리 위젯 놀이터 🐥")
st.image("https://i.ibb.co/WNWR8RQF/image.jpg", width=300)

귀염 = st.slider("🐤 병아리 귀염지수에 투표해 주세요", 0, 100, 80)
st.write(f"이 병아리의 귀염지수는 {귀염}점!")

색 = st.color_picker("병아리에게 입힐 색을 골라 보세요", "#FFD400")
st.markdown(f"<h3 style='color:{색}'>이 색 옷을 입은 병아리, 어때요?</h3>", unsafe_allow_html=True)

간식 = st.selectbox("병아리에게 줄 간식은?", ["좁쌀", "옥수수", "상추", "물"])
이모지 = {"좁쌀": "🌾 ", "옥수수": "🌽 ", "상추": "🥬 ", "물": "💧 "}
st.write(f"냠냠! 병아리가 {이모지[간식]} {간식}을(를) 맛있게 먹어요.")

if st.checkbox("병아리의 비밀 마음 열기"):
st.info("삐약! 당신이 좋아요! 🐥♥️")

이름 = st.text_input("병아리에게 이름을 지어 주세요")

if st.button("병아리의 편지 받기"):
st.write( "💌 만나서 반가워요! 💌")
