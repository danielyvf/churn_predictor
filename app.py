import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Churn & Behavior Predictor", layout="centered")

st.title("Simulador de Modelo de Comportamento & Churn")
st.markdown("""
    Este projeto demonstra um **Modelo de Comportamento (Behavior Model)** adaptado para prever o risco de 
    cancelamento (*Churn*) de usuários em uma plataforma de streaming em tempo real.
""")

st.sidebar.header("Altere o Comportamento do Usuário")

dias_sem_login = st.sidebar.slider("Dias desde o último acesso:", 0, 30, 2)
minutos_assistidos = st.sidebar.slider("Minutos assistidos na semana:", 0, 500, 150)
reclamacoes_suporte = st.sidebar.selectbox("Reclamações no suporte este mês:", [0, 1, 2, 3])

score_risco = (dias_sem_login * 3) - (minutos_assistidos * 0.1) + (reclamacoes_suporte * 15)

score_risco = max(0, min(100, score_risco))

if score_risco < 35:
    estado = "Usuário Ativo & Engajado"
    cor_alerta = "sucess"
    acao_marketing = "Recomendar lançamentos premium e novos conteúdos."
elif score_risco >= 35 and score_risco < 70:
    estado = "Comportamento Desengajado"
    cor_alerta = "warning"
    acao_marketing = "Enviar notificação Push no celular com uma recomendação personalizada."
else:
    estado = "RISCO CRÍTICO DE CANCELAMENTO (CHURN)"
    cor_alerta = "error"
    acao_marketing = "Disparar e-mail automático oferecendo 50% de desconto na próxima mensalidade."

st.subheader("Diagnóstico Comportamental em Tempo Real")

if cor_alerta == "success":
    st.success(f"**Estado Atual:** {estado}")
elif cor_alerta == "warning":
    st.warning(f"**Estado Atual:** {estado}")
else:
    st.error(f"**Estado Atual:** {estado}")

st.write(f"**Probabilidade de Churn calculada:** {score_risco:.1f}%")
st.progress(int(score_risco))

st.markdown("---")
st.subheader("Ação Automatizada do Sistema (Backend)")
st.info(f"**Gatilho disparado:** {acao_marketing}")