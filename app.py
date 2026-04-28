import streamlit as st
import pandas as pd
import time

# 페이지 기본 설정
st.set_page_config(page_title="코스맥스 판교 점심 추천기", layout="wide")

st.title("코스맥스 판교 점심 구출 작전")
st.write("매일 반복되는 점심 고민, 여기서 필터링하고 돌림판으로 결정하세요!")

# 식당 데이터 세팅 (나중에 이 부분에 식당을 계속 추가하시면 됩니다)
data = {
    '식당이름': ['팔복', '오복수산', '세렌', '사위식당', '알레그리아', '차알', '정돈', '이태리부대찌개', '바스버거', '신승반점'],
    '카테고리': ['중식', '일식', '양식', '한식', '카페', '중식', '일식', '한식', '양식', '중식'],
    '대표메뉴': ['동파육', '카이센동', '파스타', '낙곱새', '라떼', '마라탕면', '돈카츠', '부대전골', '수제버거', '유니짜장'],
    '별점': [4.5, 4.6, 4.3, 4.2, 4.7, 4.1, 4.4, 4.0, 4.3, 4.2],
    '혼밥가능': ['X', 'O', 'X', 'O', 'O', 'O', 'O', 'O', 'O', 'O'],
    '웨이팅': ['많음', '많음', '보통', '적음', '보통', '보통', '많음', '적음', '보통', '많음']
}
df = pd.DataFrame(data)

# 왼쪽 사이드바에 필터 기능 추가
st.sidebar.header("오늘의 점심 조건 설정")

selected_category = st.sidebar.selectbox("어떤 종류가 당기시나요?", ["전체", "한식", "중식", "일식", "양식", "카페"])
min_rating = st.sidebar.slider("최소 별점 (네이버/카카오 기준)", 1.0, 5.0, 4.0, 0.1)
solo_dining = st.sidebar.radio("혼밥 여부", ["상관없음", "혼밥 가능(O) 식당만"])
waiting = st.sidebar.multiselect("수용 가능한 웨이팅", ["적음", "보통", "많음"], default=["적음", "보통"])

# 사용자가 선택한 조건에 맞춰 데이터 줄이기
filtered_df = df.copy()

if selected_category != "전체":
    filtered_df = filtered_df[filtered_df['카테고리'] == selected_category]
    
filtered_df = filtered_df[filtered_df['별점'] >= min_rating]

if solo_dining == "혼밥 가능(O) 식당만":
    filtered_df = filtered_df[filtered_df['혼밥가능'] == 'O']
    
if waiting:
    filtered_df = filtered_df[filtered_df['웨이팅'].isin(waiting)]

# 네이버 지도 검색 링크 자동으로 만들기
filtered_df['지도검색'] = "https://search.naver.com/search.naver?query=판교+" + filtered_df['식당이름']

# 메인 화면에 필터링된 식당 리스트 보여주기
st.subheader("조건에 맞는 판교 맛집 리스트")
if len(filtered_df) == 0:
    st.write("조건에 맞는 식당이 없습니다. 왼쪽 필터를 조금 완화해보세요.")
else:
    st.dataframe(
        filtered_df,
        column_config={
            "지도검색": st.column_config.LinkColumn("네이버 지도에서 보기")
        },
        hide_index=True,
        use_container_width=True
    )

st.divider()

# 점심 메뉴 랜덤 돌림판 기능
st.subheader("결정장애를 위한 점심 돌림판")
st.write("위에서 고른 조건 안에서 무작위로 하나를 뽑아줍니다.")

if st.button("오늘의 점심 메뉴 뽑기!"):
    if len(filtered_df) == 0:
        st.error("뽑기를 할 식당이 없습니다. 필터를 조정해주세요.")
    else:
        # 돌림판이 돌아가는 듯한 효과를 주기 위해 1.5초 대기
        with st.spinner('돌림판을 돌리는 중입니다...'):
            time.sleep(1.5)
            
        # 조건에 맞는 식당 중 1개 무작위 추출
        winner = filtered_df.sample(1).iloc[0]
        
        st.success("점심 메뉴가 정해졌습니다!")
        st.write("선택된 식당: ", winner['식당이름'])
        st.write("추천 대표메뉴: ", winner['대표메뉴'])
        st.write("웨이팅 예상: ", winner['웨이팅'])
        st.markdown(f"[이곳을 눌러 네이버 지도로 위치 확인하기]({winner['지도검색']})")
