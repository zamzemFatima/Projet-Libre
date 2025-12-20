entrepot = {}

nb_rangees = 3
nb_sections = 3
lettres = ["A", "B", "C", "D", "E", "F","G","H","I","J"]

if nb_rangees > len(lettres):
    raise ValueError("Pas assez de lettres pour le nombre de rangées")

for i in range(nb_rangees):
    for num in range(1, nb_sections + 1):
        entrepot[f"{lettres[i]}{num}"] = []


#---------------TEST--------------
entrepot["A1"].append({"nom": "Palette", "quantite": 12})
entrepot["A1"][0]["quantite"] -= 2

for section, objets in entrepot.items():
    print(section)
    for o in objets:
        print(f"  - {o['nom']} ({o['quantite']})")