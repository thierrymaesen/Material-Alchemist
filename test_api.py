# test_api.py
from mp_api.client import MPRester
import os

# REMPLACEZ PAR VOTRE CLÉ MATERIALS PROJECT 
API_KEY = "VOTRE CLÉ"

def fetch_material_data(formula: str):
    print(f"🔬 Recherche du matériau '{formula}' dans The Materials Project...")
    
    try:
        # Ouverture de la connexion
        with MPRester(API_KEY) as mpr:
            docs = mpr.materials.summary.search(
                formula=formula, 
                fields=["material_id", "formula_pretty", "symmetry", "density"]
            )
            
            if not docs:
                print("❌ Aucun matériau trouvé.")
                return
            
            # On prend le premier résultat
            best_match = docs[0]
            
            print("\n✅ MATÉRIAU TROUVÉ !")
            print("-" * 30)
            print(f"ID Base de données : {best_match.material_id}")
            print(f"Formule Officielle : {best_match.formula_pretty}")
            print(f"Système Cristallin : {best_match.symmetry.crystal_system}")
            print(f"Densité : {round(best_match.density, 2)} g/cm³")
            print("-" * 30)

    except Exception as e:
        print(f"❌ Erreur de connexion : {e}")

if __name__ == "__main__":
    fetch_material_data("NaCl")