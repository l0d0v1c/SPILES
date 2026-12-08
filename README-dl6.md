# SPILES — Diogène Laërce, livre VI en entier

Quatre fichiers :

- `dl6_full.jsonl` : 229 passages, 233 formules, pris dans l'ordre du texte. Remplace le pilote de 28 passages.
- `dl6_table.md` : la même chose en table lisible (référence, locuteur, glose, formule, confiance, lacune).
- `spiles.py` : parseur, validateur, recherche de motifs (Python 3, bibliothèque standard).
- ce fichier.

**Statut : première passe, un seul annotateur (un modèle de langue), non relue.** Les formules sont des hypothèses de lecture. Les comptages ci-dessous décrivent cette annotation, pas le texte.

## Source et licence

Texte grec et traduction de R. D. Hicks (Loeb, 1925) publiés par le Perseus Digital Library (`PerseusDL/canonical-greekLit`, `tlg0004.tlg001`), sous licence CC BY-SA 4.0. Les extraits en héritent. Chaque passage porte son URN CTS, la phrase grecque et sa traduction.

## Couverture

| Mesure | Valeur |
|---|---|
| Sections du livre | 105 |
| Sections avec au moins un passage annoté | 92 |
| Phrases grecques (découpage automatique) | 828 |
| Phrases couvertes par un passage | 342 |
| Passages | 229 |
| dont sans formule possible | 6 |
| dont à lectures concurrentes | 9 |
| Formules | 233 (59 haute, 143 moyenne, 31 basse) |

Les 13 sections sans passage sont des catalogues d'œuvres (16-18, 80), des homonymes (101), de la biographie ou des récits de mort (19, 21, 76-77, 84, 99, 102) et un doublet (74). Dans les autres sections, les phrases non couvertes sont du récit, ou des traits d'esprit sans thèse que j'ai pu dégager : ce tri est un jugement, donc une source de biais.

Répartition : 115 chries, 65 dits, 37 énoncés doctrinaux, 7 pratiques rapportées, 5 arguments. Diogène 137 passages, Antisthène 43, Cratès 21, doxographie finale 9.

## Faut-il d'autres atomes ? Oui

### 1. L'alphabet de l'article était taillé pour la métaphysique

Nombre de passages où chaque lettre apparaît :

| Très utilisées | Peu utilisées | Jamais |
|---|---|---|
| `S` 94, `V` 62, `A` 43, `G` 40, `W` 27, `C` 25, `E` 21, `L` 20, `K` 20 | `H` 11, `N` 10, `J` 8, `O` 7, `R` 6, `D` 5, `X` 5, `B` 4, `Z` 3, `T` 3, `I` 3, `F` 2, `Q` 1 | `M`, `U`, `P`, `Y` |

Une dizaine de lettres portent presque tout. `G` (vertu), ajoutée au pilote, est déjà la quatrième. Les lettres inutilisées ne sont pas inutiles : le livre VI ne parle ni de l'un, ni du multiple, ni de libération.

### 2. Douze atomes ajoutés, à deux lettres

Lors de la passe, tout ce que l'alphabet ne savait pas dire a été noté entre crochets. Onze de ces atomes provisoires revenaient dans plus de dix passages ; ils ont été promus, avec la naissance, qui complète la famille des biens extérieurs. Les 26 majuscules étant prises, les nouveaux atomes ont deux lettres, majuscule puis minuscule, comme `Cl` ou `Br` en chimie. Le parseur les reconnaît et les 233 formules ont été réécrites.

| Atome | Sens (terme grec) | Passages |
|---|---|---|
| `Vu` | le commun, les gens ordinaires (*polloi*) | 22 |
| `Lx` | luxe, raffinement (*tryphē*) | 20 |
| `Re` | réputation (*doxa*) | 19 |
| `Ri` | richesse (*ploutos*) | 18 |
| `Po` | pouvoir, les puissants (*archē*) | 18 |
| `Nu` | nourriture ordinaire (*trophē*) | 14 |
| `Be` | besoin, usage (*chreia*) | 13 |
| `Fo` | fortune (*tychē*) | 12 |
| `Er` | désir amoureux (*erōs*) | 11 |
| `Ci` | cité (*polis*) | 11 |
| `Ex` | exercice (*askēsis*) | 11 |
| `Na` | naissance (*eugeneia*) | 7 |

