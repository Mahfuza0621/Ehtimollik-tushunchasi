import streamlit as st
import numpy as np
import plotly.graph_objects as go
import math

st.set_page_config(page_title="ProbabiliLab", layout="wide")

st.title("📊 ProbabiliLab: Ehtimollik Nazariyasi Laboratoriyasi")
st.markdown("---")

# Sidebar - Menyu
menu = st.sidebar.selectbox("Bo'limni tanlang:", 
    ["Asosiy sahifa", "Bernulli sinovlari", "Katta sonlar qonuni", "Geometrik ehtimollik"])

if menu == "Asosiy sahifa":
    st.header("Xush kelibsiz!")
    st.write("""
    Bu platforma ehtimollik nazariyasining murakkab qonuniyatlarini vizual tarzda tushunish uchun yaratilgan.
    Siz bu yerda nazariy bilimlaringizni amaliy simulyatsiyalar orqali tekshirib ko'rishingiz mumkin.
    """)
    st.info("Muallif: Mahfuza")

elif menu == "Bernulli sinovlari":
    st.header("🎲 Bernulli sxemasi va Binomial taqsimot")
    st.write("Rasmdagi 175-176 masalalar asosida:")
    
    col1, col2 = st.columns(2)
    with col1:
        n = st.number_input("Sinovlar soni (n):", min_value=1, value=10)
        p = st.slider("Muvaffaqiyat ehtimolligi (p):", 0.0, 1.0, 0.5)
    
    # Binomial hisoblash
    x = np.arange(0, n+1)
    y = [math.comb(n, k) * (pk) * ((1-p)(n-k)) for k in x]
    
    fig = go.Figure(data=[go.Bar(x=x, y=y, marker_color='indianred')])
    fig.update_layout(title="Binomial taqsimot grafigi", xaxis_title="Muvaffaqiyatlar soni (k)", yaxis_title="Ehtimollik")
    st.plotly_chart(fig)

elif menu == "Katta sonlar qonuni":
    st.header("📈 Katta sonlar qonuni (Tanga tashlash)")
    st.write("Tajribalar soni ortgani sari natija nazariy ehtimollikka yaqinlashishini ko'ring.")
    
    trials = st.slider("Tajribalar sonini tanlang:", 10, 5000, 500)
    
    if st.button("Simulyatsiyani boshlash"):
        results = np.random.randint(0, 2, trials)
        proportions = np.cumsum(results) / np.arange(1, trials + 1)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(y=proportions, mode='lines', name='Amaliy natija'))
        fig.add_trace(go.Scatter(y=[0.5]*trials, mode='lines', name='Nazariy (0.5)', line=dict(dash='dash', color='red')))
        st.plotly_chart(fig)

elif menu == "Geometrik ehtimollik":
    st.header("🎯 Monte-Karlo usuli (Geometrik ehtimollik)")
    st.write("Nuqtalarning soha ichiga tushish ehtimoli orqali Pi sonini hisoblash.")
    
    n_points = st.number_input("Nuqtalar soni:", min_value=100, value=1000, step=100)
    
    if st.button("Nuqtalarni sochish"):
        x = np.random.uniform(-1, 1, n_points)
        y = np.random.uniform(-1, 1, n_points)
        inside = x2 + y2 <= 1
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x[inside], y=y[inside], mode='markers', marker=dict(color='green', size=4), name='Ichida'))
        fig.add_trace(go.Scatter(x=x[~inside], y=y[~inside], mode='markers', marker=dict(color='red', size=4), name='Tashqarida'))
        fig.update_layout(width=600, height=600)
        st.plotly_chart(fig)
        
        pi_est = 4 * np.sum(inside) / n_points
        st.success(f"Hisoblangan Pi soni: {pi_est}")