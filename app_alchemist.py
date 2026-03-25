import streamlit as st
import streamlit.components.v1 as components
from mp_api.client import MPRester
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import py3Dmol
import json
import datetime
from fpdf import FPDF, Align
from openai import OpenAI

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="Material Alchemist", page_icon="⚗️", layout="wide")
st.title("⚗️ Material Alchemist : Laboratoire IA")
st.markdown("Recherche de matériaux existants et conception générative assistée par IA.")

# --- BARRE LATÉRALE : SÉCURITÉ ET PARAMÈTRES ---
st.sidebar.header("🔑 Paramètres de Connexion")
st.sidebar.markdown("Veuillez renseigner vos clés pour activer les serveurs.")

# Champs sécurisés (type="password" cache les caractères)
MP_API_KEY = st.sidebar.text_input("Clé API - Materials Project", type="password")
OPENAI_API_KEY = st.sidebar.text_input("Clé API - OpenAI (Optionnel)", type="password")

st.sidebar.markdown("---")
st.sidebar.header("🎯 Missions Industrielles")
mission = st.sidebar.radio(
    "Sélectionnez un problème à résoudre :",
    [
        "🚗 Batterie Solide (Sans Cobalt)", 
        "🚀 Bouclier Thermique Aérospatial",
        "🧲 Moteurs Électriques Légers",
        "🧪 Mode Libre"
    ]
)

# --- DÉFINITION DES RÈGLES SELON LA MISSION ---
if mission == "🚗 Batterie Solide (Sans Cobalt)":
    elements_inclus = ["Li", "O"]
    elements_exclus = ["Co"]
    is_conducteur = False
    entree_utilisateur = "" 
elif mission == "🚀 Bouclier Thermique Aérospatial":
    elements_inclus = ["C", "Si"]
    elements_exclus = ["Fe", "Cu"]
    is_conducteur = False
    entree_utilisateur = ""
elif mission == "🧲 Moteurs Électriques Légers":
    elements_inclus = ["Nd", "Fe"]
    elements_exclus = []
    is_conducteur = True
    entree_utilisateur = ""
else:
    entree_utilisateur = st.text_input("Recherche (ex: 'Fe, O' ou 'NaCl')", "Fe, O").strip()
    elements_exclus = []
    is_conducteur = st.checkbox("Doit être conducteur (Métal)")


# --- FONCTION 3D ---
def render_3d_structure(structure_obj):
    xyz_data = f"{len(structure_obj)}\nCommentaire\n"
    for site in structure_obj:
        xyz_data += f"{site.species_string} {site.x} {site.y} {site.z}\n"
    view = py3Dmol.view(width=400, height=400)
    view.addModel(xyz_data, "xyz")
    view.setStyle({'sphere': {'radius': 0.4}, 'stick': {'radius': 0.15}})
    view.zoomTo()
    html_code = view._make_html()
    components.html(html_code, height=450, width=450)


