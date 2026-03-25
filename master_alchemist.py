from mp_api.client import MPRester
import pandas as pd
import os

# REMPLACEZ PAR VOTRE CLÉ MATERIALS PROJECT 
API_KEY = "FUzvpxfxMMyhS9uBuYrflhvihilRqrHC"

def ultimate_hunter():
    print("🌍 L'Alchimiste déploie son filet sur la base de données...")
    print("🔍 Cible : Matériaux contenant Fer (Fe) et Oxygène (O), magnétiques ET stables.")
    
    try:
        with MPRester(API_KEY) as mpr:
            # 1. LA TRAQUE (Sans le filtre magnétique capricieux de l'API)
            print("📡 Téléchargement des candidats potentiels...")
            docs = mpr.materials.summary.search(
                elements=["Fe", "O"],           
                is_stable=True,                 
                fields=["material_id", "formula_pretty", "symmetry", "ordering",
                        "density", "band_gap", "formation_energy_per_atom", "structure", "is_magnetic"]
            )
            
            # 2. LE FILTRAGE MAISON (On garde que les magnétiques)
            docs_magnetiques = [doc for doc in docs if doc.is_magnetic]
            
            if not docs_magnetiques:
                print("❌ Aucun matériau trouvé pour ces critères extrêmes.")
                return
                
            print(f"\n🎯 BINGO ! {len(docs_magnetiques)} matériaux extraordinaires trouvés !")
            
            # 3. L'USINE À DONNÉES
            print("🏭 Extraction et compilation des données en cours...")
            donnees = []
            
            dossier_3d = "Plans_3D_Magiques"
            if not os.path.exists(dossier_3d):
                os.makedirs(dossier_3d)

            for i, doc in enumerate(docs_magnetiques):
                # On ajoute le volume (que vous avez demandé !)
                volume = doc.structure.volume
                
                donnees.append({
                    "ID": doc.material_id,
                    "Formule": doc.formula_pretty,
                    "Cristal": str(doc.symmetry.crystal_system),
                    "Densité (g/cm3)": round(doc.density, 2),
                    "Volume (Å3)": round(volume, 2),
                    "Band Gap (eV)": round(doc.band_gap, 2),
                    "Énergie (eV/atome)": round(doc.formation_energy_per_atom, 2),
                    "Conducteur ?": "Oui (Métal)" if doc.band_gap == 0 else "Non (Isolant)"
                })
                
                # 4. LE FORGERON 3D
                if i < 3:
                    filename = f"{dossier_3d}/structure_{doc.formula_pretty}_{doc.material_id}.cif"
                    doc.structure.to(filename=filename, fmt="cif")

            # 5. CRÉATION DU FICHIER
            df = pd.DataFrame(donnees)
            df = df.sort_values(by="Densité (g/cm3)", ascending=False)
            
            df.to_csv("arsenal_alchimique.csv", index=False, sep=";", encoding="utf-8-sig")
            
            print(f"\n📊 Fichier 'arsenal_alchimique.csv' généré avec succès ! (Séparateur: Point-virgule)")
            print(f"🧊 Les 3 meilleurs plans 3D ont été sauvegardés dans '{dossier_3d}/'.")
            print("=" * 70)
            print("🏆 APERÇU DES 5 MATÉRIAUX LES PLUS DENSES :")
            print(df.head(5).to_string(index=False))
            print("=" * 70)

    except Exception as e:
        print(f"❌ Erreur lors de l'incantation suprême : {e}")

if __name__ == "__main__":
    ultimate_hunter()