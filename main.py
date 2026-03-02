from fonctions.utils import charger_ressources, effectuer_recherche

def lancer_projet():
    # 1. On charge tout
    model, X_transformed, df = charger_ressources()

    # 2. On définit l'article à tester (index 50 ou autre)
    idx_test = 50 

    # 3. On appelle la fonction de recherche située dans utils.py
    effectuer_recherche(idx_test, model, X_transformed, df)

if __name__ == "__main__":
    lancer_projet()