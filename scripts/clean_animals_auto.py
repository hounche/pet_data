import pandas as pd

df = pd.read_csv("data/animals_raw.csv")

df["nom"] = df["nom"].fillna("Non renseigné").str.strip().str.title()
df["espece"] = df["espece"].str.strip().str.lower().replace({
    "chien": "Chien", "chat": "Chat", "furet": "Furet"
})

df["code_postal"] = df["code_postal"].astype(str).str.extract(r"(\d{5})")
df["code_postal"] = df["code_postal"].fillna("00000")

df = df.drop_duplicates(subset=["nom", "proprietaire_id"], keep="first")

df["date_naissance"] = pd.to_datetime(df["date_naissance"], errors="coerce")
df["date_enregistrement"] = pd.to_datetime(df["date_enregistrement"], errors="coerce")

df["race"] = df["race"].fillna("Inconnue")

df.to_csv("data/animals_clean.csv", index=False)
print("✅ Nettoyage terminé. Fichier sauvegardé sous data/animals_clean.csv")
