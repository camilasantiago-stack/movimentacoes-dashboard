import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import date

# =====================================================
# CONFIGURAÇÃO DA PÁGINA
# =====================================================

st.set_page_config(
    page_title="Movimentações do Mês",
    layout="wide"
)

st.title("Movimentações do Mês")

# =====================================================
# FILTRO DE PERÍODO
# =====================================================

col1, col2, col3 = st.columns([2,2,1])

with col1:
    data_inicio = st.date_input(
        "Data Início",
        value=date(2024, 4, 1),
        format="DD/MM/YYYY"
    )

with col2:
    data_fim = st.date_input(
        "Data Fim",
        value=date(2024, 4, 30),
        format="DD/MM/YYYY"
    )

with col3:
    st.write("")
    st.write("")
    filtrar = st.button("Filtrar", use_container_width=True)

st.divider()

# =====================================================
# DADOS MOCKADOS (TEMPORÁRIO)
# =====================================================

# Resumo
resumo = {
    "Mês Anterior": 8450,
    "Entradas": 1200,
    "Baixa Provisória": 950,
    "Encerrados": 600,
    "Mês Atual": 8100
}

# Entradas por tipo
entradas_tipos = pd.DataFrame({
    "Tipo": [
        "Cível", "Tax", "Labor",
        "Property Tax", "FAR",
        "Construction", "Delay"
    ],
    "Quantidade": [300, 200, 150, 120, 180, 140, 110]
})

# Saídas / Baixas segmentadas
saidas = pd.DataFrame({
    "Categoria": ["Baixa Provisória", "Baixa Provisória", "Baixa Provisória",
                  "Encerrados", "Encerrados", "Encerrados"],
    "Resultado": ["Lost", "Settled", "Won",
                  "Lost", "Settled", "Won"],
    "Quantidade": [400, 300, 250,
                   250, 200, 150]
})

# Série mensal
serie_mensal = pd.DataFrame({
    "Mês": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago"],
    "Entradas": [600, 900, 1300, 1000, 500, 800, 950, 1200],
    "Saídas/Baixas": [1000, 700, 1000, 600, 750, 1100, 850, 980]
})

# =====================================================
# TABELA RESUMO
# =====================================================

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Mês Anterior", resumo["Mês Anterior"])
col2.metric("Entradas", resumo["Entradas"])
col3.metric("Baixa Provisória", resumo["Baixa Provisória"])
col4.metric("Encerrados", resumo["Encerrados"])
col5.metric("Mês Atual", resumo["Mês Atual"])

st.divider()

# =====================================================
# GRÁFICOS SUPERIORES
# =====================================================

col_graf1, col_graf2 = st.columns(2)

# -------------------------------
# GRÁFICO 1 - Entradas por tipo
# -------------------------------

with col_graf1:
    st.subheader("Entradas do Mês")

    fig1 = px.bar(
        entradas_tipos,
        x="Tipo",
        y="Quantidade",
        text="Quantidade"
    )

    fig1.update_layout(
        xaxis_title="Tipo",
        yaxis_title="Quantidade",
        showlegend=False
    )

    st.plotly_chart(fig1, use_container_width=True)


# ------------------------------------------
# GRÁFICO 2 - Saídas e Baixas Segmentadas
# ------------------------------------------

with col_graf2:
    st.subheader("Saídas e Baixas")

    cores = {
        "Lost": "#8B0000",      # mais escuro (embaixo)
        "Settled": "#FF7F50",   # médio
        "Won": "#90EE90"        # claro (em cima)
    }

    fig2 = go.Figure()

    for resultado in ["Lost", "Settled", "Won"]:
        df_temp = saidas[saidas["Resultado"] == resultado]

        fig2.add_trace(go.Bar(
            x=df_temp["Categoria"],
            y=df_temp["Quantidade"],
            name=resultado,
            marker_color=cores[resultado]
        ))

    fig2.update_layout(
        barmode="stack",
        xaxis_title="",
        yaxis_title="Quantidade",
        legend_title="Resultado"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# =====================================================
# GRÁFICO FINAL - ENTRADAS X SAÍDAS
# =====================================================

st.subheader("Entradas x Saídas / Baixas")

fig3 = go.Figure()

fig3.add_trace(go.Scatter(
    x=serie_mensal["Mês"],
    y=serie_mensal["Entradas"],
    mode="lines+markers",
    name="Entradas"
))

fig3.add_trace(go.Scatter(
    x=serie_mensal["Mês"],
    y=serie_mensal["Saídas/Baixas"],
    mode="lines+markers",
    name="Saídas/Baixas"
))

fig3.update_layout(
    xaxis_title="Mês",
    yaxis_title="Quantidade"
)

st.plotly_chart(fig3, use_container_width=True)