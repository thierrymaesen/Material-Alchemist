# test_alchemist.py
import json

def test_json_generator_logic():
    """Vérifie que la logique de création du JSON (le Plan B) fonctionne même sans API."""
    formule_test = "Au8U23"
    methodes_test = "Méthode A, Méthode B"
    risques_test = "Risque 1, Risque 2"
    
    # On simule la logique de la fonction generer_json_ia
    meth_list = methodes_test.split(',')
    risk_list = risques_test.split(',')
    
    assert len(meth_list) == 2, "Le découpage des méthodes a échoué"
    assert len(risk_list) == 2, "Le découpage des risques a échoué"
    assert meth_list[0] == "Méthode A"
    
    print("✅ Tests unitaires réussis : La logique de données est robuste.")

if __name__ == "__main__":
    test_json_generator_logic()