# ⚗️ Material Alchemist

**Material Alchemist** est une application web interactive de niveau industriel conçue pour l'exploration, l'analyse et la conception générative de matériaux avancés. 

Développé par **[Thierry Maesen](https://github.com/thierrymaesen)**.

## 🚀 Fonctionnalités
- **Recherche Quantique :** Interrogation en temps réel de la base de données du *Materials Project* (MIT/Berkeley).
- **Missions Industrielles :** Scénarios pré-configurés (Batteries solides, Aérospatial, Moteurs magnétiques).
- **Visualisation 3D :** Rendu interactif des structures cristallines moléculaires (`py3Dmol`).
- **Conception Générative (IA) :** Si un matériau n'existe pas, l'IA d'OpenAI prend le relais pour inventer un protocole de synthèse théorique et analyser les risques.
- **Rapports Automatiques :** Exportation des résultats en PDF pour les chercheurs et en JSON pour les pipelines Data/IA.

## 🔑 Prérequis (API Keys)
Pour utiliser cette application, vous aurez besoin de vos propres clés API :
1. **Materials Project API Key (Obligatoire) :** 
   - Créez un compte gratuit sur [The Materials Project](https://next-gen.materialsproject.org/).
   - Récupérez votre clé dans votre tableau de bord ("API Keys").
2. **OpenAI API Key (Optionnelle mais recommandée) :**
   - Nécessaire uniquement pour la fonctionnalité de Conception Générative.
   - Obtenez une clé sur [OpenAI Platform](https://platform.openai.com/) 

## 🛠️ Installation en local
```bash
# Cloner le dépôt
git clone https://github.com/thierrymaesen/Material-Alchemist.git
cd Material-Alchemist

# Créer un environnement virtuel
python -m venv venv
source venv/Scripts/activate  # Sous Windows : .\venv\Scripts\Activate

# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
streamlit run app_alchemist.py
```

## 📄 Licence
Ce projet est sous licence MIT. Libre à vous de l'utiliser et de l'améliorer !