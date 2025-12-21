import main
# affiche la section et quantite de l<article entree
def recherche_article(entrepot, article):
    trouver = False
    for section, objects in entrepot.items():
        for objet in objects:
            if objet['nom'].lower() == article.lower():
                print(f"\nLe produit [{article}] se trouve dans la section: {section} - quantité: {objet["quantite"]}")
                trouver = True
    if not trouver:
        print(f"\nLe produit: {article} n'a pas été ajouté dans l'entrepot! ")

# affiche tous les articles d<une section entree
def recherche_articles_dans_section(entrepot, section):
    if section.upper() not in entrepot:
        print("\nCe section ne se trouve pas dans l'entrepot! ") 
    for s, objets in entrepot.items():
        if s.lower() == section.lower():
            print(f"\nLes articles dans la section: {section} ")
            for o in objets:
                print(f"  - {o['nom']} ({o['quantite']})")
            

def recherche_sections_vides(entrepot):
    for section, objets in entrepot.items():
        if not objets:
            print(f"  - {section}")
    if objets:
        print("\nTous les section contiennent d'articles! ")

# affiche le contenu des sections qui ont d<articles
def recherche_sections_nonVides(entrepot):
    sections_occupees = False
    for section, objets in entrepot.items():
        if objets:
            sections_occupees = True
            print(f"\nSection: {section}")
            for o in objets:
                print(f"  - {o['nom']} ({o['quantite']})")
    if not sections_occupees:
        print("\nTous les sections sont vides! ")

# affiche les articles qui ont une quantite dans un sertain intervale specifique
# doit afficher les choix dans le main ou interface
# entre 1 et 5
# entre 5 et 15
# entre 15 et 30
# entre 30 et 49
# plus que 50
def recherche_par_quantite(entrepot, choix):
    trouver = False
    for section, objets in entrepot.items():
        for o in objets:
            match choix:
                case 1:
                    if 0 <= o["quantite"] <= 5:
                        print(f"Section: {section} - article: {o["nom"]} ({o["quantite"]})")
                        trouver = True
                case 2:
                    if 5 <= o["quantite"] <= 15:
                        print(f"Section: {section} - article: {o["nom"]} ({o["quantite"]})")
                        trouver = True
                case 3:
                    if 15 <= o["quantite"] <= 30:
                        print(f"Section: {section} - article: {o["nom"]} ({o["quantite"]})")
                        trouver = True
                case 4:
                    if 30 <= o["quantite"] <= 49:
                        print(f"Section: {section} - article: {o["nom"]} ({o["quantite"]})")
                        trouver = True
                case 5:
                    if o["quantite"] >= 50:
                        print(f"Section: {section} - article: {o["nom"]} ({o["quantite"]})")
                        trouver = True
    if not trouver:
        print("Choix invalide ! ")


# tests
# main.entrepot["A1"].append({"nom": "vv", "quantite": 50})
# main.entrepot["C1"].append({"nom": "nn", "quantite": 14})
# main.entrepot["B2"].append({"nom": "Carton", "quantite": 40})

# recherche_article(main.entrepot, "carton")
# recherche_articles_dans_section(main.entrepot, "c1")
# recherche_sections_vides(main.entrepot)
# recherche_sections_nonVides(main.entrepot)
# recherche_par_quantite(main.entrepot, 2)
