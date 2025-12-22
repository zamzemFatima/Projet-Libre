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

def ajouter_objet(entrepot, lettres, nb_rangees, nb_sections): #ne prend aucune valeur le temps que l'interface appele la fonction avec des valeurs
    nom = input("Entrez le nom de l'objet a ajouter: ") 
    quantite = ""
    while not quantite.isdigit():
        quantite = input("Entrez la quantitee de l'objet: ")
        if not quantite.isdigit():
            print("Veuillez entrer un chiffre")
    location = ""
    while not location in entrepot:
        location = input("Entrez dans quelle location vous voulez ajouter l'objet: ").upper()
        if not location in entrepot:
            print(f"Veillez entrer une valeur entre A à {lettres[nb_rangees-1]} et 1 à {nb_sections}")
    for index, objet in enumerate(entrepot[location]):
        if objet["nom"].lower() == nom.lower():
            objet["quantite"] += int(quantite)
            break
        else:
            entrepot[location].append({"nom": nom, "quantite": int(quantite)})


def silent_ajouter_objet(entrepot, section, nom, quantite): #fonction jumelle a ajouter_objet sans la logique de vereification et les prompts
    entrepot[section].append({"nom": nom, "quantite": int(quantite)})


def retirer_objet(entrepot, lettres, nb_rangees, nb_sections):  #ne prend aucune valeur le temps que l'interface appele la fonction avec des valeurs #ajouter quantitee a supprimer
    trouver = False
    section = ""
    while not section in entrepot:
        section = input("Dans quelle section l'objet a supprimer se trouve?: ").upper()
        if not section in entrepot:
            print(f"Veillez entrer une valeur entre A à {lettres[nb_rangees-1]} et 1 à {nb_sections}")
    recherche.recherche_articles_dans_section(entrepot , section)
    if len(entrepot[section]) > 0:
        objet_a_retirer = input("Quel objet voulez vous retirer de cette section?: ")
        for objet in entrepot[section]:
            if objet["nom"].lower() == objet_a_retirer.lower():
                quantite_a_retirer = ""
                while True:
                    quantite_a_retirer = input("Quelle quantite voulez vous retirer?: ")
                    if not quantite_a_retirer.isdigit():
                        print("Veuillez entrer un nombre positif")
                    else:
                        quantite_a_retirer = int(quantite_a_retirer)
                        break
                if objet["quantite"] < quantite_a_retirer:  #verifie la quantitee disponible
                    print("Quantitée insuffisante dans la section")
                    return
                else:
                    objet["quantite"] -= quantite_a_retirer
                if objet["quantite"] == 0:  #supprime l'objet si la quantitee = 0
                    entrepot[section].remove(objet) 
                print(f"{objet_a_retirer} a été retiré de la section {section}")
                trouver = True
        if trouver == False:    
            print(f"{objet_a_retirer} n'existe pas dans la section: {section}")
    else:
        print("Cette section est vide")


def deplacer_objet(entrepot, lettres, nb_rangees, nb_sections):  #ecrite ainsi en attente qu'elle soit appelée avec des valeurs
    # Demande une section valide (lettre + numéro), adaptée dynamiquement à la taille de l'entrepôt
    section = "" 
    while not section in entrepot:     # boucle jusqu'A ce que l'entrée soit valide que la valeur soit comprise dans les limites de l'Entrepot
        section = input("Entrez quelle section se trouve l'objet a deplacer: ").upper()
        if not section in entrepot:   #
            print(f"Veillez entrer une valeur entre A à {lettres[nb_rangees-1]} et 1 à {nb_sections}") #les valeurs sont evolutives de facon a si l'entrepot change de superficie, le code s'Ajustera automatiquement
    recherche.recherche_articles_dans_section(entrepot , section)  #affichage des articles inclus dans la section pour aider a choisir lequel déplacer
    if len(entrepot[section]) > 0:   #s'assure que la section ne soit pas vide
        objet_a_deplacer = input("Quel objet voulez vous deplacer?: ")
        for index, objet in enumerate(entrepot[section]):  # ajout de enumerate pour capturer l'index pour faciliter les choses plus loin dans le code, 
            if objet["nom"].lower() == objet_a_deplacer.lower():  #compare l'entrée au articles de la section pour voir si il existe
                print(f"Nom: {objet["nom"]} Quantite: {objet["quantite"]}")
                nom_objet_a_deplacer = objet["nom"] #decomposition du dictionnaire en 2 variables pour faciliter la creation du nouvel article dans une autre secion
                montant_initial = objet["quantite"] #recuperation de la quantitée pour opérations et ajustement de la quantitée ulterieurement
                index_objet = index
                trouver = True # merci Toleen pour cette partie
        if trouver == True:    
            destination = ""  
            while not destination in entrepot:  #boucle pour verifier si la section existe dans l'entrepot
                destination = input("Quelle est la destination de l'objet?: ").upper()
                if not destination in entrepot:
                    print(f"Veillez entrer une valeur entre A à {lettres[nb_rangees-1]} et 1 à {nb_sections}")  #message evolutif pour clarifier les valeur permises
            montant_a_deplacer = 0  
            while montant_a_deplacer == 0:
                input_montant_a_deplacer = input("Quelle quantitee voulez vous deplacer? ") #ici la valeur doit être un chiffre mais l'input captera une string
                if input_montant_a_deplacer.isdigit() and int(input_montant_a_deplacer) > 0:
                    montant_a_deplacer = int(input_montant_a_deplacer)    # change la variable en integer car elle est captée en string avec le input
                else:
                    print("Veuillez entrer un chiffre positif")
            montant_a_deplacer = int(input_montant_a_deplacer) 
            montant_initial -= montant_a_deplacer  # nouvelle quantitée de l'article après le deplacement
            if montant_initial < 0:
                print("Quantitee initiale insuffisante, annulation de l'operation") #verifie qu'il y a assé de quantitée dans l'article
            elif  montant_initial >= 0:
                trouver = False
                if destination in entrepot:
                    for index_destination, objet in enumerate(entrepot[destination]):
                        if objet["nom"].lower() == objet_a_deplacer.lower():
                            entrepot[section][index_objet]["quantite"] = montant_initial
                            entrepot[section][index_destination]["quantite"] += montant_a_deplacer
                            break
                    else:
                        silent_ajouter_objet(destination, nom_objet_a_deplacer, montant_a_deplacer) #nouvel objet nouvelle quantitee
                        entrepot[section][index_objet]["quantite"] = montant_initial#ajuster quantitee sur objet initial en utilisant l<index
            if  montant_initial == 0:
                entrepot[section].pop(index_objet) #supprimier l'objet initial
            print(f"{montant_a_deplacer} {objet_a_deplacer} on été déplacés de {section} vers {destination}")
            
        else:            
            print(f"{objet_a_deplacer} n'existe pas dans la section: {section}")
    else:
        print("Cette section est vide")


def afficher_entrepot(entrepot):  #fonction ecrite par Charles, merci Charles!
    for section, objets in entrepot.items():
        print(f"Section: {section}")
        for o in objets:
            print(f"  - Nom: {o['nom']} (Quantitée: {o['quantite']})")




