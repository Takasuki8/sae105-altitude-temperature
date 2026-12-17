# SAE 105 - TP1 Recensement
# Problématique : la population de l'Yonne est-elle en diminution ?
# Données : recensements INSEE 2008, 2016, 2021, 2023 (population municipale)

import csv
import matplotlib.pyplot as plt
import numpy as np


def population_yonne(nom_fichier, separateur, col_dep, col_pop):
    """Additionne la population de toutes les communes de l'Yonne (département 89)."""
    total = 0
    with open(nom_fichier, newline='', encoding='utf-8') as f:
        lecteur = csv.reader(f, delimiter=separateur)
        next(lecteur)                       # on saute la ligne d'en-tête
        for ligne in lecteur:
            if ligne[col_dep] == '89':
                total = total + int(ligne[col_pop])
    return total


# Chaque fichier a son propre format : séparateur et numéros de colonnes différents
annees = [2008, 2016, 2021, 2023]
population = [
    population_yonne('donnees_2008.csv', ',', 2, 7),
    population_yonne('donnees_2016.csv', ',', 2, 7),
    population_yonne('donnees_2021.csv', ';', 1, 3),
    population_yonne('donnees_2023.csv', ';', 2, 8),
]

for i in range(len(annees)):
    print(annees[i], ':', population[i], 'habitants')

evolution = (population[-1] - population[0]) / population[0] * 100
print('Évolution 2008-2023 :', round(evolution, 1), '%')

# Droite de tendance (régression linéaire) prolongée jusqu'en 2040
coef = np.polyfit(annees, population, 1)
tendance = np.poly1d(coef)
print('Perte moyenne par an :', round(-coef[0]), 'habitants')
print('Estimation pour 2040 :', round(tendance(2040)), 'habitants')

plt.plot(annees, population, 'o-', color='r', label='Recensements')
plt.plot([2008, 2040], tendance([2008, 2040]), '--', color='gray', label='Tendance')
plt.title("Population totale de l'Yonne")
plt.xlabel('Année')
plt.ylabel('Nombre d\'habitants')
plt.grid(True)
plt.legend()
plt.savefig('graph_yonne.png')
plt.show()