Restent entre crochets, entre 5 et 7 passages chacun : vanité (*typhos*), l'homme au sens normatif, peine, rite, amitié, études, mariage, liberté, passion, mort, honte. À promouvoir ou non après une seconde annotation.

Trois conclusions :

- **`E` est scindé.** `Nu`, `Lx`, `Ri`, `Re`, `Na` en sont les espèces ; `E` reste l'atome générique. Il n'apparaît plus que dans 21 passages, ses espèces dans 65. Et le texte ne les traite pas de la même façon (voir plus bas).
- **Il manquait un second sujet.** `Vu` est le plus fréquent des nouveaux atomes : la moitié des dits de Diogène opposent le sage aux autres.
- **`Be` est l'atome qui manquait au débat sur les gâteaux** (voir plus bas).

### 4. Liaisons et modalités

| Liaison | Occurrences |
|---|---|
| `-` prédication | 281 |
| `~` dépendance | 157 |
| `=` conformité | 37 |
| `^` production | 20 |
| `:` participation | 13 |
| `#` identité | 8 |

La dépendance est le vrai moteur de l'éthique cynique : presque toujours niée (`!~`).

Côté modalités, la négation fait presque tout (158 fois) ; `&` sert une fois (6.89, « nul sans défaut ») et `%` une fois : l'indifférent de 6.105 s'écrit `E%-V`, ni bien ni mal. La quatrième case du tétralemme et l'*adiaphoron* sont la même forme. `?` ne sert jamais.

### 5. Ce qui manque en dehors des atomes

| Lacune | Passages | Remède possible |
|---|---|---|
| analogie (« comme le médecin… ») | 20 | un dispositif a : b :: c : d |
| performatif au-delà du catalyseur | 18 | 18 formules utilisent déjà `>[acte]>` |
| comparatif (« plutôt… que ») | 8 | une liaison de préférence |
| possession, mise en commun | 6 | une liaison « est à » |
| jeu de mots | 5 | hors de portée |
| quantification | 4 | à traiter avec `*` |
| temps, âge | 3 | un indice sur les atomes |

## Ce que le livre entier change

### Sur les gâteaux, le vin et le sexe

Le pilote donnait l'avantage à la lecture de simplicité. Le livre entier la confirme dans l'ensemble, mais fait apparaître un passage contraire que mon échantillon avait manqué.

**Pour la simplicité : le besoin comme mesure.** `Be` (le besoin) apparaît dans 13 passages ; dans neuf, il sert de norme à l'acte, à la place du plaisir ou du refus. D'autres passages vont dans le même sens sans le nommer :

- nourriture : il demande du vin et des figues mais refuse la jarre (6.26) ; « quand on a » (6.40) ; j'ai mangé sur l'agora parce que j'y ai eu faim (6.58) ; qui lave ses légumes n'a pas à courtiser Denys (6.58) ; nourriture suffisante (6.104) ;
- vin : il boit au cabaret comme on va chez le barbier (6.66) ;
- sexe : le soulager seul, en souhaitant que la faim cède aussi facilement (6.46, 6.69) ; pour une obole (6.4, Antisthène) ; au bordel (6.88, Cratès) ;
- don : « les dons des dieux ne sont pas à rejeter » (6.66), qui a exactement la forme de la lecture minimale de 6.56 ;
- luxe : la table de Cratère est refusée pour la dépendance, pas pour elle-même (6.57, 6.46).

La formule de votre lecture devient plus précise : `S-A(-Lx)(=Be)`, user même du raffiné, à la mesure du besoin.

