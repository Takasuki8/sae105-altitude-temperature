# TP1 Recensement – Compte rendu

**SAE 105 – Traitement des données**  
NOM1 Prénom1 – NOM2 Prénom2

## 1. Problématique

On entend souvent dire que la population d'Auxerre et/ou de l'Yonne diminue.
Le but de ce TP est de vérifier cette rumeur à partir des données officielles des
recensements de l'INSEE de 2008, 2016, 2021 et 2023.

## 2. Démarche

- **Données utilisées** : 4 fichiers de recensement (`donnees_2008.csv`, `donnees_2016.csv`,
  `donnees_2021.csv`, `donnees_2023.csv`) et le fichier `metadonnees_communes.csv`
  qui fait le lien entre le code INSEE d'une commune et son nom.
- **Difficulté** : les fichiers n'ont pas tous le même format. 2008 et 2016 utilisent la
  virgule comme séparateur, 2021 et 2023 le point-virgule, et les colonnes ne sont pas
  au même endroit. Le fichier 2021 ne contient pas le nom des communes, seulement leur
  code : il faut donc passer par les métadonnées.
- **Méthode** : le script Python lit chaque fichier, garde uniquement les communes de
  l'Yonne (département 89) et range la **population municipale** dans un dictionnaire
  « code commune → population ». On utilise le code INSEE (et non le nom) pour relier les
  années entre elles, car l'écriture des noms change d'un fichier à l'autre.
- **Trois échelles étudiées** :
  1. Auxerre, son agglomération immédiate (5 communes) et son agglomération totale (29 communes) ;
  2. les 10 communes les plus peuplées de l'Yonne en 2023 ;
  3. la population totale du département, avec une droite de tendance (régression linéaire).
- Les graphiques sont tracés avec `matplotlib` et la régression faite avec `numpy`.

## 3. Résultats

### 3.1 Auxerre et son agglomération

![Auxerre](graph1_auxerre.png)

| | 2008 | 2016 | 2021 | 2023 | Évolution 2008-2023 |
|---|---|---|---|---|---|
| Auxerre | 36 856 | 34 846 | 34 451 | 34 778 | **−5,6 %** |
| Agglomération immédiate | 48 323 | 46 542 | 46 304 | 46 520 | **−3,7 %** |
| Agglomération totale | 69 510 | 68 187 | 67 651 | 67 663 | **−2,7 %** |

Auxerre a perdu environ 2 000 habitants entre 2008 et 2023. La baisse est forte entre
2008 et 2016, puis la population se stabilise, avec même une petite remontée entre 2021
et 2023 (+327 habitants). La baisse est plus faible quand on prend l'agglomération :
une partie des habitants quitte la ville centre pour les communes autour.

### 3.2 Les 10 communes les plus peuplées

![Top 10](graph2_top10.png)

| Commune | 2008 | 2023 | Évolution |
|---|---|---|---|
| Auxerre | 36 856 | 34 778 | −5,6 % |
| Sens | 25 899 | 27 034 | **+4,4 %** |
| Joigny | 10 403 | 9 218 | −11,4 % |
| Migennes | 7 376 | 7 068 | −4,2 % |
| Avallon | 7 321 | 6 387 | −12,8 % |
| Villeneuve-sur-Yonne | 5 280 | 5 136 | −2,7 % |
| Paron | 4 460 | 4 824 | **+8,2 %** |
| Charny Orée de Puisaye | 1 689 | 4 807 | (fusion de communes) |
| Tonnerre | 5 260 | 4 301 | −18,2 % |
| Saint-Florentin | 4 921 | 4 220 | −14,2 % |

La plupart des grandes communes perdent des habitants, surtout Tonnerre, Saint-Florentin,
Avallon et Joigny (plus de 10 %). Seules Sens et sa voisine Paron augmentent : elles sont
au nord du département, plus proches de la région parisienne.
Remarque : le saut de Charny Orée de Puisaye en 2016 n'est pas une vraie hausse, c'est une
« commune nouvelle » créée par la fusion de plusieurs communes.

### 3.3 Le département de l'Yonne

![Yonne](graph3_yonne.png)

| | 2008 | 2016 | 2021 | 2023 |
|---|---|---|---|---|
| Yonne | 342 359 | 340 544 | 335 707 | 333 385 |

L'Yonne a perdu environ 9 000 habitants en 15 ans (**−2,6 %**). La baisse est régulière et
s'accélère après 2016. La droite de tendance donne une perte moyenne d'environ
**590 habitants par an**. Si cette tendance continue, le département passerait sous
les 325 000 habitants vers 2040.

## 4. Conclusion

La rumeur est **confirmée** :
- **l'Yonne** perd des habitants de façon régulière (−2,6 % entre 2008 et 2023) ;
- **Auxerre** a perdu 5,6 % de sa population, surtout entre 2008 et 2016, mais elle se
  stabilise depuis 2016 et remonte légèrement en 2023 ;
- la baisse est plus faible à l'échelle de l'agglomération, ce qui montre un départ vers
  les communes autour d'Auxerre (périurbanisation).

Il faut nuancer : le nord du département (Sens, Paron) gagne des habitants, alors que le
sud et l'est (Avallon, Tonnerre, Saint-Florentin) en perdent beaucoup. Enfin, une droite
de tendance construite avec seulement 4 points reste une estimation grossière.
