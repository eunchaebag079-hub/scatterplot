# 라이브러리 import
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# CSV 업로드
# -------------------------------
def load_data():
    """CSV 파일 업로드"""
    file = st.file_uploader("CSV 파일 업로드", type=["csv"])
    if file is not None:
        try:
            df = pd.read_csv(file)
            return df
        except:
            st.error("파일을 읽을 수 없습니다.")
    return None


# -------------------------------
# 데이터 미리보기
# -------------------------------
def show_data(df):
    """데이터 상위 5행 출력"""
    st.subheader("데이터 미리보기")
    st.write(df.head())


# -------------------------------
# 변수 선택
# -------------------------------
def select_columns(df):
    """X, Y 변수 선택"""
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()

    if len(numeric_cols) < 2:
        st.error("숫자형 컬럼이 부족합니다.")
        return None, None, None

    x = st.selectbox("X 변수", numeric_cols)
    y = st.selectbox("Y 변수", numeric_cols)
    reg = st.checkbox("회귀선 표시")

    return x, y, reg


# -------------------------------
# 그래프 출력
# -------------------------------
def plot_graph(df, x, y, reg):
    """산점도 출력"""
    fig, ax = plt.subplots()

    if reg:
        sns.regplot(x=df[x], y=df[y], ax=ax)
    else:
        ax.scatter(df[x], df[y])

    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title("산점도")

    st.pyplot(fig)


# -------------------------------
# 메인
# -------------------------------
def main():
    st.title("변수 관계 시각화 (산점도)")

    df = load_data()

    if df is not None:
        show_data(df)

        x, y, reg = select_columns(df)

        if x and y:
            plot_graph(df, x, y, reg)


if __name__ == "__main__":
    main()