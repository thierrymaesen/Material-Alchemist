import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def tracer_carte_magique():
    print("🎨 Le Cartographe prépare sa toile...")
    
    try:
        # On lit le fichier généré par le script précédent
        df = pd.read_csv("arsenal_alchimique.csv", sep=";")
        
        # Configuration du style du graphique
        plt.figure(figsize=(10, 6))
        sns.set_theme(style="darkgrid")
        
        # Création du nuage de points
        sns.scatterplot(
            data=df, 
            x="Volume (Å3)", 
            y="Densité (g/cm3)", 
            hue="Conducteur ?",      # Couleur selon la conductivité
            palette=["#e74c3c", "#3498db"], # Rouge et Bleu
            alpha=0.7,               # Transparence des points
            s=100                    # Taille des points
        )
        
        # Ajout des titres
        plt.title("Carte des Matériaux : Densité vs Volume", fontsize=16, fontweight='bold')
        plt.xlabel("Volume de la structure (Å³)", fontsize=12)
        plt.ylabel("Densité (g/cm³)", fontsize=12)
        
        # Sauvegarde du graphique en image haute qualité
        plt.savefig("carte_materiaux.png", dpi=300, bbox_inches='tight')
        
        print("✅ Magnifique ! La 'carte_materiaux.png' a été sauvegardée dans votre dossier.")
        
        # Affichage du graphique à l'écran
        plt.show()

    except Exception as e:
        print(f"❌ Erreur du cartographe : {e}")

if __name__ == "__main__":
    tracer_carte_magique()