import pandas as pd, sqlite3, os
src = "/mnt/user-data/outputs/projet_electronova_donnees.xlsx"
v = pd.read_excel(src, sheet_name="Ventes", header=3, dtype=str)
v = v.loc[:, ~v.columns.astype(str).str.startswith("Unnamed")]
v.columns = ["numero_commande","date","ville","produit","prix_unitaire","quantite"]
v["ville"] = v["ville"].ffill().str.strip()
v["produit"] = v["produit"].str.strip().str.title()
v["prix_unitaire"] = (v["prix_unitaire"].str.replace("€","",regex=False)
    .str.replace("\u202f","").str.replace("\xa0","").str.replace(" ","").str.replace(",",".").astype(float))
d1 = pd.to_datetime(v["date"], format="%d/%m/%Y", errors="coerce")
d2 = pd.to_datetime(v["date"], format="%Y-%m-%d", errors="coerce")
v["date"] = d1.fillna(d2).dt.strftime("%Y-%m-%d")
v = v.drop_duplicates(subset="numero_commande").dropna(subset=["quantite"])
v["quantite"] = v["quantite"].astype(float).astype(int)
p = pd.read_excel(src, sheet_name="Produits"); p.columns=["produit","categorie","cout_unitaire"]
p["produit"] = p["produit"].str.strip().str.title()
vl = pd.read_excel(src, sheet_name="Villes"); vl.columns=["ville","departement","num_departement","region"]
vl["num_departement"] = vl["num_departement"].astype(str)
out = "/mnt/user-data/outputs/electronova.db"
if os.path.exists(out): os.remove(out)
con = sqlite3.connect(out)
v.to_sql("ventes",con,index=False); p.to_sql("produits",con,index=False); vl.to_sql("villes",con,index=False)
print(len(v), v.isna().sum().to_dict())
print(pd.read_sql("select sum(v.prix_unitaire*v.quantite - p.cout_unitaire*v.quantite) benefice, sum(v.prix_unitaire*v.quantite) revenu from ventes v join produits p using(produit)",con))
con.close()
