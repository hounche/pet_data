import pandas as pd
from datetime import datetime
from openpyxl import Workbook
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os

RAW_PATH = "data/animals_raw.csv"
CLEAN_PATH = "data/animals_clean.csv"
XLSX_PATH = "reports/data_quality_report.xlsx"
PDF_PATH = "reports/data_quality_report.pdf"

df = pd.read_csv(RAW_PATH)

df["nom"] = df["nom"].fillna("Non renseigné").str.strip().str.title()
df["espece"] = df["espece"].str.strip().str.lower()
valid_species = {"chien": "Chien", "chat": "Chat", "furet": "Furet"}
df["espece_clean"] = df["espece"].map(valid_species)
df["espece_clean"] = df["espece_clean"].fillna("INVALIDE")

df["code_postal"] = df["code_postal"].astype(str).str.extract(r"(\d{5})")
df["code_postal"] = df["code_postal"].fillna("00000")

df["date_naissance"] = pd.to_datetime(df["date_naissance"], errors="coerce")
df["date_enregistrement"] = pd.to_datetime(df["date_enregistrement"], errors="coerce")

is_dup = df.duplicated(subset=["nom", "proprietaire_id"], keep="first")

rgpd_columns = ["proprietaire_id", "proprietaire_nom", "code_postal"]
rgpd_issues = []
for col in rgpd_columns:
    if col not in df.columns:
        rgpd_issues.append(f"Colonne manquante : {col}")
    else:
        empty_rate = df[col].isna().mean()
        if empty_rate > 0.1:
            rgpd_issues.append(f"{col} : {round(empty_rate*100,2)}% de valeurs manquantes")

def compute_quality_status(row):
    problems = []
    if row["espece_clean"] == "INVALIDE":
        problems.append("Espèce invalide")
    if pd.isna(row["date_naissance"]):
        problems.append("Date naissance manquante")
    if row["code_postal"] == "00000":
        problems.append("Code postal invalide")
    if pd.isna(row["proprietaire_id"]):
        problems.append("Propriétaire manquant")
    if len(problems) == 0:
        return "OK"
    elif len(problems) <= 2:
        return "A corriger"
    else:
        return "Invalide"

df["statut_qualite"] = df.apply(compute_quality_status, axis=1)

df_clean = df[~is_dup].copy()
df_clean["espece"] = df_clean["espece_clean"]
df_clean = df_clean.drop(columns=["espece_clean"])

os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)
df_clean.to_csv(CLEAN_PATH, index=False)

total = len(df)
duplicates = int(is_dup.sum())
invalid_species_count = (df["espece_clean"] == "INVALIDE").sum()
invalid_postal = (df["code_postal"] == "00000").sum()
missing_birth = df["date_naissance"].isna().sum()
status_counts = df["statut_qualite"].value_counts().to_dict()

wb = Workbook()
ws = wb.active
ws.title = "KPI Data Quality"
ws.append(["Indicateur", "Valeur"])
ws.append(["Total enregistrements (brut)", total])
ws.append(["Doublons métier", duplicates])
ws.append(["Espèces invalides", invalid_species_count])
ws.append(["Codes postaux invalides", invalid_postal])
ws.append(["Dates de naissance manquantes", missing_birth])
ws.append(["Statut OK", status_counts.get("OK", 0)])
ws.append(["Statut A corriger", status_counts.get("A corriger", 0)])
ws.append(["Statut Invalide", status_counts.get("Invalide", 0)])

ws2 = wb.create_sheet("RGPD")
ws2.append(["Vérification RGPD"])
if rgpd_issues:
    for issue in rgpd_issues:
        ws2.append([issue])
else:
    ws2.append(["Aucune anomalie RGPD détectée"])

wb.save(XLSX_PATH)

c = canvas.Canvas(PDF_PATH, pagesize=A4)
width, height = A4
y = height - 50
c.setFont("Helvetica-Bold", 14)
c.drawString(40, y, "Rapport Qualité des Données - Animaux")
y -= 30
c.setFont("Helvetica", 10)
c.drawString(40, y, f"Généré le : {datetime.now().strftime('%Y-%m-%d %H:%M')}")
y -= 40

c.setFont("Helvetica-Bold", 12)
c.drawString(40, y, "Indicateurs principaux :")
y -= 20
c.setFont("Helvetica", 10)
c.drawString(50, y, f"- Total enregistrements : {total}")
y -= 15
c.drawString(50, y, f"- Doublons métier : {duplicates}")
y -= 15
c.drawString(50, y, f"- Espèces invalides : {invalid_species_count}")
y -= 15
c.drawString(50, y, f"- Codes postaux invalides : {invalid_postal}")
y -= 15
c.drawString(50, y, f"- Dates naissance manquantes : {missing_birth}")
y -= 25

c.setFont("Helvetica-Bold", 12)
c.drawString(40, y, "Répartition par statut qualité :")
y -= 20
c.setFont("Helvetica", 10)
for k, v in status_counts.items():
    c.drawString(50, y, f"- {k} : {v}")
    y -= 15

y -= 15
c.setFont("Helvetica-Bold", 12)
c.drawString(40, y, "Contrôles RGPD :")
y -= 20
c.setFont("Helvetica", 10)
if rgpd_issues:
    for issue in rgpd_issues:
        c.drawString(50, y, f"- {issue}")
        y -= 15
else:
    c.drawString(50, y, "- OK : pas d'anomalies RGPD détectées")

c.showPage()
c.save()

print("✅ ETL terminé.")
print(f"→ Données nettoyées : {CLEAN_PATH}")
print(f"→ KPI Excel : {XLSX_PATH}")
print(f"→ Rapport PDF : {PDF_PATH}")
