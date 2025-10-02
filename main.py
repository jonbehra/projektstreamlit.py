import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="📊 Food Price Index 2025", page_icon="📊", layout="wide")

st.markdown("""
    <div style="text-align:center; margin-bottom: 20px;">
        <h1 style="color:#1F618D; font-weight: 700;">📊 Food Price Index 2025</h1>
        <p style="color:#7F8C8D; font-size:18px;">Dashboard interaktiv për ndryshimin e çmimeve ushqimore</p>
        <hr style="border: 1px solid #D5D8DC; margin-top: 30px; margin-bottom: 30px;">
    </div>
""", unsafe_allow_html=True)

df = pd.read_csv("food_price_index_2025.csv")

st.sidebar.header("⚙️ Opsione")
category = st.sidebar.selectbox("Zgjidh kategorinë:", df.columns[1:])

with st.container():
    st.subheader("📄 Të dhënat")
    st.dataframe(df, use_container_width=True, height=250)

with st.container():
    st.subheader(f"📈 Trendi i **{category}** gjatë 2025")
    fig = px.line(
        df,
        x="Month",
        y=category,
        markers=True,
        title=f"{category} Price Index 2025",
        color_discrete_sequence=["#1F618D"]
    )
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(size=14, family="Segoe UI, Tahoma, Geneva, Verdana, sans-serif"),
        title_x=0.5,
        margin=dict(t=50, b=30, l=20, r=20)
    )
    st.plotly_chart(fig, use_container_width=True)
