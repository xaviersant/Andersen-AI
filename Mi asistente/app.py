import streamlit as st
import pandas as pd
import os
import pyttsx3
import asyncio
import time
from groq import Groq
from telegram import Bot
from datetime import datetime

# --- 1. CONFIGURACIÓN ---
st.set_page_config(page_title="Andersen AI - Master", page_icon="⚡", layout="wide")

# Estilo Neón Mejorado
st.markdown("""
    <style>
    .stApp { background-color: #0E1117; color: #FFFFFF; }
    .stChatMessage { background-color: #1A1C24; border-radius: 15px; border: 1px solid #30363D; margin-bottom: 10px; }
    .stSidebar { background-color: #0d1117 !important; border-right: 1px solid #30363d; }
    h1 { color: #00f2ff !important; text-shadow: 0px 0px 12px #00f2ff66; }
    .stButton>button { width: 100%; border-radius: 8px; background: #1f2328; color: #00f2ff; border: 1px solid #00f2ff; font-weight: bold; }
    .stButton>button:hover { background: #00f2ff !important; color: #000 !important; }
    </style>
    """, unsafe_allow_html=True)

# --- 2. MOTORES ---
GROQ_API_KEY = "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"
client = Groq(api_key=GROQ_API_KEY)

# --- 3. FUNCIONES ---
def decir(texto):
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 175)
        engine.say(texto)
        engine.runAndWait()
    except: pass

def guardar_nota(texto):
    df = pd.DataFrame([{"Fecha": datetime.now().strftime("%d/%m %H:%M"), "Nota": texto}])
    if not os.path.exists("nube.xlsx"): df.to_excel("nube.xlsx", index=False)
    else: pd.concat([pd.read_excel("nube.xlsx"), df], ignore_index=True).to_excel("nube.xlsx", index=False)

# --- 4. BARRA LATERAL (SIDEBAR) ---
with st.sidebar:
    st.title("⚙️ Ajustes")
    modo = st.selectbox("Modo de IA", ["Amigable", "Profesional", "Sarcástico"])
    st.divider()
    
    if st.button("🔊 Test de Voz"):
        decir("Sistema Andersen verificado")
    
    if st.button("📊 Analizar mis Notas"):
        if os.path.exists("nube.xlsx"):
            df = pd.read_excel("nube.xlsx")
            st.info(f"Tienes {len(df)} notas guardadas.")
            st.dataframe(df.tail(3))
        else:
            st.warning("Aún no hay notas.")

# --- 5. CHAT PRINCIPAL ---
st.title("⚡ Andersen AI Master")

if "chat" not in st.session_state: st.session_state.chat = []

# Mostrar historial
for m in st.session_state.chat:
    with st.chat_message(m["rol"]):
        st.markdown(m["cont"])

# Entrada
if p := st.chat_input("¿Qué hacemos hoy?"):
    st.session_state.chat.append({"rol": "user", "cont": p})
    with st.chat_message("user"): st.markdown(p)
    
    # Prompt según modo
    system_prompt = f"Eres un asistente {modo}. Responde a Andersen de forma breve."
    
    # Groq
    try:
        res = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": p}]
        )
        r_ia = res.choices[0].message.content
    except: r_ia = "⚠️ Sin conexión."

    st.session_state.chat.append({"role": "assistant", "cont": r_ia})
    with st.chat_message("assistant"): st.markdown(r_ia)
    
    # Acciones
    if "guarda" in p.lower() or "anota" in p.lower():
        guardar_nota(p)
        st.toast("📌 Nota guardada")
    
    decir(r_ia)