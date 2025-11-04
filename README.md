# PetData Stewardship Project

Projet de démonstration pour un poste de Data Steward (données animales).

## Contenu
- data/animals_raw.csv : données brutes (50 lignes) avec erreurs
- scripts/audit_animals.py : audit qualité
- scripts/clean_animals_auto.py : nettoyage basique
- scripts/kpi_to_excel.py : génération d'un Excel de KPI
- scripts/etl_animals.py : flux ETL complet (import -> contrôle -> nettoyage -> export + PDF)
- data_dictionary.md : dictionnaire de données
- reports/ : les rapports générés
- presentation/ : à compléter pour l'entretien

## Exécution
```bash
python scripts/etl_animals.py
```
Cela génère :
- data/animals_clean.csv
- reports/data_quality_report.xlsx
- reports/data_quality_report.pdf