# --- NOUVEAU : CONNEXION À L'IA OPENAI ---
def demander_avis_ia(formule, contexte):
    """Demande à l'IA d'analyser la faisabilité chimique du matériau inexistant"""
    if not OPENAI_API_KEY:
        return "Erreur : Clé OpenAI manquante.", "Méthode par défaut", "Risque générique"

    try:
        client = OpenAI(api_key=OPENAI_API_KEY)
        prompt = f"""
        Tu es un expert en science des matériaux. Le matériau theorique '{formule}' 
        n'existe pas dans la nature. Contexte industriel : {contexte}.
        Reponds OBLIGATOIREMENT selon ce format strict (ne mets rien avant ni après) :
        
        METHODES: Cite 2 méthodes de synthèse possibles, séparées par des virgules.
        RISQUES: Cite 2 risques chimiques liés à ces éléments, séparés par des virgules.
        ANALYSE: Rédige un court paragraphe expliquant les défis de création.
        """
        
        # On utilise le modèle le plus rapide (compatible avec les nouvelles clés)
        reponse = client.chat.completions.create(
            model="gpt-3.5-turbo", # On utilise un modèle sûr qui accepte toutes les clés
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        
        texte_ia = reponse.choices[0].message.content
        
        methodes = "Méthodes non définies par l'IA"
        risques = "Risques non définis par l'IA"
        analyse = texte_ia # Par défaut on met tout le texte
        
        # On découpe proprement ligne par ligne
        lignes = texte_ia.split('\n')
        for ligne in lignes:
            if ligne.startswith('METHODES:'): 
                methodes = ligne.replace('METHODES:', '').strip()
            elif ligne.startswith('RISQUES:'): 
                risques = ligne.replace('RISQUES:', '').strip()
            elif ligne.startswith('ANALYSE:'): 
                analyse = ligne.replace('ANALYSE:', '').strip()
                
        return analyse, methodes, risques
        
    except Exception as e:
        return f"Erreur de communication avec l'API OpenAI : {e}", "Erreur de connexion", "Erreur de connexion"


# --- GÉNÉRATEURS DE RAPPORTS DYNAMIQUES ---
def generer_pdf_humain(formule, date, analyse_ia, methodes, risques):
    # On s'assure que tout est bien du texte
    analyse_ia = str(analyse_ia)
    methodes = str(methodes)
    risques = str(risques)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", 'B', 16)
    pdf.cell(w=0, h=10, text="RAPPORT DE SYNTHESE ASSISTE PAR IA", new_x="LMARGIN", new_y="NEXT", align=Align.C)
    
    pdf.set_font("Helvetica", 'I', 12)
    pdf.cell(w=0, h=10, text=f"Date : {date} | Cible Theorique : {formule}", new_x="LMARGIN", new_y="NEXT", align=Align.C)
    pdf.line(10, 30, 200, 30)
    pdf.ln(10)
    
    texte = f"""
1. CONSTAT :
Le materiau {formule} n'existe pas dans les bases de donnees. Protocole de synthese genere.

2. METHODES DE SYNTHESE PROPOSEES PAR L'IA :
{methodes}

3. RISQUES PHYSIQO-CHIMIQUES IDENTIFIES :
{risques}

4. ANALYSE EXPERTE :
{analyse_ia}
"""
    texte_propre = texte.encode('latin-1', 'replace').decode('latin-1')
    pdf.set_font("Helvetica", '', 12)
    pdf.multi_cell(w=0, h=8, text=texte_propre)
    return bytes(pdf.output())


def generer_json_ia(formule, mission_type, date, methodes, risques):
    # On force la conversion en liste en séparant par la virgule (et on sécurise si c'est déjà une liste d'erreur)
    try:
        meth_list = methodes.split(',') if isinstance(methodes, str) else ["Non defini"]
        risk_list = risques.split(',') if isinstance(risques, str) else ["Non defini"]
    except:
        meth_list = ["Erreur de formatage"]
        risk_list = ["Erreur de formatage"]

    data_ia = {
        "metadata": {"timestamp": date, "status": "THEORETICAL", "target_formula": str(formule)},
        "ai_task": "COMPUTE_SYNTHESIS_VIABILITY",
        "parameters": {
            "suggested_methods": [m.strip() for m in meth_list],
            "risk_factors": [r.strip() for r in risk_list]
        }
    }
    return json.dumps(data_ia, indent=4, ensure_ascii=False)


# --- MOTEUR DE RECHERCHE ---
# On bloque le bouton si la clé MP manque
if not MP_API_KEY:
    st.warning("Veuillez entrer votre clé API Materials Project dans le menu de gauche pour commencer.")
else:
    if st.button("🚀 Lancer l'exploration quantique"):
        with st.spinner('L\'Alchimiste interroge les serveurs du MIT...'):
            try:
                with MPRester(MP_API_KEY) as mpr:
                    
                    is_formula_search = False
                    if mission == "🧪 Mode Libre" and "," not in entree_utilisateur and entree_utilisateur != "":
                        docs = mpr.materials.summary.search(
                            formula=entree_utilisateur, is_stable=True,
                            fields=["material_id", "formula_pretty", "density", "band_gap", "is_magnetic", "structure"]
                        )
                        nom_cible = entree_utilisateur
                    else:
                        if mission == "🧪 Mode Libre":
                            elements_inclus = entree_utilisateur.replace(" ", "").split(",")
                        nom_cible = "-".join(elements_inclus)    
                        docs = mpr.materials.summary.search(
                            elements=elements_inclus, exclude_elements=elements_exclus if elements_exclus else None,
                            is_stable=True, fields=["material_id", "formula_pretty", "density", "band_gap", "is_magnetic", "structure"]
                        )

                    if is_conducteur:
                        candidats = [d for d in docs if d.band_gap == 0]
                    else:
                        candidats = [d for d in docs if d.band_gap > 0]
                    
                    # --- LE PLAN B (INVENTION PAR L'IA) ---
                    if not candidats:
                        st.warning("⚠️ ALERTE : Matériau Inconnu dans la base naturelle.")
                        
                        if not OPENAI_API_KEY:
                            st.error("Pour générer le rapport théorique sur ce matériau inconnu, vous devez fournir une clé API OpenAI à gauche.")
                        else:
                            st.info("💡 Interrogation du modèle OpenAI pour la conception générative...")
                            
                            # On appelle GPT !
                            analyse, methodes, risques = demander_avis_ia(nom_cible, mission)
                            date_du_jour = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                            
                            colA, colB = st.columns(2)
                            with colA:
                                st.subheader("👨‍🔬 Rapport R&D (PDF)")
                                pdf_bytes = generer_pdf_humain(nom_cible, date_du_jour, analyse, methodes, risques)
                                st.download_button("📥 Télécharger", pdf_bytes, f"Synthese_{nom_cible}.pdf", 'application/pdf')
                                
                            with colB:
                                st.subheader("🤖 Transmission IA (JSON)")
                                json_str = generer_json_ia(nom_cible, mission, date_du_jour, methodes, risques)
                                st.download_button("📥 Télécharger", json_str, f"IA_{nom_cible}.json", 'application/json')
                    
                    # --- LE PLAN A (RÉSULTATS CLASSIQUES) ---
                    else:
                        st.success(f"BINGO ! {len(candidats)} candidats trouvés.")
                        candidats = sorted(candidats, key=lambda x: x.density, reverse=True)
                        
                        col1, col2, col3 = st.columns([1.5, 1, 1])
                        with col1:
                            donnees = [{"ID": d.material_id, "Formule": d.formula_pretty, "Densité": round(d.density, 2)} for d in candidats]
                            st.dataframe(pd.DataFrame(donnees).head(10), height=350)
                        with col2:
                            import warnings; warnings.filterwarnings('ignore')
                            fig, ax = plt.subplots(figsize=(4, 4))
                            sns.histplot(data=pd.DataFrame(donnees), x="Densité", kde=True, color="#2ecc71", ax=ax)
                            st.pyplot(fig)
                        with col3:
                            st.subheader(f"🧊 {candidats[0].formula_pretty}")
                            render_3d_structure(candidats[0].structure)

            except Exception as e:
                st.error(f"Erreur : {e}")
                
# --- FOOTER PROFESSIONNEL ---
st.markdown("""
<style>
.footer {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    background-color: #0E1117;
    color: #FAFAFA;
    text-align: center;
    padding: 10px;
    font-size: 14px;
    border-top: 1px solid #333;
    z-index: 1000;
}
.footer a {
    color: #4CAF50;
    text-decoration: none;
    font-weight: bold;
}
.footer a:hover {
    color: #45a049;
    text-decoration: underline;
}
/* Ajout d'une marge en bas de la page principale pour ne pas cacher de contenu avec le footer fixe */
.main .block-container {
    padding-bottom: 80px;
}
</style>

<div class="footer">
    <p>⚗️ Material Alchemist v1.0 | Développé avec passion par <a href="https://github.com/thierrymaesen" target="_blank">Thierry Maesen</a></p>
</div>
""", unsafe_allow_html=True)