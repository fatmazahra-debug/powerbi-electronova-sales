# ElectroNova : analyse des ventes avec Power BI

Projet en cours (In progress).

## Objectif
Identifier quels produits et quelles villes génèrent le plus de bénéfices
pour un magasin d'électronique en France.

## Données
Données fictives créées pour l'entraînement (fichier `projet_electronova_donnees.xlsx`).
Feuilles : Ventes (brutes), Produits, Villes.

## Nettoyage (Power Query)
- Suppression des lignes d'en-tête et promotion des en-têtes
- Remplissage des villes manquantes (Remplir vers le bas)
- Conversion des prix en nombres (suppression du symbole €)
- Harmonisation des noms de produits (espaces et casse)
- Suppression des doublons sur le numéro de commande
- Suppression des quantités vides et des colonnes inutiles

## Modèle de données
Schéma en étoile : Ventes (table de faits) reliée à Produits et Villes (relations plusieurs à un).

## Mesures DAX
| Mesure | Rôle |
|---|---|
| Revenu | Chiffre d'affaires : prix × quantité (SUMX) |
| Coût total | Coût des produits vendus (SUMX + RELATED) |
| Bénéfice | Revenu - Coût total |
| Marge % | Bénéfice / Revenu (DIVIDE) |
| Bénéfice Smartphone | Bénéfice filtré sur un produit (CALCULATE) |
| Part du bénéfice % | Part de chaque produit dans le total (ALL) |
| Bénéfice mois précédent | Comparaison avec le mois d'avant (DATEADD) |
| Croissance % | Évolution mensuelle du bénéfice |
| Bénéfice cumulé | Cumul depuis le début de l'année (TOTALYTD) |

## Aperçu du tableau de bord
![Dashboard](dashboard_v2.png)

## Analyse SQL & Python
Extraction des données via **SQLite** (CTEs, Window Functions `LAG`) et visualisation avec **Python (Pandas & Matplotlib)** :

![Analyse Python](analyse_python.png)


## Premiers résultats
- Produit le plus rentable : Ordinateur Portable
- Meilleur mois : février
- Meilleure ville : Dijon

## Étapes
- [x] Nettoyage des données (Power Query)
- [x] Modélisation
- [x] Mesures DAX
- [x] Design du rapport et recommandations
- [x] Source SQL (SQLite & requêtes analytiques)
- [x] Analyse Python (Pandas & Matplotlib)
- [x] Publication


