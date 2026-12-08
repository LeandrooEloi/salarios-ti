"""Quanto valem suas skills? App Streamlit que consome o modelo treinado no Colab."""
import altair as alt
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quanto valem suas skills?", page_icon="💰", layout="centered")

AZUIS = ["#84b9f3", "#519ced", "#257de0", "#1757ac"]  # uma cor por faixa (claro → escuro)


@st.cache_resource
def carregar():
    return joblib.load("modelo_salario.joblib")


pacote = carregar()
modelo = pacote["modelo"]
FAIXAS = pacote["faixas"]
MEDIANAS = np.array(pacote["mediana_por_faixa"])
COLS = pacote["colunas"]
SKILLS = pacote["skills_por_grupo"]
OPC = pacote["opcoes"]
MET = pacote["metricas"]


# Nomes mais curtos para exibir (o modelo continua usando os nomes originais da pesquisa)
NOMES = {"Bash/Shell (all shells)": "Bash/Shell", "Dynamodb": "DynamoDB", "Amazon Web Services (AWS)": "AWS",
         "Microsoft SQL Server": "SQL Server", "Microsoft Azure": "Azure", "Digital Ocean": "DigitalOcean"}


def nome(s):
    return NOMES.get(s, s)


def brl(v):
    return f"R$ {v:,.0f}".replace(",", ".")


def montar_linha(experiencia, escolaridade, area, modelo_trabalho, marcadas):
    linha = {"experiencia": experiencia, "escolaridade": escolaridade,
             "area": area, "modelo_trabalho": modelo_trabalho}
    linha.update({c: int(c in marcadas) for c in COLS["skills"]})
    return pd.DataFrame([linha])[COLS["num"] + COLS["cat"] + COLS["skills"]]


def valor_esperado(probs):
    """Média dos salários medianos de cada faixa, ponderada pela probabilidade."""
    return float((probs * MEDIANAS).sum())


# ---------------- Cabeçalho ----------------
st.title("💰 Quanto valem suas skills?")
st.write("Marque o que você sabe e descubra em qual **faixa de salário mensal** um perfil como o seu "
         "estaria hoje no mercado de tecnologia brasileiro.")

# ---------------- Formulário ----------------
with st.form("perfil"):
    st.subheader("1. Seu perfil")
    experiencia = st.slider("Anos de experiência trabalhando na área", 0, 30, 1)
    escolaridade = st.selectbox("Escolaridade", OPC["escolaridade"],
                                index=OPC["escolaridade"].index("Graduação incompleta"))
    area = st.selectbox("Área em que você atua ou quer atuar", OPC["area"],
                        index=OPC["area"].index("Back-end"))
    modelo_trabalho = st.radio("Modelo de trabalho", OPC["modelo_trabalho"], horizontal=True,
                               index=OPC["modelo_trabalho"].index("Híbrido"))

    st.subheader("2. O que você sabe")
    st.caption("Toque para marcar. Vale o que você já usou em projetos, estágio ou trabalho.")
    marcadas = []
    for grupo, itens in SKILLS.items():
        escolha = st.pills(grupo, itens, selection_mode="multi", format_func=nome, key=grupo)
        marcadas += [f"{grupo}: {s}" for s in escolha]

    enviado = st.form_submit_button("Calcular minha faixa salarial", type="primary", use_container_width=True)

