# Dictionnaire de données - PetData Steward

| Champ | Description | Type | Règle métier / Qualité | Sensibilité | Commentaire |
|-------|-------------|------|-------------------------|-------------|-------------|
| id_animal | Identifiant unique de l’animal | INT | Unique, non nul | Faible | Clé primaire logique |
| nom | Nom de l’animal | VARCHAR(100) | Non nul (sinon 'Non renseigné') | Faible | Normalisé en Title Case |
| espece | Espèce de l’animal (Chien/Chat/Furet) | ENUM | Doit appartenir au référentiel espèces | Faible | Contrôle dans ETL |
| race | Race détaillée | VARCHAR(100) | Facultatif | Faible | Peut être 'Inconnue' |
| sexe | Sexe de l’animal | ENUM (M/F) | Valeurs X/vide -> A corriger | Faible | Contrôle qualité |
| date_naissance | Date de naissance | DATE | Format ISO, pas future | Faible | Dates invalides -> NaT |
| proprietaire_id | Identifiant du propriétaire | INT | Non nul | Élevée | Donnée perso indirecte |
| proprietaire_nom | Nom du propriétaire | VARCHAR(120) | Peut être vide mais déconseillé | Très élevée | Sujet RGPD |
| code_postal | Code postal du propriétaire | CHAR(5) | 5 chiffres | Élevée | Normalisé dans ETL |
| date_enregistrement | Date d’enregistrement de l’animal | DATE | Format AAAA-MM-JJ | Faible | Métadonnée |
| statut_qualite | Statut calculé (OK / A corriger / Invalide) | ENUM | Généré automatiquement | Faible | Sert au pilotage |
