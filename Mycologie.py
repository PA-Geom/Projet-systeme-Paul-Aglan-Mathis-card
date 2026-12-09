import sys
import os
import re
import pymupdf
import pprint

# ÉTAPE 4 : motif des entêtes
MOTIF_ENTETE = re.compile(r"^(\d+(?:\.\d+)?\.?\s*:?)\s*(.+)$")

# ÉTAPE 1 : lecture des arguments
if len(sys.argv) < 3:
    print("Usage : python3 projet_X.py repertoire motclef1 [motclef2 ...]")
    sys.exit(1)

repertoire = sys.argv[1]
mots_clefs = [mot.lower() for mot in sys.argv[2:]]

# ÉTAPE 2 : parcours récursif
def chercher_pdf(dossier):
    resultats = []
    for nom in sorted(os.listdir(dossier)):
        chemin = os.path.join(dossier, nom)
        if os.path.isdir(chemin):
            resultats.extend(chercher_pdf(chemin))
        elif nom.lower().endswith(".pdf"):
            resultats.append(os.path.relpath(chemin))
    return resultats

# ÉTAPE 3 : extraction du texte
def extraire_texte(chemin_pdf):
    doc = pymupdf.open(chemin_pdf)
    texte = ""
    for page in doc:
        texte += page.get_text()
    doc.close()
    texte = texte.replace("\xa0", " ")
    return texte

# ÉTAPE 5 : construction du dictionnaire
def analyser_pdf(chemin_pdf):
    entetes = []
    for ligne in extraire_texte(chemin_pdf).split("\n"):
        resultat = MOTIF_ENTETE.match(ligne)
        if resultat:
            entetes.append([resultat.group(1).strip(), resultat.group(2).strip(), ""])
        elif entetes:
            entetes[-1][2] += ligne + "\n"
    for entete in entetes:
        entete[2] = entete[2].strip()
    return entetes

dictionnaire = {}
for f in chercher_pdf(repertoire):
    dictionnaire[f] = analyser_pdf(f)

# TEST provisoire de l'étape 5
pprint.pprint(dictionnaire)
<<<<<<< HEAD

print("test")
=======
>>>>>>> b84b33d416642b3fe7facc408b763981c06f94db
