<div align="center">

🇫🇷 [Version française](#french) | 🇬🇧 [English version](#english)

</div>

---

<a name="french"></a>

# ⚗️ Material Alchemist

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://material-alchemist.streamlit.app/)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Materials Project API](https://img.shields.io/badge/API-Materials%20Project-006699?logo=molecule&logoColor=white)
![OpenAI](https://img.shields.io/badge/AI-OpenAI%20GPT--4-412991?logo=openai&logoColor=white)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Vis-Seaborn-4C8CBF?logo=python&logoColor=white)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?logo=github-actions&logoColor=white)

**Material Alchemist** est une application web interactive de niveau industriel conçue pour l'exploration, l'analyse et la conception générative de matériaux avancés.

🌐 **[Testez l'application en ligne ici !](https://material-alchemist.streamlit.app/)**

Développé par **[Thierry Maesen](https://github.com/thierrymaesen)**.

---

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

Si vous souhaitez exécuter l'application sur votre propre machine :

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

## 👤 Auteur

**Thierry Maesen** - Développeur Python & IA
- [Mon GitHub](https://github.com/thierrymaesen)

---

<a name="english"></a>

# ⚗️ Material Alchemist

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://material-alchemist.streamlit.app/)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Materials Project API](https://img.shields.io/badge/API-Materials%20Project-006699?logo=molecule&logoColor=white)
![OpenAI](https://img.shields.io/badge/AI-OpenAI%20GPT--4-412991?logo=openai&logoColor=white)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Vis-Seaborn-4C8CBF?logo=python&logoColor=white)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?logo=github-actions&logoColor=white)

**Material Alchemist** is an industrial-grade interactive web application designed for the exploration, analysis, and generative design of advanced materials.

🌐 **[Try the live application here!](https://material-alchemist.streamlit.app/)**

Developed by **[Thierry Maesen](https://github.com/thierrymaesen)**.

---

## 🚀 Features

- **Quantum Search:** Real-time querying of the *Materials Project* database (MIT/Berkeley).
- **Industrial Missions:** Pre-configured scenarios (Solid-State Batteries, Aerospace, Magnetic Motors).
- **3D Visualization:** Interactive rendering of molecular crystal structures (`py3Dmol`).
- **Generative Design (AI):** If a material doesn't exist, OpenAI's AI takes over to invent a theoretical synthesis protocol and analyze the risks.
- **Automatic Reports:** Export results as PDF for researchers and JSON for Data/AI pipelines.

## 🔑 Prerequisites (API Keys)

To use this application, you will need your own API keys:

1. **Materials Project API Key (Required):**
   - Create a free account on [The Materials Project](https://next-gen.materialsproject.org/).
   - Retrieve your key from your dashboard ("API Keys").

2. **OpenAI API Key (Optional but recommended):**
   - Only required for the Generative Design feature.
   - Get a key on [OpenAI Platform](https://platform.openai.com/)

## 🛠️ Local Installation

If you want to run the application on your own machine:

```bash
# Clone the repository
git clone https://github.com/thierrymaesen/Material-Alchemist.git
cd Material-Alchemist

# Create a virtual environment
python -m venv venv
source venv/Scripts/activate  # On Windows: .\venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt

# Launch the application
streamlit run app_alchemist.py
```

## 📄 License

This project is licensed under the MIT License. Feel free to use and improve it!

## 👤 Author

**Thierry Maesen** - Python & AI Developer
- [My GitHub](https://github.com/thierrymaesen)
