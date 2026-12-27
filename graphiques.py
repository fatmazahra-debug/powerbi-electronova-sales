import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

con = sqlite3.connect("electronova.db")

# 1. جلب بيانات الأرباح حسب المنتج
df_prod = pd.read_sql("""
SELECT v.produit, SUM((v.prix_unitaire - p.cout_unitaire) * v.quantite) AS benefice
FROM ventes v JOIN produits p ON p.produit = v.produit
GROUP BY v.produit ORDER BY benefice ASC;
""", con)

# 2. جلب بيانات الأرباح الشهرية
df_mois = pd.read_sql("""
SELECT strftime('%Y-%m', v.date) AS mois,
       SUM((v.prix_unitaire - p.cout_unitaire) * v.quantite) AS benefice
FROM ventes v JOIN produits p ON p.produit = v.produit
GROUP BY mois ORDER BY mois;
""", con)

# إنشاء لوحة رسم مزدوجة احترافية
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# الرسم الأول: الأرباح حسب المنتج
ax1.barh(df_prod['produit'], df_prod['benefice'], color='#2E7D32')
ax1.set_title('Bénéfice par Produit (€)', fontsize=12, fontweight='bold')
ax1.set_xlabel('Bénéfice (€)')

# الرسم الثاني: تطور الأرباح عبر الأشهر
ax2.plot(df_mois['mois'], df_mois['benefice'], marker='o', color='#1B5E20', linewidth=2)
ax2.set_title('Évolution Mensuelle du Bénéfice (€)', fontsize=12, fontweight='bold')
ax2.tick_params(axis='x', rotation=45)
ax2.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('analyse_python.png', dpi=300)
print("تم حفظ الصورة بنجاح: analyse_python.png")
