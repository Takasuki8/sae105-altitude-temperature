# TP1 Recensement

NGNAGOIA Etienne / THAMBIPILLAI Nathorshana

## Problématique

Est-ce que la population de l'Yonne diminue ? On a regardé le département entier avec les recensements de 2008, 2016, 2021 et 2023.

## Démarche

Les 4 fichiers ne sont pas au même format : virgules en 2008 et 2016, points-virgules en 2021 et 2023, et les colonnes changent de place. Dans le script on donne donc le séparateur et les colonnes pour chaque fichier.

Pour chaque année on garde les communes du département 89 et on additionne leur population municipale. Ensuite on trace la courbe et une droite de tendance.

## Résultats

| Année | 2008 | 2016 | 2021 | 2023 |
|---|---|---|---|---|
| Population | 342 359 | 340 544 | 335 707 | 333 385 |

![Population de l'Yonne](graph_yonne.png)

La population baisse à chaque recensement : -8 974 habitants entre 2008 et 2023 (-2,6 %). La baisse est plus rapide après 2016.

D'après la droite de tendance on perd environ 590 habitants par an, ce qui donnerait environ 324 500 habitants en 2040.

## Conclusion

La rumeur est vraie, l'Yonne perd des habitants depuis 2008. Mais on a seulement 4 années, donc la prévision pour 2040 reste approximative.
