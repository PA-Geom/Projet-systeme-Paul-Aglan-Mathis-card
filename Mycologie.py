import sys
import os
import re
import pymupdf

# Lecture des arguments
if len(sys.argv) < 3:
    print("Commande a utiliser : python3 NomScript.py repertoire motclef1 [motclef2 ...]")
    exit()

repertoire = sys.argv[1]
mots_clefs = []
for mot in sys.argv[2:]:
    mots_clefs.append(mot.lower())

# Extraction du texte d'un PDF
def extraire_texte(chemin_pdf):
    doc = pymupdf.open(chemin_pdf)
    texte = ""
    for page in doc:
        texte += page.get_text()
    doc.close()
    return texte

# Repérage des entêtes d'un PDF 
def analyser_pdf(chemin_pdf):
    entetes = []
    numero = ""
    titre = ""
    contenu = ""
    for ligne in extraire_texte(chemin_pdf).split("\n"):
        res = re.match(r"^(\d[\d.]*\s*:?)\s*(.+)$", ligne)  
        if res:
            if numero != "":
                entetes.append([numero, titre, contenu])
            numero = res.group(1).strip()
            titre = res.group(2).strip()
            contenu = ""
        elif numero != "":
            contenu += ligne + "\n"
    if numero != "":
        entetes.append([numero, titre, contenu])
    return entetes

# Parcours récursif des dossiers : remplit le dictionnaire
dictionnaire = {}

def parcours(dossier):
    liste = os.listdir(dossier)
    for fichier in liste:
        chemin = os.path.join(dossier, fichier)
        if os.path.isdir(chemin):
            parcours(chemin)
        if os.path.isfile(chemin) and re.search(r"\.(pdf|PDF)$", fichier):
            dictionnaire[os.path.relpath(chemin)] = analyser_pdf(chemin)

parcours(repertoire)

# Sélection par l'utilisateur et écriture du fichier résultat
fd = open("resultat.txt", "w", encoding="utf-8")
for (chemin, entetes) in dictionnaire.items():
    for entete in entetes:
        titre_minuscule = entete[1].lower()
        trouve = False
        for mot in mots_clefs:
            if mot in titre_minuscule:
                trouve = True
        if trouve:
            print("=====", chemin)
            print(entete[0], entete[1])
            print(entete[2].strip())
            reponse = input("Ajouter au fichier résultat ? (o/n) ")
            if reponse == "o":
                fd.write(entete[1] + "\n")
                fd.write("\t" + entete[2].strip() + "\n")
                print(f"\nLe contenu de {titre_minuscule} a bien été ajouté au fichier résultat \n")
            else : 
                print(f"\nLe contenu de {titre_minuscule} n'a pas été ajouté au fichier résultat \n")
fd.close()
print("Fichier resultat.txt créé.")