**Contre la recherche du plaisir.** « Les amoureux se rendent malheureux pour le plaisir » (6.67) ; les courtisanes, hydromel mortel (6.61) ; le ventre, Charybde de la vie (6.51).

**Pour une lecture hédoniste ou du moins non ascétique.**

- **6.55, à regarder de près.** Il déjeune d'olives, on apporte un gâteau, et « ayant jeté » (ῥίψας, sans complément) il cite : « Étranger, écarte-toi du chemin des rois ». Hicks comprend qu'il jette le gâteau. Mais le trait suivant, « il fouetta une olive », maltraite l'olive : on peut comprendre qu'il jette l'olive pour faire place au gâteau, salué en roi. Les deux lectures sont au jeu de données, en confiance basse. Si votre collègue pense à un passage précis, c'est peut-être celui-ci plutôt que 6.56.
- Il se parfume : les pieds, « parce que de là l'odeur monte au nez » (6.39), et Athénodore le dit toujours luisant d'onguents (6.81).
- Le vin agréable est celui d'autrui (6.54).

**Pour l'ascétisme strict.** Antisthène (6.3, 6.8), Cratès buveur d'eau (6.90), et « certains » cyniques (6.104, ἔνιοι) : pas Diogène, sauf 6.55 dans la lecture de Hicks.

Bilan : la notation ne tranche pas, mais elle montre que le débat n'est pas entre plaisir et refus. Le texte a une troisième norme, le besoin, et c'est elle qui revient le plus.

### Sur les deux corrections annoncées après le pilote

- **Nature animale.** J'avais écrit que `N(Z)` n'apparaissait nulle part : c'était un artefact de l'échantillon. Elle apparaît trois fois, toujours comme *pratique* ou rôle : la souris modèle (6.22), la viande crue essayée sans succès (6.34), la définition du « chien » (6.60). Dans les *énoncés*, Diogène invoque le logos (6.24, 6.38). La différence cynique / stoïcien passe peut-être là : même norme dite, autre norme jouée.
- **Fausse monnaie.** La lecture comparative de 6.71 tient. Elle reçoit deux appuis : le prix de la statue contre celui de la farine (6.35) et le livre de comptes de Cratès (6.86), tous deux `V(~C)!#V(~Be)` : la valeur d'échange n'est pas la valeur d'usage.

### Trois choses que seul le parcours complet montre

- **Une objection interne, trois fois.** Socrate (6.8), Platon (6.26, 6.41) : l'autarcie exhibée dépend du regard d'autrui, `{S(!~E)}-[Typhos]`. Le texte la rapporte sans y répondre.
- **Une théorie de la chrie par Diogène lui-même** (6.35) : comme le chef de chœur, il donne le ton trop haut pour que les autres trouvent le ton juste. L'excès est un moyen.
- **Des tensions que la notation rend visibles** : la loi déclarée « chose policée » (6.72) contre le rejet de la convention ; le vieillard sans ressources « misérable » (6.51) contre l'autarcie ; la rougeur « couleur de la vertu » (6.54) contre l'absence de honte ; la nature comme norme de genre (6.65) contre « même vertu pour l'homme et la femme » (6.12).

## Limites de cette passe

- Un seul annotateur, qui est aussi l'auteur de la notation.
- Le tri entre « thèse » et « simple trait d'esprit » n'est pas documenté passage par passage.
- L'alignement grec / anglais repose sur un découpage automatique des phrases ; je l'ai contrôlé à la lecture des débuts de chaque extrait, pas mot à mot.
- Je lis le grec de Diogène Laërce sans être helléniste : les points de langue (πάντα en 6.56, ῥίψας en 6.55, le comparatif de 6.71) sont à faire vérifier.
- La forme canonique reste une liste d'arêtes, pas une vraie numérotation.

## Utilisation

```
python spiles.py validate dl6_full.jsonl
python spiles.py search   dl6_full.jsonl "A(=Be)"
python spiles.py parse    "S-A(-Lx)(=Be)"
```
