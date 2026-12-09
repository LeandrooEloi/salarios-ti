"""Quanto valem suas skills? Dashboard Streamlit que consome o modelo treinado no Colab."""
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Quanto valem suas skills?", page_icon="💰", layout="wide",
                   initial_sidebar_state="collapsed")

# ============================================================
# Modelo
# ============================================================
@st.cache_resource
def carregar():
    return joblib.load("modelo_salario.joblib")


pacote = carregar()
modelo = pacote["modelo"]
FAIXAS = pacote["faixas"]
GRADE = np.array(pacote["grade_salario"], dtype=float)
CDF_FAIXA = np.array(pacote["cdf_por_faixa"])  # distribuição acumulada do salário em cada faixa
COLS = pacote["colunas"]
SKILLS = pacote["skills_por_grupo"]
OPC = pacote["opcoes"]
MET = pacote["metricas"]

AZUIS = ["#84b9f3", "#257de0", "#1757ac"]  # uma cor por faixa (claro → escuro)
ICONES = {"Linguagens": "⌨️", "Bancos de dados": "🗄️", "Nuvem e plataformas": "☁️", "Frameworks web": "🧩"}
NOMES = {"Bash/Shell (all shells)": "Bash/Shell", "Dynamodb": "DynamoDB", "Amazon Web Services (AWS)": "AWS",
         "Microsoft SQL Server": "SQL Server", "Microsoft Azure": "Azure", "Digital Ocean": "DigitalOcean"}


def nome(s):
    return NOMES.get(s, s)


def brl(v):
    return f"R$ {v:,.0f}".replace(",", ".")


def brl_curto(v):
    return f"R$ {v / 1000:.1f} mil".replace(".", ",")


def montar(experiencia, escolaridade, area, modelo_trabalho, marcadas):
    linha = {"experiencia": experiencia, "escolaridade": escolaridade,
             "area": area, "modelo_trabalho": modelo_trabalho}
    linha.update(EXTRA)  # idade, anos programando, trabalha para fora, vínculo, porte, lidera pessoas
    linha.update({c: int(c in marcadas) for c in COLS["skills"]})
    return linha


def prever(linhas):
    df = pd.DataFrame(linhas)[COLS["num"] + COLS["cat"] + COLS["skills"]]
    return modelo.predict_proba(df)


def valor_esperado(probs):
    """Valor do meio (mediana) da distribuição de salário prevista.
    Mistura as distribuições reais de cada faixa, pesadas pela probabilidade, e pega o ponto de 50%.
    Assim, se uma faixa tem mais de 50% de chance, a estimativa cai dentro dela."""
    vals = np.array([np.interp(0.5, cdf, GRADE) for cdf in np.atleast_2d(probs) @ CDF_FAIXA])
    return vals[0] if np.ndim(probs) == 1 else vals


def html(s):
    # translate="no": impede o tradutor do navegador de transformar "R$ 9,8 mil" em "R$ 9,8 milhões"
    st.markdown(f'<div translate="no" class="notranslate">{s}</div>', unsafe_allow_html=True)


# ============================================================
# Idioma: o Streamlit marca a página como inglês (lang="en"). O tradutor automático do navegador
# então "traduz" do inglês, onde "mil" significa milhão. Declaramos pt-BR e desligamos a tradução.
# ============================================================
components.html("""<script>
const d = window.parent.document;
d.documentElement.lang = "pt-BR";
d.documentElement.setAttribute("translate", "no");
d.documentElement.classList.add("notranslate");
if (!d.querySelector('meta[name="google"]')) {
  const m = d.createElement("meta"); m.name = "google"; m.content = "notranslate"; d.head.appendChild(m);
}
</script>""", height=0)

# ============================================================
# Estilo
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
.stApp, .stApp p, .stApp label, .stApp input, .stApp button, .stApp h1, .stApp h2, .stApp h3,
.stMarkdown, .stMarkdown div {font-family: 'Inter', sans-serif;}
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none !important;}
[data-testid="stHeader"] {background: transparent; height: 0;}
.stElementContainer:has(iframe[height="0"]) {display: none;}
.block-container {padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1240px;}

