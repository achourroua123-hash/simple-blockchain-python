import streamlit as st
from datetime import datetime
from app import Blockchain  # Réutilise les classes du fichier app.py

st.set_page_config(page_title="Simulation d'une Blockchain", page_icon="🔗")

# La blockchain est conservée entre les interactions grâce à session_state
if "blockchain" not in st.session_state:
    st.session_state.blockchain = Blockchain()
    st.session_state.blockchain.add_block("Premier bloc de test")

blockchain = st.session_state.blockchain

st.title("🔗 Simulation d'une Blockchain simple")
st.write("Interface Streamlit interactive pour visualiser la création "
         "et la vérification d'une blockchain.")

# ---------- Ajouter un bloc ----------
st.header("➕ Ajouter un nouveau bloc")
data = st.text_input("Entrez les données du bloc")
if st.button("Ajouter le bloc"):
    if data.strip():
        blockchain.add_block(data)
        st.success(f"Bloc {len(blockchain.chain) - 1} ajouté.")
    else:
        st.warning("Veuillez saisir des données.")

# ---------- Contenu de la blockchain ----------
st.header("📜 Contenu de la Blockchain")
for block in blockchain.chain:
    with st.expander(f"Bloc {block.index}"):
        st.write(f"**Données :** {block.data}")
        st.write("**Horodatage :** "
                 f"{datetime.fromtimestamp(block.timestamp).strftime('%Y-%m-%d %H:%M:%S')}")
        st.code(f"Hash          : {block.hash}\nPrevious Hash : {block.previous_hash}")

# ---------- Vérification ----------
st.header("🧩 Vérification de l'intégrité")
if st.button("Vérifier la validité de la blockchain"):
    if blockchain.is_chain_valid():
        st.success("✅ La blockchain est valide.")
    else:
        st.error("❌ La blockchain n'est pas valide.")

# ---------- Simulation d'attaque (bonus) ----------
st.header("⚠️ Simuler une attaque")
if len(blockchain.chain) > 1:
    idx = st.number_input("Index du bloc à modifier", 1, len(blockchain.chain) - 1, 1)
    if st.button("Modifier ce bloc"):
        blockchain.chain[int(idx)].data = "MODIFICATION DE CONTENU"
        st.info(f"Le bloc {int(idx)} a été modifié. Relancez la vérification.")
