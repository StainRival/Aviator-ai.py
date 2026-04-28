import streamlit as st

st.set_page_config(page_title="Aviator AI", layout="centered")

if "historico" not in st.session_state:
    st.session_state.historico = []

def adicionar(valor):
    st.session_state.historico.append(valor)

def sequencia():
    count = 0
    for x in reversed(st.session_state.historico):
        if x < 1.5:
            count += 1
        else:
            break
    return count

def media():
    dados = st.session_state.historico[-5:]
    return sum(dados)/len(dados) if dados else 0

def prob():
    dados = st.session_state.historico[-20:]
    return sum(1 for x in dados if x >= 1.5)/len(dados) if dados else 0

def score():
    seq = min(sequencia()/5,1)
    med = min(media()/2,1)
    pr = prob()
    return round((seq*0.4 + med*0.3 + pr*0.3)*100,2)

def sinal():
    s = score()
    if s >= 70:
        return "🔥 FORTE"
    elif s >= 50:
        return "⚠️ MODERADO"
    else:
        return "🚫 EVITAR"

st.title("🤖 Aviator AI Analyzer")

valor = st.number_input("Multiplicador:", min_value=1.0, step=0.01)

if st.button("Adicionar"):
    adicionar(valor)

if st.session_state.historico:
    st.metric("Score", f"{score()}%")
    st.metric("Sinal", sinal())
    st.metric("Sequência", sequencia())
    st.metric("Probabilidade", f"{round(prob()*100,2)}%")

    st.write("Histórico:", st.session_state.historico)
