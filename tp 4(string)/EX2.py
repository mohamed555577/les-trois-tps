rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

print(rapport)

print(len(rapport))

print(rapport.count("ECG"))   # 1

print("Normal" in rapport)   # True

nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(nouveau_rapport)

lignes = rapport.splitlines()
print(lignes)