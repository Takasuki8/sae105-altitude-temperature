# TP1 Recensement – Compte rendu

**SAE 105 – Traitement des données**  
NOM1 Prénom1 – NOM2 Prénom2

## 1. Problématique

On entend souvent dire que la population de l'Yonne diminue.
Nous avons choisi de vérifier cette rumeur à l'échelle du **département entier**, à partir
des recensements de l'INSEE de 2008, 2016, 2021 et 2023.

## 2. Démarche

- **Données** : les 4 fichiers de recensement (`donnees_2008.csv`, `donnees_2016.csv`,
  `donnees_2021.csv`, `donnees_2023.csv`). Chaque ligne correspond à une commune de France.
- **Difficulté** : les fichiers n'ont pas tous le même format. En 2008 et 2016, le séparateur
  est la virgule ; en 2021 et 2023, c'est le point-virgule. Les colonnes (code département,
  population) ne sont pas non plus au même endroit. Le script indique donc, pour chaque
  fichier, le séparateur et les numéros de colonnes à utiliser.
- **Méthode** : pour chaque année, le script Python lit le fichier, garde seulement les
  communes dont le code département est **89** (Yonne) et additionne leur **population
  municipale**. On obtient ainsi la population totale du département pour chaque année.
- **Représentation** : un graphique (bibliothèque `matplotlib`) montre l'évolution, et une
  droite de tendance (régression linéaire avec `numpy`) permet d'estimer la suite.

## 3. Résultats

| Année | 2008 | 2016 | 2021 | 2023 |
|---|---|---|---|---|
| Population de l'Yonne | 342 359 | 340 544 | 335 707 | 333 385 |

![Population de l'Yonne](graph_yonne.png)

**Commentaire du graphique** : la courbe rouge descend à chaque recensement. Entre 2008 et 2023,
l'Yonne a perdu **8 974 habitants**, soit **−2,6 %**. La baisse est lente entre 2008 et 2016
(−1 815 habitants en 8 ans), puis plus rapide après 2016 (−7 159 habitants en 7 ans).

La droite de tendance (en pointillés) donne une perte moyenne d'environ **590 habitants par an**.
Si cette tendance continue, l'Yonne compterait environ **324 500 habitants en 2040**.

## 4. Conclusion

La rumeur est **confirmée** : la population de l'Yonne diminue régulièrement depuis 2008
(−2,6 % en 15 ans), et la baisse s'accélère depuis 2016.

Limites : nous n'avons que 4 recensements, donc la prévision pour 2040 reste une estimation
approximative. De plus, ce résultat concerne le département entier : certaines communes
peuvent gagner des habitants alors que d'autres en perdent.
