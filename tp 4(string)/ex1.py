idantifiant=" p001-2026 "
print(idantifiant)
idantifiant=idantifiant.strip()
print(idantifiant)
idantifiant=idantifiant.upper()
print(idantifiant)
idantifiant=idantifiant.replace("-","_")
print(idantifiant)
ahmad=idantifiant.startswith("P001")
print(ahmad)
ali= "2026" in idantifiant
print(ali)