import streamlit as st
import pandas as pd
import os

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="Ayoub Évaluation 2025", page_icon="📈", layout="centered")

# --- STYLE PERSONNALISÉ (CSS) ---
st.markdown("""
    <style>
    .main { background-color: #f8fafc; }
    .stProgress > div > div > div > div { background-color: #10b981; }
    h1 { color: #1e293b; font-family: 'Helvetica Neue', sans-serif; text-align: center; }
    .stButton>button { 
        background-color: #2563eb; color: white; border-radius: 8px; 
        border: none; padding: 10px; transition: 0.3s;
    }
    .stButton>button:hover { background-color: #1d4ed8; border: none; }
    .trait-box { 
        padding: 20px; background-color: white; border-radius: 15px; 
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1); border-left: 5px solid #2563eb;
    }
    </style>
    """, unsafe_allow_html=True)

# --- DONNÉES : QUALITÉS ET DÉFAUTS ---
traits = [
    # Qualités
    ("Curiosité", "Qualité"), ("Ouverture d'esprit", "Qualité"), ("Sagesse", "Qualité"),
    ("Pensée analytique", "Qualité"), ("Concentration", "Qualité"), ("Résilience", "Qualité"),
    ("Patience", "Qualité"), ("Calme", "Qualité"), ("Optimisme", "Qualité"),
    ("Humilité", "Qualité"), ("Discipline", "Qualité"), ("Fiabilité", "Qualité"),
    ("Créativité", "Qualité"), ("Ambition", "Qualité"), ("Ponctualité", "Qualité"),
    ("Diligence", "Qualité"), ("Empathie", "Qualité"), ("Bonté", "Qualité"),
    ("Loyauté", "Qualité"), ("Charisme", "Qualité"), ("Honnêteté", "Qualité"), ("Tact", "Qualité"),
    # Défauts
    ("Entêtement", "Défaut"), ("Égocentrisme", "Défaut"), ("Besoin d'attention", "Défaut"),
    ("Mentalité de victime", "Défaut"), ("Insécurité", "Défaut"), ("Impatience", "Défaut"),
    ("Attitude défensive", "Défaut"), ("Sur-réflexion (Overthinking)", "Défaut"), ("Humeur changeante", "Défaut"),
    ("Procrastination", "Défaut"), ("Désorganisation", "Défaut"), ("Paresse", "Défaut"),
    ("Perfectionnisme paralysant", "Défaut"), ("Arrogance", "Défaut"), ("Commérage", "Défaut"),
    ("Agressivité passive", "Défaut"), ("Tendance à juger", "Défaut"), ("Franchise brutale", "Défaut")
]

# --- INITIALISATION ---
if 'page' not in st.session_state:
    st.session_state.page = 0
if 'responses' not in st.session_state:
    st.session_state.responses = {}

# --- TITRE PRINCIPAL ---
st.title("Ayoub : Évaluation 2025")

# --- PAGE D'INTRODUCTION ---
if st.session_state.page == 0:
    st.markdown('<div class="trait-box">', unsafe_allow_html=True)
    st.write("""
    **Message :** Dans une démarche de développement personnel pour 2025, je sollicite votre regard honnête sur mes qualités et axes d'amélioration. Merci de contribuer à mon évolution.
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    st.write("---")
    if st.button("Commencer l'évaluation"):
        st.session_state.page += 1
        st.rerun()

# --- PAGES DU QUESTIONNAIRE ---
elif 0 < st.session_state.page <= len(traits):
    current_idx = st.session_state.page - 1
    trait_name, trait_type = traits[current_idx]
    
    # Barre de progression
    progress = st.session_state.page / len(traits)
    st.progress(progress)
    st.write(f"Élément {st.session_state.page} sur {len(traits)}")

    # Affichage du trait
    st.markdown(f"""
    <div class="trait-box">
        <h4 style="color: {'#10b981' if trait_type == 'Qualité' else '#ef4444'};">{trait_type}</h4>
        <h2>{trait_name}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    score = st.select_slider("Notez de 1 (Faible) à 10 (Élevé) :", options=list(range(1, 11)), value=5)
    
    if st.button("Suivant"):
        st.session_state.responses[trait_name] = score
        st.session_state.page += 1
        st.rerun()

# --- PAGE FINALE ---
else:
    st.balloons()
    st.success("Merci ! Votre évaluation a été enregistrée avec succès.")
    
    if st.button("Envoyer"):
        df = pd.DataFrame([st.session_state.responses])
        if not os.path.isfile('results.csv'):
            df.to_csv('results.csv', index=False)
        else:
            df.to_csv('results.csv', mode='a', header=False, index=False)
        st.write("Données transmises au système d'analyse d'Ayoub.")