from mp_api.client import MPRester

# REMPLACEZ PAR VOTRE CLÉ !
API_KEY = "VOTRE CLÉ"

def analyze_material(formula: str):
    print(f"🔮 L'Alchimiste analyse : {formula}...")
    
    try:
        with MPRester(API_KEY) as mpr:
            # On demande plus de champs (magnétisme, électricité, énergie, structure 3D)
            docs = mpr.materials.summary.search(
                formula=formula, 
                fields=["material_id", "formula_pretty", "symmetry", "density", 
                        "energy_above_hull", "band_gap", "is_magnetic", "structure"]
            )
            
            if not docs:
                print("❌ Aucun matériau trouvé. L'alchimie a échoué.")
                return
            
            # 1. Trier pour trouver la forme la plus STABLE
            # (L'énergie 'above hull' la plus proche de 0 est la plus stable dans la nature)
            docs_stables = sorted(docs, key=lambda x: x.energy_above_hull)
            best = docs_stables[0]
            
            print("\n✨ MATÉRIAU NATUREL LE PLUS STABLE TROUVÉ !")
            print("=" * 50)
            print(f"🆔 Carte d'identité : {best.material_id}")
            print(f"🧪 Formule : {best.formula_pretty}")
            print(f"💎 Cristal : {best.symmetry.crystal_system} (Densité: {round(best.density, 2)} g/cm³)")
            
            # 2. Analyse des super-pouvoirs (Propriétés physiques)
            print("-" * 50)
            print("⚡ POUVOIRS PHYSIQUES :")
            
            # Le Band Gap indique si les électrons peuvent circuler librement
            if best.band_gap > 0:
                print(f"🔌 Électricité : Isolant ou Semi-conducteur (Band gap: {round(best.band_gap, 2)} eV)")
            else:
                print("🔌 Électricité : Conducteur (C'est un métal !)")
                
            # Le magnétisme
            if best.is_magnetic:
                print("🧲 Magnétisme : Il est magnétique !")
            else:
                print("🧲 Magnétisme : Non magnétique.")
                
            # 3. Création de la structure 3D (Fichier CIF)
            print("-" * 50)
            filename = f"structure_{best.formula_pretty}.cif"
            best.structure.to(filename=filename, fmt="cif")
            print(f"💾 Succès : Le plan 3D a été sauvegardé sous le nom '{filename}'")
            print("   (Astuce: Ce fichier peut être ouvert avec un logiciel de chimie 3D)")
            print("=" * 50)

    except Exception as e:
        print(f"❌ Erreur lors de l'incantation : {e}")

if __name__ == "__main__":
    # Changez l'élément ici pour vous amuser ! 
    # Essayez "Fe" (Fer), "Si" (Silicium), "Au" (Or), ou "TiO2" (Titane)
    analyze_material("NaCl")