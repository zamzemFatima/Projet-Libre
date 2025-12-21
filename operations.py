import main
import recherche

##   Version avec objets non terminée ##

# class Article():
#     def __init__(self, nom:str = "Vide", code_article:str = "000") -> None:
#         self.nom = nom
#         self.code_article = code_article

#     def __str__(self) -> str:
#         return f"Emplacement: {self.emplacement} | Article: {self.nom} Code: {self.code_article}"
    
#     def article_vide(self) -> object:
#         article_vide = Article()
#         return article_vide

#     # def ajouter_article(self):
#     #     nom = input("Entrez le nom de l'article a ajouter: ")
#     #     code_article = input("Entrez le code de l'article: ")
##    -----------------------------    ##


def ajouter_objet():
    nom = input("Entrez le nom de l'objet a ajouter: ")
    quantite = ""
    while not quantite.isdigit():
        quantite = input("Entrez la quantitee de l'objet: ")
        if not quantite.isdigit():
            print("Veuillez entrer un chiffre")
    location = ""
    while not location in main.entrepot:
        location = input("Entrez dans quelle location vous voulez ajouter l'objet: ").upper()
        if not location in main.entrepot:
            print(f"Veillez entrer une valeur entre A à {main.lettres[main.nb_rangees-1]} et 1 à {main.nb_sections}")
    main.entrepot[location].append({"nom": nom, "quantite": int(quantite)})


def retirer_objet():
    trouver = False
    section = ""
    while not section in main.entrepot:
        section = input("Dans quelle section l'objet a supprimer se trouve: ").upper()
        if not section in main.entrepot:
            print(f"Veillez entrer une valeur entre A à {main.lettres[main.nb_rangees-1]} et 1 à {main.nb_sections}")
    recherche.recherche_articles_dans_section(main.entrepot , section)
    if len(main.entrepot[section]) > 0:
        objet_a_retirer = input("Quel objet voulez vous retirer de cette section: ")
        for objet in main.entrepot[section]:
            if objet["nom"].lower() == objet_a_retirer.lower():
                main.entrepot[section].remove(objet)
                print(f"{objet_a_retirer} a été retiré de la section {section}")
                trouver = True
        if trouver == False:    
            print(f"{objet_a_retirer} n'existe pas dans la section: {section}")
    else:
        print("Cette section est vide")



def auto_ajouter_objet(section, nom, quantite):
    main.entrepot[section].append({"nom": nom, "quantite": int(quantite)})

def auto_retirer_objet(section, objet):
    for objet in main.entrepot[section]:
        if objet["nom"].lower() == objet.lower():
            main.entrepot[section].remove(objet)



def deplacer_objet():
    section = ""
    while not section in main.entrepot:
        section = input("Entrez quelle section se trouve l'objet a deplacer: ").upper()
        if not section in main.entrepot:
            print(f"Veillez entrer une valeur entre A à {main.lettres[main.nb_rangees-1]} et 1 à {main.nb_sections}")
    recherche.recherche_articles_dans_section(main.entrepot , section)


    objet_a_deplacer = input("Quel objet voulez vous deplacer de cette section: ")

    
    
    
    
    
    section_arrivee = input("Dans quelle section voulez vous envoyer cet objet: ")

    auto_retirer_objet(section, objet_a_deplacer)
    auto_ajouter_objet(section_arrivee, objet, quantite)


    # nom_a_retirer = input("Quel objet voulez vous supprimer: ")
    # trouver = False
    # for section, objects in main.entrepot.items():
    #     for objet in objects:
    #         if objet['nom'].lower() == main.article.lower():
    #             print(f"\nLe produit [{main.article}] se trouve dans la section: {section} - quantité: {objet["quantite"]}")
    #             trouver = True
    # if not trouver:
    #     print(f"\nLe produit: {main.article} n'a pas été ajouté dans l'entrepot! ")    





def deplacer_objet():
    pass

def afficher_entrepot():
    for section, objets in main.entrepot.items():
        print(f"Section: {section}")
        for o in objets:
            print(f"  - Nom: {o['nom']} (Quantitée: {o['quantite']})")




retirer_objet()

# ajouter_objet()
# afficher_entrepot()

#deplacer article
#verifier si la cible du deplacement est vide
#afficher ce qu'il y a dans la cible si elle n'Est pas vide


#supprimer article de la location


