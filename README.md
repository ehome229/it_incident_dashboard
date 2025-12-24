# Analyse et visualisation des incidents IT – Dashboard Power BI

## Description
Ce projet a pour objectif de nettoyer, analyser et visualiser les données d’incidents IT afin de fournir des indicateurs clairs pour le suivi des performances des services informatiques. Il inclut un pipeline complet : données brutes → nettoyage → analyse → dashboard interactif.

## Objectifs
- Nettoyer et préparer les données d’incidents IT pour l’analyse  
- Traduire et normaliser les données pour un public francophone  
- Explorer les données et identifier les tendances  
- Créer un dashboard Power BI interactif pour les KPI et analyses  
- Préparer éventuellement les données pour un modèle prédictif (optionnel)

## Structure du projet

data0/
│
├── data/
│ ├── raw/ # Données brutes (it_incidents.csv)
│ └── cleaned/ # Données nettoyées (it_incidents_cleaned.csv)
│
├── notebooks/
│ ├── 01_exploration.ipynb
│ ├── 02_cleaning.ipynb
│ ├── 03_analysis.ipynb
│ └── 04_prediction.ipynb (optionnel)
│
├── dashboard/
│ └── it_incidents_dashboard.pbix
│
├── README.md
└── requirements.txt

## Nettoyage et préparation des données
- Suppression des doublons  
- Gestion des valeurs manquantes :  
  - Service, type d’incident, sévérité → valeurs par défaut  
  - Nombre d’utilisateurs impactés → 0  
  - Temps de résolution → médiane  
- Traduction des colonnes et valeurs en français :  
  - `severity` → `severite` (Faible, Moyenne, Élevée, Critique)  
  - `incident_type` → `type_incident`  
  - `service` → `service` (Support IT, Réseau, Sécurité, etc.)  
- Sauvegarde dans `data/cleaned/it_incidents_cleaned.csv`

## Analyse exploratoire
- Distribution des incidents par sévérité, service et type  
- Temps moyen de résolution par sévérité et par service  
- Détection de valeurs aberrantes et anomalies  
- Visualisation avec Python (Pandas + Matplotlib/Seaborn)

## Dashboard Power BI

### KPI principaux
- Total des incidents  
- Incidents critiques  
- Durée moyenne de résolution  

### Graphiques et analyses
- Incidents par service et type (barres empilées)  
- Répartition des incidents par sévérité (diagramme circulaire)  
- Analyse temporelle des incidents par mois (graphique en ligne)  
- Temps moyen de résolution par service (barres verticales)  

### Filtres interactifs
- Service  
- Type d’incident  
- Sévérité  
- Mois / date  

## Compétences et technologies utilisées
- Python : Pandas, NumPy, Matplotlib, Seaborn  
- Power BI : Dashboard interactif, KPI, visualisation de données  
- Nettoyage de données : gestion des doublons, valeurs manquantes, traduction et renommage  
- Analyse exploratoire : regroupements, moyennes, distribution  
- Préparation pour ML (optionnel) : encodage des colonnes catégorielles  

## Résultats attendus
- Fichier `it_incidents_cleaned.csv` prêt à l’analyse  
- Dashboard Power BI interactif et visuel  
- Possibilité de suivi rapide des incidents critiques et des performances des services  
- Documentation complète pour présentation en entretien ou portfolio

## Instructions pour reproduire
1. Cloner le projet  
2. Installer les dépendances Python :

```bash
pip install -r requirements.txt
