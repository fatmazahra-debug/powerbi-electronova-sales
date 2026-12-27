
import sqlite3, pandas as pd
con = sqlite3.connect("electronova.db")
q = """
SELECT v.produit,
       SUM((v.prix_unitaire - p.cout_unitaire) * v.quantite) AS benefice
FROM ventes v
JOIN produits p ON p.produit = v.produit
GROUP BY v.produit
ORDER BY benefice DESC;
"""
print(pd.read_sql(q, con))
