# SAE 105 - TP1 Recensement
# Problématique : la population d'Auxerre et/ou de l'Yonne est-elle en diminution ?
# Données : recensements INSEE 2008, 2016, 2021, 2023 (population municipale)

import csv
import matplotlib.pyplot as plt
import numpy as np

DEP = '89'                      # code du département de l'Yonne
ANNEES = [2008, 2016, 2021, 2023]


def lire_csv(nom_fichier, separateur):
    """Lit un fichier CSV et renvoie la liste des lignes (sans l'en-tête)."""
    table = []
    with open(nom_fichier, newline='', encoding='utf-8') as f:
        lecteur = csv.reader(f, delimiter=separateur)
        for ligne in lecteur:
            table.append(ligne)
    del table[0]                # on enlève la ligne d'en-tête
    return table


def population_yonne(table, col_dep, col_code, col_pop, code_complet):
    """Renvoie un dictionnaire {code commune : population} pour l'Yonne.
    Si code_complet est False, le code commune = code département + code commune."""
    pop = {}
    for ligne in table:
        if ligne[col_dep] == DEP:
            if code_complet:
                code = ligne[col_code]
            else:
                code = ligne[col_dep] + ligne[col_code]
            pop[code] = int(ligne[col_pop])
    return pop


# ---------- 1. Lecture des fichiers ----------
# Chaque fichier a un format différent (séparateur et numéros de colonnes)
pop = {}
pop[2008] = population_yonne(lire_csv('donnees_2008.csv', ','), 2, 5, 7, False)
pop[2016] = population_yonne(lire_csv('donnees_2016.csv', ','), 2, 5, 7, False)
pop[2021] = population_yonne(lire_csv('donnees_2021.csv', ';'), 1, 2, 3, True)
pop[2023] = population_yonne(lire_csv('donnees_2023.csv', ';'), 2, 6, 8, True)

# Correspondance nom de commune -> code (fichier de métadonnées)
codes = {}
noms = {}
for ligne in lire_csv('metadonnees_communes.csv', ';'):
    if ligne[0] == 'COM' and ligne[2].startswith(DEP):
        codes[ligne[3]] = ligne[2]
        noms[ligne[2]] = ligne[3]


def evolution(liste_communes):
    """Somme des populations d'une liste de communes, pour chaque année."""
    resultat = []
    for annee in ANNEES:
        total = 0
        for nom in liste_communes:
            total = total + pop[annee].get(codes[nom], 0)
        resultat.append(total)
    return resultat


def variation(liste):
    """Variation en % entre la première et la dernière valeur."""
    return round((liste[-1] - liste[0]) / liste[0] * 100, 1)


# ---------- 2. Auxerre et ses agglomérations ----------
agglo_immediate = ['Appoigny', 'Auxerre', 'Monéteau', 'Perrigny',
                   'Saint-Georges-sur-Baulche']
agglo_totale = ['Appoigny', 'Augy', 'Auxerre', 'Bleigny-le-Carreau', 'Branches',
                'Champs-sur-Yonne', 'Charbuy', 'Chevannes', 'Chitry',
                'Coulanges-la-Vineuse', 'Escamps', 'Escolives-Sainte-Camille',
                'Gurgy', "Gy-l'Évêque", 'Irancy', 'Jussy', 'Lindry', 'Monéteau',
                'Montigny-la-Resle', 'Perrigny', 'Quenne', 'Saint-Bris-le-Vineux',
                'Saint-Georges-sur-Baulche', 'Vallan', 'Venoy', 'Villefargeau',
                'Villeneuve-Saint-Salves', 'Vincelles', 'Vincelottes']

auxerre = evolution(['Auxerre'])
immediate = evolution(agglo_immediate)
totale = evolution(agglo_totale)

print('Auxerre             :', auxerre, variation(auxerre), '%')
print('Agglo immédiate     :', immediate, variation(immediate), '%')
print('Agglo totale        :', totale, variation(totale), '%')

plt.figure()
plt.plot(ANNEES, auxerre, 'o-', label='Auxerre')
plt.plot(ANNEES, immediate, 's-', label='Agglomération immédiate (5 communes)')
plt.plot(ANNEES, totale, '^-', label='Agglomération totale (29 communes)')
plt.title("Population d'Auxerre et de son agglomération")
plt.xlabel('Année')
plt.ylabel('Population municipale')
plt.xticks(ANNEES)
plt.grid(True)
plt.legend()
plt.savefig('graph1_auxerre.png')

# ---------- 3. Les 10 communes les plus peuplées (en 2023) ----------
classement = sorted(pop[2023], key=lambda c: pop[2023][c], reverse=True)
top10 = classement[:10]

plt.figure(figsize=(9, 6))
print('\nTop 10 des communes (2023) :')
for code in top10:
    valeurs = [pop[a][code] for a in ANNEES]
    print(f'{noms[code]:20s}', valeurs, variation(valeurs), '%')
    plt.plot(ANNEES, valeurs, 'o-', label=noms[code])
plt.title("Les 10 communes les plus peuplées de l'Yonne")
plt.xlabel('Année')
plt.ylabel('Population municipale')
plt.xticks(ANNEES)
plt.grid(True)
plt.legend(fontsize=8)
plt.savefig('graph2_top10.png')

# ---------- 4. Population totale du département ----------
yonne = [sum(pop[a].values()) for a in ANNEES]
print('\nYonne               :', yonne, variation(yonne), '%')

# tendance linéaire (régression) prolongée jusqu'en 2040
coef = np.polyfit(ANNEES, yonne, 1)
tendance = np.poly1d(coef)
print('Perte moyenne par an :', round(-coef[0]), 'habitants')

plt.figure()
plt.plot(ANNEES, yonne, 'o-', color='r', label='Recensements')
plt.plot([2008, 2040], tendance([2008, 2040]), '--', color='gray',
         label='Tendance linéaire')
plt.title("Population totale de l'Yonne")
plt.xlabel('Année')
plt.ylabel('Population municipale')
plt.grid(True)
plt.legend()
plt.savefig('graph3_yonne.png')

plt.show()
