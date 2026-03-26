import streamlit as st
import numpy as np
import plotly.graph_objects as go
import math

st.set_page_config(page_title="ProbabiliLab", layout="wide")

st.title("📊 ProbabiliLab: Ehtimollik Nazariyasi")
st.markdown("---")

menu = st.sidebar.selectbox("Bo'limni tanlang:", 
    ["Asosiy sahifa", "Bernulli sinovlari", "Katta sonlar qonuni", "Geometrik ehtimollik"])

if menu == "Asosiy sahifa":
    st.header("Xush kelibsiz!")
    st.write("Bu platforma ehtimollik nazariyasini vizual o'rganish uchun yaratilgan.")
    st.info("Muallif: Mahfuza")

elif menu == "Bernulli sinovlari":
    st.header("🎲 Bernulli sxemasi")
    n = st.number_input("Sinovlar soni (n):", min_value=1, value=10)
    p = st.slider("Muvaffaqiyat ehtimolligi (p):", 0.0, 1.0, 0.5)
    
    x = np.arange(0, n+1)
    # Daraja belgilari (**) xatosiz yozildi
    y = [math.comb(n, k) * (pk) * ((1-p)(n-k)) for k in x]
    
    fig = go.Figure(data=[go.Bar(x=x, y=y, marker_color='indianred')])
    fig.update_layout(title="Binomial taqsimot", xaxis_title="k", yaxis_title="P(X=k)")
    st.plotly_chart(fig)

elif menu == "Katta sonlar qonuni":
    st.header("📈 Tanga tashlash simulyatsiyasi")
    trials = st.slider("Tajribalar soni:", 10, 5000, 500)
    if st.button("Simulyatsiyani boshlash"):
        results = np.random.randint(0, 2, trials)
        proportions = np.cumsum(results) / np.arange(1, trials + 1)
        fig = go.Figure()
        fig.add_trace(go.Scatter(y=proportions, name='Amaliy'))
        fig.add_trace(go.Scatter(y=[0.5]*trials, name='Nazariy', line=dict(dash='dash', color='red')))
        st.plotly_chart(fig)

elif menu == "Geometrik ehtimollik":
    st.header("🎯 Pi sonini aniqlash")
    n_pts = st.number_input("Nuqtalar soni:", min_value=100, value=1000)
    if st.button("Hisoblash"):
        x_pts = np.random.uniform(-1, 1, n_pts)
        y_pts = np.random.uniform(-1, 1, n_pts)
        inside = x_pts2 + y_pts2 <= 1
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_pts[inside], y=y_pts[inside], mode='markers', marker=dict(color='green')))
        fig.add_trace(go.Scatter(x=x_pts[~inside], y=y_pts[~inside], mode='markers', marker=dict(color='red')))
        st.plotly_chart(fig)
        st.success(f"Hisoblangan Pi: {4 * np.sum(inside) / n_pts}")
