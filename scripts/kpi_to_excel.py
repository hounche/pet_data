import pandas as pd
from openpyxl import Workbook
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv("data/animals_clean.csv")
total = len(df)
duplicates = df.duplicated(subset=["nom", "proprietaire_id"]).sum()
invalid_species = df[~df["espece"].isin(["Chien", "Chat", "Furet"])].shape[0]
missing = df.isna().sum().sum()

wb = Workbook()
ws = wb.active
ws.title = "KPI Data Quality"
ws.append(["Indicateur", "Valeur"])
ws.append(["Total enregistrements", total])
ws.append(["Doublons", duplicates])
ws.append(["Espèces invalides", invalid_species])
ws.append(["Valeurs manquantes (toutes colonnes)", missing])

wb.save("reports/data_quality_report.xlsx")
print("📈 Rapport Excel généré : reports/data_quality_report.xlsx")
