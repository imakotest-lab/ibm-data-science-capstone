# Prédire la réussite de l'atterrissage du premier étage de Falcon 9

Projet de fin d'études - IBM Data Science Professional Certificate.

**Question** : à partir des caractéristiques d'un lancement (charge utile, orbite, site, booster, historique), peut-on prédire si le premier étage de Falcon 9 atterrira avec succès ?

## Contenu du dépôt
| Dossier / fichier | Description |
|---|---|
| `notebooks/01_collecte_api.ipynb` | Collecte via l'API REST SpaceX |
| `notebooks/02_web_scraping.ipynb` | Web scraping Wikipédia (BeautifulSoup) |
| `notebooks/03_data_wrangling.ipynb` | Nettoyage et création de la variable `Class` |
| `notebooks/04_eda_sql.ipynb` | EDA avec SQL (10 requêtes) |
| `notebooks/05_eda_visualisation.ipynb` | EDA avec seaborn / matplotlib |
| `notebooks/06_folium_carte.ipynb` | Carte interactive Folium |
| `notebooks/07_classification.ipynb` | Modèles prédictifs (LR, SVM, arbre, KNN) |
| `dashboard/spacex_dash_app.py` | Tableau de bord Plotly Dash |
| `presentation/Presentation_Finale_Falcon9.pdf` | Présentation finale |

## Installation
```
pip install -r requirements.txt
python dashboard/spacex_dash_app.py
```

## Sources
API SpaceX (api.spacexdata.com), Wikipédia (liste des lancements Falcon 9).
