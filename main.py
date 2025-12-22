import recherche
import operations
import interface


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
entrepot["A1"].append({"nom": "Palette", "quantite": 12})  #ajouts gracieusetee de charles
entrepot["A1"].append({"nom": "Vis", "quantite": 50})
entrepot["A1"].append({"nom": "Clou", "quantite": 120})
entrepot["A1"].append({"nom": "Boulon", "quantite": 75})
entrepot["A1"].append({"nom": "Écrou", "quantite": 200})
entrepot["A1"].append({"nom": "Rondelle", "quantite": 180})
 
entrepot["A2"].append({"nom": "Tournevis", "quantite": 15})
entrepot["A2"].append({"nom": "Marteau", "quantite": 8})
entrepot["A2"].append({"nom": "Scie", "quantite": 12})
 
entrepot["B1"].append({"nom": "Perceuse", "quantite": 5})
entrepot["B1"].append({"nom": "Clé anglaise", "quantite": 20})

while True:
    print(interface.choix)
    choix = input("Votre choix : ").upper()
    if choix == "1": 
        operations.afficher_entrepot(entrepot)
    elif choix == "2":
        operations.ajouter_objet(entrepot, lettres, nb_rangees, nb_sections)
    elif choix == "3":
        operations.retirer_objet(entrepot, lettres, nb_rangees, nb_sections)
    elif choix == "4":
        operations.deplacer_objet (entrepot, lettres, nb_rangees, nb_sections)


    elif choix == "5": 
        input_recherche = input(" Entrez l'objet à rechercher : ")
        recherche.recherche_article(entrepot, input_recherche)
    elif choix == "6":
        input_recherche = input(" Entrez la section à rechercher : ")
        recherche.recherche_articles_dans_section(entrepot, input_recherche)
    elif choix == "7":
        recherche.recherche_sections_vides(entrepot)
    elif choix == "8":
        recherche.recherche_sections_nonVides(entrepot)    
    elif choix == "Q":
        print("Au revoir")
        break
    else:
        print("Choix introuvable")