# ---------------- Resultado ----------------
if enviado:
    perfil = montar_linha(experiencia, escolaridade, area, modelo_trabalho, marcadas)
    probs = modelo.predict_proba(perfil)[0]
    i_max = int(np.argmax(probs))
    base = valor_esperado(probs)

    st.divider()
    st.subheader("Resultado")
    c1, c2 = st.columns(2)
    c1.metric("Faixa mais provável", FAIXAS[i_max], f"{probs[i_max]:.0%} de chance", delta_color="off")
    c2.metric("Estimativa em reais", f"{brl(round(base, -2))}/mês")
    st.caption("A estimativa em reais considera a chance de **todas** as faixas, por isso pode ficar "
               "acima ou abaixo da faixa mais provável.")

    dados = pd.DataFrame({"Faixa": FAIXAS, "Probabilidade": probs})
    grafico = (
        alt.Chart(dados)
        .mark_bar(cornerRadiusEnd=4, height=26)
        .encode(
            y=alt.Y("Faixa:N", sort=FAIXAS, title=None),
            x=alt.X("Probabilidade:Q", axis=alt.Axis(format="%", grid=False), title="chance de estar nesta faixa",
                    scale=alt.Scale(domain=[0, 1])),
            color=alt.Color("Faixa:N", sort=FAIXAS, scale=alt.Scale(domain=FAIXAS, range=AZUIS), legend=None),
            tooltip=[alt.Tooltip("Faixa:N"), alt.Tooltip("Probabilidade:Q", format=".0%")],
        )
    )
    rotulos = grafico.mark_text(align="left", dx=4).encode(
        text=alt.Text("Probabilidade:Q", format=".0%"), color=alt.value("#666666"))
    st.altair_chart((grafico + rotulos).properties(height=170), use_container_width=True)

    # O que estudar a seguir: testa cada skill não marcada e mede o ganho no valor de referência
    candidatas = [c for c in COLS["skills"] if c not in marcadas]
    if candidatas:
        testes = pd.concat([montar_linha(experiencia, escolaridade, area, modelo_trabalho, marcadas + [c])
                            for c in candidatas], ignore_index=True)
        ganhos = np.array([valor_esperado(p) for p in modelo.predict_proba(testes)]) - base
        top = sorted(zip(candidatas, ganhos), key=lambda t: -t[1])[:5]
        top = [(c, g) for c, g in top if g >= 50]
        if top:
            st.subheader("📚 O que estudar a seguir")
            st.caption("Habilidades que mais aumentariam sua estimativa, segundo o modelo:")
            for c, g in top:
                grupo, skill = c.split(": ", 1)
                st.markdown(f"**{nome(skill)}** · {grupo.lower()} → **+{brl(round(g, -1))}/mês**")

    st.info("Isto é uma **estimativa educativa**, não uma promessa de salário. "
            "Veja abaixo como o modelo foi feito e quais são as limitações.", icon="ℹ️")

# ---------------- Sobre o modelo ----------------
with st.expander("Como funciona o modelo?"):
    n_txt = f"{MET['n_profissionais']:,}".replace(",", ".")
    cotacao_txt = f"{MET['cotacao']:.2f}".replace(".", ",")
    anos_txt = " e ".join(map(str, MET["anos_pesquisa"]))
    st.markdown(f"""
**Dados:** {n_txt} profissionais de tecnologia do **Brasil** que responderam à
*Stack Overflow Developer Survey* ({anos_txt}). Salários convertidos
para R$ mensal (cotação de R$ {cotacao_txt}).

**Modelo:** {MET['modelo']}, escolhido entre 7 algoritmos (Regressão Logística, KNN, SVM, Árvore de Decisão,
Random Forest, MLP e um baseline).

**Desempenho no teste:**
- Acerta a faixa exata em **{MET['acuracia']:.0%}** dos casos (chutar a faixa mais comum acerta {MET['acuracia_baseline']:.0%})
- Acerta a faixa ou erra por só uma em **{MET['acuracia_tolerancia']:.0%}** dos casos

**Limitações:** quem responde à pesquisa tende a ser dev mais experiente e muitos trabalham remoto para fora,
então os valores tendem a ser **mais altos que a média nacional**. Vale só para a área de tecnologia.
E correlação não é causa: uma skill costuma vir junto com experiência e cargo.
""")

st.caption("Trabalho final de Ciência de Dados · dados: Stack Overflow Developer Survey (ODbL)")
