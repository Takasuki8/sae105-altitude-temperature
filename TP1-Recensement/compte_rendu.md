# TP1 Recensement - Compte rendu

SAE 105 - Traitement des données
NGNAGOIA Etienne / THAMBIPILLAI Nathorshana

## Problématique

On entend souvent que la population de l'Yonne baisse. On a choisi de vérifier ça sur
tout le département, avec les recensements de l'INSEE de 2008, 2016, 2021 et 2023.

## Démarche

On a utilisé les 4 fichiers de recensement (donnees_2008.csv, donnees_2016.csv,
donnees_2021.csv et donnees_2023.csv). Dans chaque fichier, une ligne = une commune.

Le problème c'est que les fichiers ne sont pas tous faits pareil :
- en 2008 et 2016 les colonnes sont séparées par des virgules, en 2021 et 2023 par des points-virgules ;
- la colonne du département et celle de la population ne sont pas au même endroit selon l'année.

Du coup dans le script on indique pour chaque fichier le séparateur et les numéros de colonnes.

Ensuite le script lit chaque fichier ligne par ligne. Si la commune est dans l'Yonne
(code département 89), on ajoute sa population municipale au total. On obtient donc
la population de l'Yonne pour chaque année.

Pour finir on trace la courbe avec matplotlib, et on ajoute une droite de tendance
(régression linéaire avec numpy) pour voir ce que ça donnerait si ça continue.

## Résultats

| Année | 2008 | 2016 | 2021 | 2023 |
|---|---|---|---|---|
| Habitants dans l'Yonne | 342 359 | 340 544 | 335 707 | 333 385 |

![Population de l'Yonne](graph_yonne.png)

On voit que la courbe descend à chaque recensement. Entre 2008 et 2023 l'Yonne a perdu
8 974 habitants, ça fait -2,6 %.

Entre 2008 et 2016 la baisse est assez faible (-1 815 habitants en 8 ans), mais après 2016
ça baisse plus vite (-7 159 habitants en 7 ans).

Avec la droite de tendance on trouve une perte d'environ 590 habitants par an. Si ça
continue comme ça, l'Yonne aurait à peu près 324 500 habitants en 2040.

## Conclusion

La rumeur est vraie : la population de l'Yonne diminue depuis 2008 (-2,6 % en 15 ans)
et la baisse va plus vite depuis 2016.

Par contre on n'a que 4 années de données, donc l'estimation pour 2040 est assez
approximative. Et on a regardé le département en entier, donc ça ne veut pas dire que
toutes les communes perdent des habitants, certaines peuvent en gagner.
