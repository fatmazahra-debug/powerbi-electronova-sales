import sqlite3, pandas as pd

con = sqlite3.connect("electronova.db")

q = """
WITH benefice_mensuel AS (
    SELECT strftime('%Y-%m', v.date) AS mois,
           SUM((v.prix_unitaire - p.cout_unitaire) * v.quantite) AS benefice
    FROM ventes v
    JOIN produits p ON p.produit = v.produit
    GROUP BY mois
)
SELECT mois,
       benefice,
       LAG(benefice) OVER (ORDER BY mois) AS benefice_mois_prec,
       ROUND((benefice - LAG(benefice) OVER (ORDER BY mois)) * 100.0 / LAG(benefice) OVER (ORDER BY mois), 2) AS croissance_pct
FROM benefice_mensuel
ORDER BY mois;
"""

print(pd.read_sql(q, con))
