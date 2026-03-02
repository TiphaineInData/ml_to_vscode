import joblib
import pandas as pd

def charger_ressources():
    """Charge les fichiers nécessaires au moteur de recherche."""
    model = joblib.load('models/mon_modele.joblib')
    X_transformed = joblib.load('models/data_prete.joblib')
    df = pd.read_csv('data/df.csv')
    return model, X_transformed, df

def effectuer_recherche(idx, model, X_transformed, df):
    """Calcule et affiche les articles similaires."""
    # Sécurité : vérifier que l'index existe
    if idx >= len(df):
        print(f"Erreur : L'index {idx} est hors limites (max: {len(df)-1})")
        return

    # Recherche des voisins
    distances, indices = model.kneighbors(X_transformed[idx : idx+1])

    print(f"\nArticle de base (n°{idx}):")
    print(f"-> {df.iloc[idx]['full_text']}")
    print("\n" + "="*30)
    print("ARTICLES LES PLUS PROCHES")
    print("="*30)

    for i in range(1, len(indices[0])):
        voisin_idx = indices[0][i]
        titre = df.iloc[voisin_idx]['full_text']
        print(f"{i}. [Index {voisin_idx}] {titre}")
