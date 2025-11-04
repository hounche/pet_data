import pandas as pd

df = pd.read_csv("data/animals_raw.csv")

total = len(df)
missing_values = df.isna().sum()
duplicates = df.duplicated(subset=["nom", "proprietaire_id"]).sum()
invalid_postal = df[~df["code_postal"].astype(str).str.match(r"^\d{5}$")].shape[0]
invalid_species = df[~df["espece"].str.lower().isin(["chien", "chat", "furet"])].shape[0]

kpi = {
    "Taux de doublons": f"{round(duplicates / total * 100, 2)}%",
    "Taux de valeurs manquantes": f"{round((missing_values.sum() / (total * len(df.columns))) * 100, 2)}%",
    "Codes postaux invalides": f"{round(invalid_postal / total * 100, 2)}%",
    "Espèces non conformes": f"{round(invalid_species / total * 100, 2)}%"
}

print("\n📊 KPI de qualité des données :")
for k, v in kpi.items():
    print(f" - {k}: {v}")

print("\n🧩 Valeurs manquantes par colonne :")
print(missing_values)
