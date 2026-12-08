#!/bin/bash
# 1. Créez un dépôt PUBLIC vide sur github.com (ex. ibm-data-science-capstone)
# 2. Remplacez l'URL ci-dessous puis lancez : bash publier_sur_github.sh
git init
git add .
git commit -m "Projet final IBM Data Science - Falcon 9"
git branch -M main
git remote add origin https://github.com/VOTRE-NOM/ibm-data-science-capstone.git
git push -u origin main