/* Cabeçalho */
.hero {background: linear-gradient(120deg, #0e3d7e 0%, #1757ac 40%, #257de0 100%); border-radius: 24px;
       padding: 2.2rem 2.4rem; color: #fff; position: relative; overflow: hidden; margin-bottom: 1.6rem;}
.hero::after {content: ""; position: absolute; right: -80px; top: -80px; width: 320px; height: 320px;
              border-radius: 50%; background: radial-gradient(circle, rgba(255,255,255,.18), rgba(255,255,255,0) 70%);}
.hero .tag {display: inline-block; font-size: .72rem; font-weight: 600; letter-spacing: .08em; text-transform: uppercase;
            background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.25); padding: .3rem .7rem; border-radius: 99px;}
.hero h1 {color: #fff; font-size: 2.3rem; font-weight: 800; letter-spacing: -.02em; margin: .8rem 0 .4rem; padding: 0;}
.hero p {color: rgba(255,255,255,.86); font-size: 1.02rem; max-width: 640px; margin: 0;}
.hero .stats {display: flex; gap: .7rem; flex-wrap: wrap; margin-top: 1.4rem;}
.hero .stat {background: rgba(255,255,255,.12); border: 1px solid rgba(255,255,255,.2); border-radius: 14px; padding: .6rem 1rem;}
.hero .stat b {display: block; font-size: 1.15rem; font-weight: 700; color: #fff;}
.hero .stat span {font-size: .75rem; color: rgba(255,255,255,.78);}

/* Cartões */
.st-key-card_perfil, .st-key-card_resultado {background: #fff; border: 1px solid #e6ebf2; border-radius: 22px;
    padding: 1.6rem 1.7rem 1.4rem; box-shadow: 0 1px 2px rgba(16,24,40,.04), 0 12px 32px rgba(16,24,40,.06);}
.secao {display: flex; align-items: center; gap: .6rem; margin: .2rem 0 .9rem;}
.secao .num {width: 26px; height: 26px; border-radius: 8px; background: #eef5fe; color: #257de0; font-weight: 700;
             font-size: .8rem; display: flex; align-items: center; justify-content: center;}
.secao .tit {font-weight: 700; font-size: 1.02rem; color: #191919;}
.secao .sub {margin-left: auto; font-size: .78rem; color: #666;}
.divisor {height: 1px; background: #eef1f5; margin: 1.2rem 0 1.1rem;}

/* KPIs */
.kpis {display: grid; grid-template-columns: 1.3fr 1fr 1fr; gap: .7rem; margin-bottom: 1.3rem;}
.kpi {border: 1px solid #e6ebf2; border-radius: 16px; padding: 1rem 1.1rem; background: #fff;}
.kpi .rot {font-size: .68rem; color: #666; font-weight: 600; text-transform: uppercase; letter-spacing: .04em; white-space: nowrap;}
.kpi .val {font-size: 1.45rem; font-weight: 800; color: #191919; letter-spacing: -.02em; margin-top: .3rem; line-height: 1.15;}
.kpi .det {font-size: .8rem; color: #666; margin-top: .25rem;}
.kpi.destaque {background: linear-gradient(135deg, #1757ac, #257de0); border: none;}
.kpi.destaque .rot, .kpi.destaque .det {color: rgba(255,255,255,.82);}
.kpi.destaque .val {color: #fff;}

/* Barras */
.barra {display: grid; grid-template-columns: 150px 1fr 48px; align-items: center; gap: .8rem; margin: .5rem 0;}
.barra .nome {font-size: .88rem; color: #191919; font-weight: 500;}
.barra .nome small {display: block; color: #666; font-weight: 400; font-size: .74rem;}
.barra .trilho {background: #f1f4f8; border-radius: 99px; height: 12px; overflow: hidden;}
.barra .preench {height: 100%; border-radius: 99px;}
.barra .pct {font-size: .85rem; font-weight: 600; color: #191919; text-align: right;}
.barra.top .nome {font-weight: 700;}
.barra.cmp {grid-template-columns: 150px 1fr 82px;}

/* Próximos passos */
.passos {display: grid; grid-template-columns: repeat(auto-fill, minmax(165px, 1fr)); gap: .7rem;}
.passo {border: 1px solid #e6ebf2; border-radius: 14px; padding: .85rem .95rem; background: #fbfcfe;}
.passo .s {font-weight: 700; color: #191919; font-size: .95rem;}
.passo .g {font-size: .74rem; color: #666; margin-top: .1rem;}
.passo .ganho {display: inline-block; margin-top: .55rem; font-size: .8rem; font-weight: 700; color: #1757ac;
               background: #eef5fe; padding: .2rem .55rem; border-radius: 99px;}
.nota {font-size: .78rem; color: #666; background: #f7f9fc; border-radius: 12px; padding: .75rem .9rem; margin-top: 1.2rem;}

/* Resumo fixo no celular */
.resumo-fixo {display: none; position: fixed; left: 12px; right: 12px; bottom: 12px; z-index: 1000;
              background: linear-gradient(120deg, #1757ac, #257de0); color: #fff; border-radius: 18px;
              padding: .75rem 1rem; box-shadow: 0 10px 30px rgba(23,87,172,.35); align-items: center; gap: .8rem;}
.resumo-fixo .r1 {font-size: .68rem; text-transform: uppercase; letter-spacing: .06em; opacity: .8;}
.resumo-fixo .r2 {font-size: 1.02rem; font-weight: 800;}
.resumo-fixo .dir {margin-left: auto; text-align: right;}
.resumo-fixo a {color: #fff; font-size: .72rem; opacity: .85; text-decoration: underline;}

/* Sobre o modelo */
.sobre {display: grid; grid-template-columns: repeat(4, 1fr); gap: .8rem; margin: .4rem 0 1rem;}
.sobre .kpi .val {font-size: 1.25rem;}

/* Widgets */
.stSlider [data-baseweb="slider"] {padding-top: .3rem;}
[data-testid="stWidgetLabel"] p {font-weight: 600; font-size: .86rem; color: #333;}

@media (max-width: 900px) {
  .hero {padding: 1.6rem 1.4rem;} .hero h1 {font-size: 1.7rem;}
  .hero .stats {display: grid; grid-template-columns: 1fr 1fr; gap: .5rem;}
  .hero .stat {padding: .5rem .75rem;} .hero .stat b {font-size: 1rem;}
  .passos {grid-template-columns: 1fr 1fr; gap: .55rem;}
  .passo {padding: .7rem .75rem;} .passo .s {font-size: .88rem;}
  .barra .nome {font-size: .82rem;}
  .resumo-fixo {display: flex !important;}
  .block-container {padding-bottom: 6rem;}
  .kpis {grid-template-columns: 1fr;} .sobre {grid-template-columns: repeat(2, 1fr);}
  .barra {grid-template-columns: 128px 1fr 40px; gap: .6rem;} .barra.cmp {grid-template-columns: 110px 1fr 76px;}
  .st-key-card_perfil, .st-key-card_resultado {padding: 1.2rem 1.1rem;}
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# Cabeçalho
# ============================================================
n_txt = f"{MET['n_profissionais']:,}".replace(",", ".")
html(f"""
<div class="hero">
  <span class="tag">Ciência de Dados · Modelo preditivo</span>
  <h1>Quanto valem suas skills?</h1>
  <p>Monte seu perfil e veja em qual faixa de salário mensal ele estaria hoje no mercado de tecnologia brasileiro
  e o que estudar para subir de faixa.</p>
  <div class="stats">
    <div class="stat"><b>{n_txt}</b><span>profissionais no Brasil</span></div>
    <div class="stat"><b>{len(COLS['skills'])}</b><span>habilidades analisadas</span></div>
    <div class="stat"><b>{MET['acuracia']:.0%}</b><span>acerto da faixa exata (chute: {MET['acuracia_baseline']:.0%})</span></div>
    <div class="stat"><b>{MET['modelo']}</b><span>melhor de 6 algoritmos</span></div>
  </div>
</div>
""")

esq, dir_ = st.columns([5, 7], gap="large")

# ============================================================
# Perfil
# ============================================================
with esq:
    with st.container(key="card_perfil"):
        html('<div class="secao"><div class="num">1</div><div class="tit">Seu perfil</div></div>')
        experiencia = st.slider("Anos de experiência na área", 0, 30, 1,
                                help="Conta estágio, freelas e trabalho. Ainda não trabalhou? Deixe 0.")
        escolaridade = st.selectbox("Escolaridade", OPC["escolaridade"],
                                    index=OPC["escolaridade"].index("Graduação incompleta"))
        areas = st.pills("Áreas em que você atua ou quer atuar", OPC["area"], selection_mode="multi",
                         default=["Back-end"], help="Pode escolher mais de uma: o resultado compara as áreas.")
        modelo_trabalho = st.segmented_control("Modelo de trabalho", OPC["modelo_trabalho"], default="Híbrido")

        # Um toggle em vez de st.expander: o expander fechava sozinho a cada clique lá dentro
        idade, anos_programando, fora, vinculo, porte, lidera = 21, 2, False, "Empregado (CLT)", "Não sei", False
        if st.toggle("Informar mais detalhes (opcional, deixa a estimativa mais precisa)", key="detalhes"):
            c1, c2 = st.columns(2)
            idade = c1.number_input("Idade", 16, 70, 21, key="idade")
            anos_programando = c2.number_input("Anos programando", 0, 50, 2, key="anos_prog",
                                               help="Conta desde quando começou a programar, inclusive estudando.")
            fora = st.toggle("Trabalho (ou quero trabalhar) para empresa de fora, recebendo em dólar/euro", key="fora")
            vinculo = st.segmented_control("Vínculo", OPC["vinculo"], default="Empregado (CLT)", key="vinculo")
            porte = st.selectbox("Tamanho da empresa", ["Não sei"] + OPC["porte_empresa"], key="porte")
            lidera = st.toggle("Lidero uma equipe", key="lidera")
        EXTRA = {"idade": idade, "anos_programando": anos_programando,
                 "trabalha_para_fora": "Sim" if fora else "Não",
                 "vinculo": vinculo or "Empregado (CLT)",
                 "porte_empresa": np.nan if porte == "Não sei" else porte,
                 "lidera_pessoas": "Sim" if lidera else "Não"}

        html('<div class="divisor"></div>')
        html('<div class="secao"><div class="num">2</div><div class="tit">Suas habilidades</div>'
             '<div class="sub">toque para marcar</div></div>')
        marcadas = []
        for grupo, itens in SKILLS.items():
            escolha = st.pills(f"{ICONES.get(grupo, '')} {grupo}", itens, selection_mode="multi",
                               format_func=nome, key=grupo)
            marcadas += [f"{grupo}: {s}" for s in escolha]

# ============================================================
# Resultado
# ============================================================
avisos = []
if not areas:
    areas = ["Back-end"]
    avisos.append("Nenhuma área marcada: usando **Back-end** como padrão.")
if not modelo_trabalho:
    modelo_trabalho = "Híbrido"
    avisos.append("Nenhum modelo de trabalho marcado: usando **Híbrido** como padrão.")

probs_area = prever([montar(experiencia, escolaridade, a, modelo_trabalho, marcadas) for a in areas])
probs = probs_area.mean(axis=0)
base = float(valor_esperado(probs))
i_max = int(np.argmax(probs))
chance_10k = probs[2:].sum()

with dir_:
    with st.container(key="card_resultado"):
        html('<div id="resultado"></div><div class="secao"><div class="num">3</div><div class="tit">Seu resultado</div>'
             f'<div class="sub">{len(marcadas)} habilidade(s) · {len(areas)} área(s)</div></div>')
        for aviso in avisos:
            st.caption(f"⚠️ {aviso}")

        html(f"""
<div class="kpis">
  <div class="kpi destaque"><div class="rot">Faixa mais provável</div>
    <div class="val">{FAIXAS[i_max]}</div><div class="det">{probs[i_max]:.0%} de chance · por mês</div></div>
  <div class="kpi"><div class="rot">Estimativa</div>
    <div class="val">{brl(round(base, -2))}</div><div class="det">por mês, valor típico previsto</div></div>
  <div class="kpi"><div class="rot">Acima de R$ 10 mil</div>
    <div class="val">{chance_10k:.0%}</div><div class="det">chance de ganhar isso ou mais</div></div>
</div>
""")

        barras = "".join(
            f'<div class="barra{" top" if i == i_max else ""}" title="{f}: {p:.0%}">'
            f'<div class="nome">{f}</div><div class="trilho"><div class="preench" '
            f'style="width:{max(p * 100, 1.5):.1f}%;background:{AZUIS[i]}"></div></div>'
            f'<div class="pct">{p:.0%}</div></div>'
            for i, (f, p) in enumerate(zip(FAIXAS, probs)))
        html(f'<div class="secao" style="margin-top:.2rem"><div class="tit" style="font-size:.92rem">'
             f'Chance de cada faixa salarial</div></div>{barras}')

        # Comparativo entre áreas
        if len(areas) > 1:
            valores = valor_esperado(probs_area)
            ordem = np.argsort(-valores)
            maximo = valores.max()
            linhas = "".join(
                f'<div class="barra cmp{" top" if k == 0 else ""}" title="{areas[j]}: {brl(round(valores[j], -2))}">'
                f'<div class="nome">{areas[j]}<small>{FAIXAS[int(np.argmax(probs_area[j]))]}</small></div>'
                f'<div class="trilho"><div class="preench" style="width:{valores[j] / maximo * 100:.1f}%;'
                f'background:{"#257de0" if k == 0 else "#b6d5f8"}"></div></div>'
                f'<div class="pct">{brl_curto(valores[j])}</div></div>'
                for k, j in enumerate(ordem))
            html('<div class="divisor"></div><div class="secao"><div class="tit" style="font-size:.92rem">'
                 'Comparativo entre as áreas escolhidas</div><div class="sub">estimativa mensal</div></div>'
                 f'{linhas}')

        # Próximos passos: testa cada skill não marcada e mede o ganho na estimativa
        candidatas = [c for c in COLS["skills"] if c not in marcadas]
        if candidatas:
            linhas = [montar(experiencia, escolaridade, a, modelo_trabalho, marcadas + [c])
                      for c in candidatas for a in areas]
            p = prever(linhas).reshape(len(candidatas), len(areas), -1).mean(axis=1)
            ganhos = valor_esperado(p) - base
            top = [(c, g) for c, g in sorted(zip(candidatas, ganhos), key=lambda t: -t[1])[:6] if g >= 50]
            if top:
                cards = "".join(
                    f'<div class="passo"><div class="s">{nome(c.split(": ", 1)[1])}</div>'
                    f'<div class="g">{ICONES.get(c.split(": ", 1)[0], "")} {c.split(": ", 1)[0]}</div>'
                    f'<div class="ganho">+{brl(round(g, -1))}/mês</div></div>' for c, g in top)
                html('<div class="divisor"></div><div class="secao"><div class="tit" style="font-size:.92rem">'
                     '📚 O que estudar a seguir</div><div class="sub">maior impacto na sua estimativa</div></div>'
                     f'<div class="passos">{cards}</div>')

        html('<div class="nota">ℹ️ Estimativa <b>educativa</b>, não uma promessa de salário. Os dados vêm de '
             'quem respondeu à pesquisa do Stack Overflow, que tende a ganhar acima da média nacional.</div>')

html(f'<div class="resumo-fixo"><div><div class="r1">Faixa mais provável</div>'
     f'<div class="r2">{FAIXAS[i_max]}</div></div><div class="dir"><div class="r1">Estimativa</div>'
     f'<div class="r2">{brl(round(base, -2))}</div><a href="#resultado">ver detalhes ↓</a></div></div>')

# ============================================================
# Sobre o modelo
# ============================================================
st.write("")
with st.expander("Como o modelo funciona"):
    cotacao_txt = f"{MET['cotacao']:.2f}".replace(".", ",")
    anos_txt = " e ".join(map(str, MET["anos_pesquisa"]))
    html(f"""
<div class="sobre">
  <div class="kpi"><div class="rot">Acerto da faixa exata</div><div class="val">{MET['acuracia']:.0%}</div>
    <div class="det">chute: {MET['acuracia_baseline']:.0%}</div></div>
  <div class="kpi"><div class="rot">F1-macro</div><div class="val">{str(round(MET['f1_macro'], 2)).replace('.', ',')}</div>
    <div class="det">chute: {str(round(MET['f1_baseline'], 2)).replace('.', ',')}</div></div>
  <div class="kpi"><div class="rot">Algoritmos testados</div><div class="val">6</div>
    <div class="det">+ baseline, validação cruzada</div></div>
  <div class="kpi"><div class="rot">Base de dados</div><div class="val">{n_txt}</div>
    <div class="det">profissionais · {anos_txt}</div></div>
</div>
""")
    st.markdown(f"""
- **Dados:** profissionais de tecnologia do **Brasil** na *Stack Overflow Developer Survey* ({anos_txt}).
  Quem respondeu em reais teve o valor anual dividido por 12; quem respondeu em outra moeda foi convertido
  com cotação de R\\$ {cotacao_txt}. Valores mensais digitados no campo anual foram corrigidos.
- **Modelo:** {MET['modelo']}, escolhido por validação cruzada entre 6 algoritmos (Regressão Logística, KNN,
  SVM, Árvore de Decisão, Random Forest e MLP) e comparado a um baseline que sempre chuta a faixa mais comum.
- **Desempenho:** acerta a faixa exata em {MET['acuracia']:.0%} dos casos de teste, contra {MET['acuracia_baseline']:.0%}
  do baseline. Errar por uma faixa ainda acontece: use o resultado como tendência, não como valor exato.
- **Mais de uma área:** o resultado é a média das previsões de cada área escolhida.
- **Limitações:** quem responde à pesquisa tende a ser dev mais experiente e de empresas maiores, então os
  valores ficam **acima da média nacional** (a mediana de dev CLT no CAGED é cerca de R\\$ 7,5 mil), principalmente
  para iniciantes. Vale só para tecnologia. Correlação não é causa.
""")

st.caption("Trabalho final de Ciência de Dados · dados: Stack Overflow Developer Survey (ODbL)")
