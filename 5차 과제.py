import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def set_page_config():
    """페이지 제목 설정"""
    st.set_caption("5차 과제: 데이터 분석 및 시각화")
    st.title("변수 관계 시각화(산점도) 프로그램")


def upload_data():
    """CSV 파일 업로드 및 데이터 로드"""
    uploaded_file = st.file_uploader("CSV 파일을 업로드하세요.", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        return df
    return None


def show_preview(df):
    """데이터 미리보기 출력"""
    st.subheader("데이터 미리보기")
    st.write(df.head())

    st.subheader("데이터 요약 정보")
    st.write(df.describe())


def visualize_scatter(df):
    """산점도 시각화 옵션 설정 및 그래프 출력"""
    st.subheader("변수 선택 및 옵션")

    # 열 목록 추출
    cols = df.columns.tolist()

    # 레이아웃 분할
    col1, col2 = st.columns(2)
    with col1:
        x_var = st.selectbox("X축 변수를 선택하세요", cols)
    with col2:
        y_var = st.selectbox("Y축 변수를 선택하세요", cols)

    # 추가 기능: 그룹화 및 회귀선
    group_var = st.selectbox("그룹화 기준 변수 (선택 사항)", ["없음"] + cols)
    show_regression = st.checkbox("회귀선 표시")

    # 그래프 시각화
    st.subheader("그래프 시각화")
    fig, ax = plt.subplots(figsize=(10, 6))

    hue_param = None if group_var == "없음" else group_var

    if show_regression:
        sns.regplot(data=df, x=x_var, y=y_var, ax=ax, scatter_kws={'alpha': 0.5})
    else:
        sns.scatterplot(data=df, x=x_var, y=y_var, hue=hue_param, ax=ax)

    st.pyplot(fig)


def main():
    """프로그램 메인 로직"""
    set_page_config()

    # 1. 파일 업로드
    df = upload_data()

    if df is not None:
        # 2. 데이터 미리보기
        show_preview(df)

        # 3. 변수 선택 및 시각화
        visualize_scatter(df)
    else:
        st.info("파일을 업로드하면 분석이 시작됩니다.")


if __name__ == "__main__":
    main()