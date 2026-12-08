# SPILES : une notation linéaire de graphes pour comparer la structure des thèses entre traditions

*Note de position, version 2 — décembre 2026. Révisée après annotation intégrale de Diogène Laërce, livre VI.*

DOI : [10.5281/zenodo.24978387](https://doi.org/10.5281/zenodo.24978387) · Dépôt : <https://github.com/l0d0v1c/SPILES>

---

## Résumé

Nous proposons de représenter une thèse philosophique comme une molécule : un graphe de primitives conceptuelles (atomes) reliées par des relations typées (liaisons), sérialisé en une chaîne de caractères sur le modèle de la notation SMILES des chimistes. La notation, appelée **SPILES** (*Simplified Philosophical Input Line Entry System*, sur le modèle de l'acronyme SMILES), emprunte à la chimie informatique sept dispositifs : valence, ordre de liaison, ramification, isotopes, isomérie, réaction catalysée et recherche de sous-structure. Un tableau comparatif de 51 thèses (grecques, indiennes, chinoises, islamiques, africaine, modernes) en illustre l'usage. La notation est ensuite mise à l'épreuve sur un texte entier : les 105 sections du livre VI de Diogène Laërce, soit 229 passages et 233 formules validées par un parseur. Résultats : (1) cinq « squelettes » communs traversent les traditions ; (2) le groupe de Klein agit sur les formules et retrouve le carré des oppositions, et quatre modalités de liaison retrouvent le tétralemme, dont la quatrième case coïncide avec l'*indifférent* des cyniques ; (3) l'épreuve du texte entier a corrigé deux formules de la première version, imposé douze atomes nouveaux et fait apparaître une norme, le besoin, que l'alphabet initial ne savait pas écrire. L'annotation reste l'œuvre d'un seul lecteur, non relue : les formules sont des hypothèses de lecture.

**Mots-clés** : SPILES, philosophie comparée, représentation des connaissances, graphes typés, SMILES, primitives sémantiques, oppositions logiques, catuṣkoṭi, cynisme, Diogène Laërce.

---

## 1. Introduction

### 1.1 Le problème

Comparer le cynisme grec et l'ascèse jaïne, Parménide et Śaṅkara, Berkeley et le Yogācāra : l'exercice est ancien, et il bute toujours sur la même difficulté. Soit on compare des *mots* (physis et prakṛti, logos et dao), et l'on se heurte aux intraduisibles (Cassin, 2004). Soit on compare des *impressions de ressemblance*, sans critère pour dire quand deux doctrines ont « la même forme ».

### 1.2 Pourquoi pas un espace latent

Les plongements vectoriels fournissent une mesure de proximité, mais un vecteur est, en première approximation, une somme : « l'être est l'un » et « l'un est l'être » mobilisent les mêmes ingrédients et tombent au même endroit. Or une thèse est une *structure* : qui est sujet, qui est prédicat, qu'est-ce qui dépend de quoi. On peut encoder des structures dans des vecteurs, mais au prix d'un mécanisme de liaison explicite entre rôles et valeurs (Smolensky, 1990). Autant écrire le graphe directement.

### 1.3 L'analogie chimique

La chimie a rencontré le même problème et l'a résolu deux fois. La formule brute (C₂H₆O) ne distingue pas l'éthanol de l'éther diméthylique ; la formule développée le fait. Et SMILES (Weininger, 1988) rend cette formule développée *linéaire*, donc inscriptible, comparable et calculable.

Notre pari : une thèse a une formule développée, et l'histoire de la philosophie est en partie une chimie de substitutions, d'isomérisations et de réactions. D'où le nom, SPILES, calqué sur SMILES. Le hasard fait bien les choses : en anglais, un *spile* est le chalumeau qu'on plante dans un tronc ou un tonneau pour en tirer le contenu.

### 1.4 Appuis

- **Kahn (1973)** montre que le verbe *einai* superpose plusieurs emplois (copulatif, existentiel, véritatif) : argument pour *typer les liaisons*.
- **Wierzbicka (1996)** défend l'existence de primitives sémantiques universelles : argument pour un *alphabet d'atomes* restreint.
- **Piaget** (groupe INRC), **Blanché (1966)** et **Béziau (2012)** donnent une géométrie des oppositions : l'algèbre des *transformations* d'une formule.
- **Priest (2010)** formalise le tétralemme bouddhique dans une logique à quatre valeurs, voisine de celle de Belnap (1977) : le modèle des *modalités de liaison*.
- **Lawvere (1969)** traite les relations logiques comme des adjonctions entre catégories : le cadre pour penser la *traduction* entre traditions.
- **AMR** (Banarescu et al., 2013) et les graphes conceptuels (Sowa, 1984) sont les cousins linguistiques du projet ; la métaphysique computationnelle (Benzmüller & Woltzenlogel Paleo, 2014) en est le cousin logique.

### 1.5 Ce qui change dans cette version

La première version reposait sur quarante thèses choisies. Celle-ci ajoute l'épreuve d'un texte pris en entier, sans choix (§ 5). Trois affirmations de la première version n'y ont pas résisté et sont corrigées : l'opposition cynique / stoïcien par la nature animale ou rationnelle, la formule de la « fausse monnaie », et la suffisance de l'alphabet.

---

## 2. La notation SPILES

### 2.1 Atomes à une lettre

| Atome | Primitive | Atome | Primitive |
|---|---|---|---|
| `S` | sujet, soi, le sage | `B` | être |
| `A` | agir | `U` | un |
| `N` | nature | `P` | pluralité, multiple |
| `C` | convention | `T` | tout, monde |
| `E` | biens extérieurs (générique) | `D` | divin, absolu |
| `V` | bien, valeur | `I` | forme, idée |
| `L` | logos, raison | `K` | connaître, penser |
| `Z` | animalité | `Q` | devenir |
| `M` | libération | `R` | apparaître, phénomène |
| `W` | désir, vouloir | `X` | une chose (particulière) |
| `J` | plaisir | `O` | autrui |
| `F` | souffrance | `Y` | devoir, loi |
| `G` | vertu | `H` | bonheur |

Les 26 majuscules sont prises. `G` et `H` ont été ajoutées dès les premières sections du livre VI.

### 2.2 Atomes à deux lettres

Comme `Cl` ou `Br` en chimie : une majuscule suivie d'une minuscule. Ces douze atomes viennent de l'épreuve du § 5 : ce sont les notions absentes de l'alphabet qui revenaient le plus souvent.

| Atome | Primitive | Atome | Primitive |
|---|---|---|---|
| `Vu` | le commun, les gens ordinaires | `Po` | pouvoir, les puissants |
| `Nu` | nourriture ordinaire | `Be` | besoin, usage |
| `Lx` | luxe, raffinement | `Fo` | fortune, hasard |
| `Ri` | richesse | `Er` | désir amoureux |
| `Re` | réputation, opinion | `Ci` | cité |
| `Na` | naissance | `Ex` | exercice |

`Nu`, `Lx`, `Ri`, `Re` et `Na` forment la **famille de `E`** : ce sont les espèces des biens extérieurs. `E` reste disponible quand le texte parle des biens extérieurs en général. Comme les halogènes, les membres d'une famille occupent la même place dans les formules sans avoir la même réactivité (§ 5.3).

### 2.3 Atomes spéciaux

- `*` : atome générique (« n'importe quoi »), repris de SMARTS.
- `[Nom]` : atome propre à une tradition ou encore provisoire, entre crochets : `[Dao]`, `[Typhos]`.
- `[xx.N]` : **isotope**. Même place dans le tableau, masse différente : `[gr.N]` physis, `[sk.N]` prakṛti, `[zh.N]` ziran. L'isotope ne résout pas le biais grec : il le rend visible dans la formule.
- `{φ}` : une thèse entière prise comme objet (nominalisation).
- Chiffre suffixe (`S1 … S1`) : étiquette de **coréférence**, pour la réflexivité.

### 2.4 Liaisons

Une liaison se lit de gauche à droite. Toutes sont orientées, sauf `#`.

| Liaison | Relation | Lecture de `a ∘ b` |
|---|---|---|
| `-` | prédication (défaut si omise) | a est b |
| `=` | conformité | a se règle sur b |
| `#` | identité (symétrique) | a n'est autre que b |
| `~` | dépendance | a dépend de b |
| `:` | participation | a participe de b |
| `^` | production, fondation | a produit ou fonde b |

L'« ordre de liaison » croît avec l'engagement ontologique : prédiquer, se conformer, être identique. La liaison `:` reprend le signe de la liaison aromatique, où les électrons sont partagés sans appartenir à un atome : image honnête de la *methexis*.

### 2.5 Modalités

| Préfixe | Valeur | Exemple |
|---|---|---|
| (aucun) | affirmé | `X-B` |
| `!` | nié | `X!-B` |
| `&` | affirmé et nié | `X&-B` |
| `%` | ni affirmé ni nié | `X%-B` |
| `?` | sous un point de vue | `X?-B` |

Le `!` placé devant un **atome** est une négation de terme : `J-!V`, « le plaisir est un mal ». Placé devant une **liaison**, c'est une négation de proposition : `J!-V`, « le plaisir n'est pas un bien ». La distinction est aristotélicienne, et elle donne le groupe de Klein (§ 4.2).

### 2.6 Ramification, juxtaposition, réaction

- `a(∘b)(∘c)` : b et c se rattachent à a. `a∘b∘c` : c se rattache à b. Une branche s'attache toujours à l'atome qui la précède immédiatement.
- `φ.ψ` : deux fragments posés ensemble, sans liaison.
- `φ>>ψ` : φ conduit à ψ, ou se transforme en ψ. Le point lie plus fort que la flèche.
- `φ>[χ]>ψ` : réaction **catalysée**. SMILES place les agents entre les deux chevrons ; nous y plaçons l'**acte performatif** : geste, chrie, kōan, question socratique. Le catalyseur n'entre pas dans le produit et n'est pas une proposition.
- Préfixe de **force** : `|-` assertion, `|!` injonction, `|?` question, `|~` ironie.

### 2.7 Valence

Les atomes verbaux `A`, `K`, `W` sont bivalents : agent à gauche, objet ou norme à droite (`S-K-R` : le sujet connaît le phénomène). Une valence laissée libre signale une thèse incomplète.

### 2.8 Grammaire et outil

```
thèse     ::= fragment ( '.' fragment )*
réaction  ::= force? thèse ( '>>' thèse | '>[' acte ']>' thèse )*
fragment  ::= nœud ( liaison? ( nœud | branche ) )*
branche   ::= '(' liaison? fragment ')'
nœud      ::= '!'? ( ATOME | '*' | '[' (TRAD '.')? NOM ']' | '{' thèse '}' ) CHIFFRE?
ATOME     ::= MAJUSCULE minuscule?
liaison   ::= modalité* type
type      ::= '-' | '=' | '#' | '~' | ':' | '^'
modalité  ::= '!' | '&' | '%' | '?'
force     ::= '|-' | '|!' | '|?' | '|~'
```

Un parseur (`spiles.py`, Python, bibliothèque standard) implémente cette grammaire, vérifie les atomes et les valences, calcule une forme canonique par liste d'arêtes, une similarité de Tanimoto et une recherche de motifs. Toutes les formules de cet article et du jeu de données passent le parseur.

---

## 3. Tableau comparatif : 51 thèses

Chaque formule est une *hypothèse de lecture*. Une thèse admet souvent plusieurs transcriptions défendables ; nous les appelons **tautomères**.

### 3.1 Monde grec et hellénistique

Les lignes 10 à 18 sont tirées de l'annotation du livre VI (§ 5), avec la référence.

| # | Thèse | Formule | Lecture |
|---|---|---|---|
| 1 | Parménide, l'être un | `B#U(!-Q)(!-P)` | l'être n'est autre que l'un, sans devenir ni pluralité |
| 2 | Parménide, fr. 3 | `K#B` | penser et être sont le même |
| 3 | Héraclite | `T-Q(=L)` | tout devient, et ce devenir se règle sur le logos |
| 4 | Protagoras | `X-B(~S)` | l'être des choses dépend du sujet |
| 5 | Socrate | `S-K-{S!-K}` | je sais que je ne sais pas |
| 6 | Platon, formes séparées | `X:I(!~X)` | la chose participe d'une forme qui ne dépend pas d'elle |
| 7 | Platon, le Bien | `V^B` | le bien fonde l'être |
| 8 | Aristote, forme immanente | `X-I(~X)` | la chose a une forme qui dépend d'elle |
| 9 | Aristote, eudaimonia | `V#A(=L)` | le bien est l'activité réglée sur la raison |
| 10 | Antisthène, le plaisir (VI 3) | `J-!V` | le plaisir est un mal |
| 11 | Cynisme, la norme dite (VI 38) | `S-A(=N)(!=C)(=L)` | agir selon la nature et la raison, contre la convention |
| 12 | Cynisme, la norme jouée (VI 22, 34, 60) | `S-A(=N(Z))` | agir en animal : la souris, la viande crue, le chien |
| 13 | Cynisme, autarkeia (VI 11) | `S(!~E)` | le sage ne dépend pas des biens extérieurs |
| 14 | Cynisme, fausse monnaie (VI 71) | `C-V>[chrie]>C!-V.N-V` | ne rien accorder à la convention de ce qu'on accorde à la nature |
| 15 | Cynisme, le besoin (VI 58, 104) | `S-A(=Be)` | régler l'acte sur le besoin |
| 16 | Cynisme, les indifférents (VI 105) | `E%-V` | les biens extérieurs ne sont ni un bien ni un mal |
| 17 | Cynisme, plaisir produit (VI 71) | `S(!-W-J)>[exercice]>J` | ne pas chercher le plaisir, une fois exercé, le donne |
| 18 | Cynisme, cosmopolitisme (VI 63) | `S:T(!:Ci)` | avoir part au monde, non à une cité |
| 19 | Stoïcisme, *kata physin* | `S-A(=N(L))` | agir selon la nature rationnelle |
| 20 | Épicure | `V#J(#!F)` | le bien est le plaisir, qui est absence de souffrance |
| 21 | Pyrrhonisme | `S(%-K)>>S(!-F)` | ni affirmer ni nier, d'où l'absence de trouble |
| 22 | Plotin | `U(!-B)^B^P` | l'Un, au-delà de l'être, produit l'être, qui produit le multiple |

### 3.2 Inde

| # | Thèse | Formule | Lecture |
|---|---|---|---|
| 23 | Advaita Vedānta | `S#B(#U).P-R(%-B)` | le soi est l'être un ; le multiple est une apparence, ni réelle ni irréelle |
| 24 | Bouddhisme, anātman | `*(!-S)` | rien n'est un soi |
| 25 | Bouddhisme, coproduction conditionnée | `*~*` | tout dépend d'autre chose |
| 26 | Bouddhisme, quatre vérités | `F~W.S(!-W)>>S(!-F)>>M` | la souffrance dépend du désir ; sans désir, sans souffrance, libération |
| 27 | Nāgārjuna, vacuité | `*!-N(!~*)` | rien n'a de nature indépendante |
| 28 | Yogācāra | `*#R(~K)` | toute chose n'est que représentation, dépendante de la cognition |
| 29 | Jaïnisme, aparigraha | `S(!~E)>>M` | la non-possession conduit à la libération |
| 30 | Jaïnisme, syādvāda | `X(?-B)(?!-B)(?%-B)` | d'un point de vue elle est, d'un autre non, d'un autre c'est indicible |
| 31 | Sāṃkhya | `S-K-{S!#[sk.N]}>>M` | connaître que le soi n'est pas la prakṛti libère |
| 32 | Gītā, agir sans fruit | `S-A(!~E)>>M` | l'agir détaché de ses résultats libère |

### 3.3 Chine

| # | Thèse | Formule | Lecture |
|---|---|---|---|
| 33 | Confucius, le rite | `S-A(=C)>>V` | l'agir réglé sur le rite produit la vertu |
| 34 | Mengzi | `N(S)-V` | la nature humaine est bonne |
| 35 | Xunzi | `N(S)-!V.C^V` | la nature humaine est mauvaise ; l'artifice produit le bien |
| 36 | Daoïsme, wuwei | `S-!A(=[zh.N])(!=C)` | non-agir selon le spontané, contre la convention |
| 37 | Daoïsme, l'indicible | `[Dao](!-L)` | le dao ne se dit pas |

### 3.4 Monde islamique et Afrique

| # | Thèse | Formule | Lecture |
|---|---|---|---|
| 38 | Ibn ʿArabī, unicité de l'être | `D#B(#U).P-R(~D)` | Dieu est l'être un ; le multiple est manifestation dépendante |
| 39 | Ubuntu | `S-B(~O)` | je suis par autrui |

### 3.5 Modernes et contemporains

| # | Thèse | Formule | Lecture |
|---|---|---|---|
| 40 | Descartes, cogito | `S-K>>S-B` | je pense, donc je suis |
| 41 | Spinoza | `D#N(#U).P~D` | Dieu, c'est-à-dire la nature, substance une ; les modes en dépendent |
| 42 | Berkeley | `B#R(~S)` | être, c'est être perçu |
| 43 | Hume | `B!^Y` | l'être ne fonde pas le devoir |
| 44 | Kant, limite du connaître | `S(-K-R)(!-K-X(!~S))` | on connaît le phénomène, pas la chose indépendante du sujet |
| 45 | Kant, impératif | `S-A(=Y(~L)(!~W))` | agir selon une loi qui dépend de la raison, non du désir |
| 46 | Hegel, début de la Logique | `B.!B>>Q` | être et néant passent dans le devenir |
| 47 | Schopenhauer | `T#W.W^F.S(!-W)>>M` | le monde est volonté ; la volonté produit la souffrance ; sa négation libère |
| 48 | Nietzsche, transvaluation | `C-V>>C-!V>>W^V` | les valeurs reçues retournées, puis la volonté pose la valeur |
| 49 | Marx | `K~B(O)` | la conscience dépend de l'être social |
| 50 | Utilitarisme | `V#J(-*)` | le bien est le plaisir, de quiconque |
| 51 | Sartre | `S(-B)(!~N).A^N` | le sujet existe sans nature préalable ; l'agir produit la nature |

---

## 4. Résultats comparatifs

### 4.1 Cinq squelettes transversaux

En chimie médicinale, on retire les substituants pour ne garder que le squelette commun d'une famille (Bemis & Murcko, 1996). Le même geste dégage ici cinq familles. On note `★` la position variable.

**a) Le squelette de conformité : `S-A(=★)`**

| Doctrine | Substituant en `★` | Particularité |
|---|---|---|
| Cynisme, dit | `N` et `L` | plus une branche `(!=C)` |
| Cynisme, joué | `N(Z)` | pratique, jamais énoncé |
| Cynisme, mesure | `Be` | le besoin comme norme |
| Stoïcisme | `N(L)` | |
| Daoïsme | `[zh.N]` | agir nié (`!A`), plus `(!=C)` |
| Confucianisme | `C` | produit `V` |
| Kant | `Y(~L)(!~W)` | |

Sept positions, un seul squelette : *régler son agir sur une instance*.

**Correction.** La première version distinguait le cynique du stoïcien par le substituant : nature animale contre nature rationnelle. Le livre VI ne soutient pas ce partage. Dans ses énoncés, Diogène met nature et raison du même côté (VI 24, VI 38), et la doxographie dit la fin cynique identique à celle des stoïciens (VI 104). La nature animale apparaît, mais ailleurs : dans ce que Diogène *fait* (VI 22, 34, 60). La différence entre les deux écoles n'est donc pas un atome. Elle tient à la branche `(!=C)`, que le stoïcien n'a pas, et à l'écart entre la norme dite et la norme jouée.

**b) Le squelette sotériologique : `★(!~E)>>M`**

Le cynique s'arrête à `S(!~E)` ; le jaïn ajoute `>>M`. La Gītā déplace la branche du sujet vers l'acte : `S-A(!~E)>>M`. C'est une **isomérie de position** : mêmes atomes, même liaison, autre point d'attache. Elle note la différence entre renoncer à *avoir* et renoncer aux *fruits de l'agir*.

La branche bouddhique et schopenhauerienne (`S(!-W)>>…>>M`) a la même forme avec `W` au lieu de `E`. La parenté Schopenhauer / bouddhisme apparaît comme une quasi-identité de sous-graphe.

**c) Le squelette moniste : `★#B(#U)`**

| Doctrine | Sort du multiple |
|---|---|
| Parménide | `U(!-P)` : exclu |
| Advaita | `P-R(%-B)` : ni réel ni irréel |
| Ibn ʿArabī | `P-R(~D)` : manifestation dépendante |
| Spinoza | `P~D` : modes dépendants |
| Plotin | `B^P` : produit |

**d) Le squelette idéaliste : `★(~S)` ou `★(~K)`**

Protagoras `X-B(~S)`, Berkeley `B#R(~S)`, Yogācāra `*#R(~K)`. Kant ajoute un fragment nié qui *réserve* la position inverse : `X(!~S)`, la chose indépendante, sous une liaison de connaissance niée.

**e) L'opérateur de transvaluation : `C-V>>…`**

Le cynisme et Nietzsche partagent la *forme* : une réaction qui part de la valeur conventionnelle. La notation de réaction confirme la lecture du cynisme comme opérateur sur les valeurs plutôt que comme système.

**Correction.** La première version donnait aux deux la même formule, `C-V>>C-!V`. Le grec de VI 71 est comparatif : ne rien accorder à la convention de ce qu'on accorde à la nature. Le produit cynique est `C!-V.N-V`, pas `C-!V`. Diogène retire sa valeur à la convention ; Nietzsche la retourne, puis ajoute une étape (`>>W^V`). Même réactif, produits différents. Xunzi fournit l'antithèse sur la branche `C` : `C^V`, l'artifice comme *source* du bien.

### 4.2 Le groupe de Klein agit sur les formules

Soit une prédication `a-b`. Trois transformations :

- **N** : nier la liaison → `a!-b`
- **R** : nier le terme → `a-!b`
- **C** : les deux → `a!-!b`

Avec l'identité **I**, elles forment le groupe de Klein, structure du groupe INRC de Piaget. Appliquées au plaisir, `J-V`, elles rangent quatre positions attestées :

| Transformation | Formule | Position |
|---|---|---|
| I | `J-V` | le plaisir est un bien (hédonisme) |
| R | `J-!V` | le plaisir est un mal (Antisthène, VI 3) |
| N | `J!-V` | le plaisir n'est pas un bien |
| C | `J!-!V` | le plaisir n'est pas un mal |

I et R sont contraires : ils peuvent être faux ensemble. C'est le point décisif pour le débat du § 5.4 : refuser l'ascétisme (nier R) n'établit pas l'hédonisme (I). La conjonction de N et de C est une cinquième position, l'indifférence, et c'est celle que le texte attribue aux cyniques.

La paire Mengzi / Xunzi (`N(S)-V` / `N(S)-!V`) est une orbite sous R. L'extension à l'hexagone de Blanché et aux n-oppositions de Béziau reste à faire.

### 4.3 Les quatre modalités, le tétralemme et l'indifférent

Les quatre états d'une liaison (affirmé, `!`, `&`, `%`) sont les quatre *koṭi* : est, n'est pas, les deux, ni l'un ni l'autre. Ce sont aussi les quatre valeurs de la logique de Belnap, que Priest (2010) utilise pour formaliser la catuṣkoṭi.

- l'**Advaita** *occupe* le quatrième coin pour le monde : `P-R(%-B)` ;
- le **jaïnisme** *distribue* les coins selon les points de vue : `X(?-B)(?!-B)(?%-B)` ;
- **Nāgārjuna** *rejette* les quatre. La notation n'a pas de cinquième état, et Priest doit lui aussi en ajouter un pour l'ineffable ;
- les **cyniques**, puis les stoïciens, occupent le quatrième coin *pour la valeur* : `E%-V`, ce qui est entre vertu et vice n'est ni bien ni mal (VI 105).

Ce dernier rapprochement n'était pas cherché. L'*adiaphoron* grec et le « ni réel ni irréel » de l'Advaita sont la même modalité, appliquée l'une au bien, l'autre à l'être.

### 4.4 Symétries : Parménide et l'Advaita

Le groupe d'automorphismes d'une formule mesure ce que la thèse laisse interchangeable.

- `B-U` (« l'être est un ») a un groupe trivial ; `U-B` est un isomère distinct.
- `B#U` est invariant par échange.
- Avec le fragment 3, Parménide donne `K#B#U` : un triangle d'identités, de symétrie S₃, sur {penser, être, un}.
- L'Advaita donne `S#B#U` : même triangle, même groupe, sur {soi, être, un}.

Les deux monismes sont **isomorphes comme graphes** et diffèrent par l'étiquette d'un seul sommet : `K` contre `S`. Réserve : la lecture identitaire du fragment 3 est contestée ; avec une lecture plus faible, la symétrie de Parménide tombe à Z₂ et l'isomorphie disparaît.

### 4.5 Rencontres imprévues

- **Autarkeia et svabhāva.** Le sage cynique est `S(!~E)`. La « nature propre » que Nāgārjuna refuse à toute chose est `N(!~*)`. Même motif `(!~…)` : le cynique revendique pour lui l'indépendance que le Madhyamaka nie universellement.
- **Stoïcisme et Sartre.** `A(=N)` contre `A^N` : même paire d'atomes, liaison inversée.
- **Platon et Aristote.** `X:I(!~X)` contre `X-I(~X)` : une paire minimale.
- **Cogito et ubuntu.** `S-K>>S-B` contre `S-B(~O)`.
- **Motif apophatique** `★(!-L)` ou `★(!-B)` : le Dao, l'Un de Plotin.

### 4.6 Une case vide, et son occupant

Le squelette de conformité admet la combinaison « agir selon la convention, *sans* affirmer qu'elle est bonne », soit `S(%-K)-A(=C)`. Aucune ligne du tableau ne la porte. Or c'est la règle de vie de Sextus Empiricus : suivre les lois et coutumes sans opinion. Un seul exemple ne prouve rien, mais il indique le test à systématiser : énumérer les formules bien formées voisines du corpus, et chercher si l'histoire les a habitées.

---

## 5. Mise à l'épreuve : Diogène Laërce, livre VI

### 5.1 Protocole

Le livre VI (Antisthène, Diogène, Cratès et leurs élèves) a été annoté en entier, section par section, dans l'ordre. Texte grec et traduction de R. D. Hicks, édition Perseus (CC BY-SA 4.0). Chaque passage porte sa référence, la phrase grecque, sa traduction, le locuteur, la source citée, le genre, la force, une ou plusieurs lectures avec un niveau de confiance, et les lacunes de notation rencontrées. Tout ce que l'alphabet ne savait pas dire a été noté entre crochets, puis compté.

| Mesure | Valeur |
|---|---|
| Sections | 105, dont 92 avec au moins un passage annoté |
| Phrases grecques | 828, dont 342 couvertes |
| Passages | 229 (115 chries, 65 dits, 37 énoncés doctrinaux, 7 pratiques, 5 arguments) |
| Formules | 233 (59 en confiance haute, 143 moyenne, 31 basse) |
| Passages à lectures concurrentes | 9 |
| Passages sans formule possible | 6 |

Les sections sans passage sont des catalogues, des homonymes et de la biographie. Ailleurs, les phrases non couvertes sont du récit ou des traits d'esprit sans thèse dégagée : ce tri est un jugement de l'annotateur.

### 5.2 Ce que l'épreuve a fait à l'alphabet

**L'alphabet initial était taillé pour la métaphysique.** Une dizaine de lettres portent presque tout : `S` (94 passages), `V` (62), `A` (43), `G` (40), `W` (27), `C` (25). Quatre ne servent jamais : `M`, `U`, `P`, `Y`. Elles ne sont pas inutiles ; ce livre ne parle ni de l'un ni de libération.

**Onze notions manquantes revenaient dans plus de dix passages chacune.** Elles sont devenues les atomes à deux lettres du § 2.2 : `Vu` (22), `Lx` (20), `Re` (19), `Ri` (18), `Po` (18), `Nu` (14), `Be` (13), `Fo` (12), `Er` (11), `Ci` (11), `Ex` (11), plus `Na` (7) pour compléter la famille de `E`. Une douzaine d'autres restent entre crochets en attendant une seconde annotation : *typhos* (vanité), l'homme au sens normatif, la peine, le rite, l'amitié, la honte.

**Trois leçons.**

- L'atome `E` était trop gros. Il ne sert plus que dans 21 passages ; ses cinq espèces en occupent 65.
- Il manquait un second sujet. `Vu`, les gens ordinaires, est le plus fréquent des nouveaux atomes : la moitié des dits de Diogène opposent le sage aux autres.
- La liaison la plus caractéristique n'est pas la conformité (37 occurrences) mais la dépendance (157), presque toujours niée. L'éthique cynique s'écrit d'abord avec `!~`.

### 5.3 Une famille, des réactivités différentes

Les espèces de `E` occupent la même place dans les formules, mais le texte ne les traite pas de même :

| Espèce | Traitement dominant | Exemple |
|---|---|---|
| `Nu` nourriture | usage réglé sur le besoin | `S-A(-Nu)(=Be)` (VI 104) |
| `Lx` luxe | pas un mal en soi ; mauvais quand on le *recherche* ou qu'il rend dépendant | `Lx(~Po)-!V` (VI 57) |
| `Ri` richesse | sa recherche est source des maux | `W(-Ri)^!V` (VI 50) |
| `Re` réputation | à ne pas rechercher ; la mauvaise est même un bien | `!Re-V` (VI 11) |
| `Na` naissance | rejet net, ou redéfinition | `Na-!V` (VI 72), `Na#G` (VI 10) |

Un atome unique masquait cette gradation, qui va de l'indifférence au rejet.

### 5.4 Un débat d'interprétation : le sage mange-t-il des gâteaux ?

En VI 56, on demande à Diogène si les sages mangent des gâteaux ; il répond qu'ils en mangent comme les autres hommes. Deux lectures s'affrontent : un principe de simplicité (manger ce qui se trouve) ou un hédonisme cynique.

**Ce que le passage seul garantit.** La lecture minimale : `S-A-Lx.Lx!-!V`, le sage en mange, le gâteau n'est pas un mal. C'est la négation de la position R du § 4.2, rien de plus.

**Les deux lectures diffèrent par une liaison.**

| Lecture | Formule |
|---|---|
| Simplicité | `S(-A-Lx)(!-W-Lx)(!~Lx)` : il en mange, ne le recherche pas, n'en dépend pas |
| Hédoniste | `S-W-J.J-V` : il recherche le plaisir, qui est un bien |

Toute la question est dans `W` : accepter ou rechercher.

**Ce que le livre entier apporte.** Une troisième norme, que ni l'une ni l'autre lecture ne nommait : le besoin. `Be` apparaît dans 13 passages ; dans neuf, il sert de mesure à l'acte.

- Nourriture : Diogène demande du vin et des figues, mais refuse la jarre entière (VI 26) ; il a mangé sur l'agora parce qu'il y a eu faim (VI 58).
- Vin : il boit au cabaret comme on va chez le barbier (VI 66).
- Sexe : le soulager seul, en souhaitant que la faim cède aussi facilement (VI 46) ; pour une obole (VI 4) ; au bordel (VI 88).
- Don : « les dons des dieux ne sont pas à rejeter » (VI 66) a exactement la forme de la lecture minimale, `S-A-E.E!-!V`.
- Luxe : la table de Cratère est refusée pour la dépendance, pas pour elle-même (VI 57).

La lecture de simplicité gagne ainsi une formule plus précise : `S-A(-Lx)(=Be)`, user même du raffiné, à la mesure du besoin. Et la poursuite du plaisir est explicitement condamnée ailleurs : les amoureux « se rendent malheureux pour le plaisir » (VI 67), `S(-W-J)(~Er)>>S-!H`.

**Ce qui résiste.** Trois éléments vont contre une lecture purement sobre.

- **VI 55.** Diogène déjeune d'olives, on apporte un gâteau, et « ayant jeté » (ῥίψας, sans complément) il cite : « Étranger, écarte-toi du chemin des rois ». Hicks comprend qu'il jette le gâteau. Mais le trait suivant, « il fouetta une olive », maltraite l'olive : on peut comprendre qu'il jette l'olive pour faire place au gâteau. Les deux lectures sont au jeu de données, en confiance basse.
- Il se parfume les pieds (VI 39), et une source le dit toujours luisant d'onguents (VI 81).
- Le vin agréable est celui d'autrui (VI 54), sur le ton de la plaisanterie.

**Un point de grec.** En VI 56, πάντα peut être un neutre pluriel (« de tout ») ou un accusatif masculin accordé à πλακοῦντα (« toute sorte de gâteau », ainsi Hicks). La première lecture sert la simplicité, la seconde s'accommode mieux de l'hédonisme.

**Bilan.** La notation ne tranche pas. Elle montre que le débat n'oppose pas plaisir et refus : le texte a une troisième norme, et c'est celle qui revient le plus. Elle dit aussi quelle preuve déciderait : un passage où Diogène *recherche* un plaisir pour lui-même, soit une liaison `W` affirmée, non ironique, sans `Be`.

### 5.5 Ce que seul le parcours complet montre

- **Une objection interne, trois fois.** Socrate (VI 8), puis Platon (VI 26, VI 41) : l'autarcie exhibée dépend du regard d'autrui, `{S(!~E)}-[Typhos]`. Le texte la rapporte sans y répondre.
- **La valeur d'échange n'est pas la valeur d'usage.** Le prix de la statue contre celui de la farine (VI 35) et le livre de comptes de Cratès (VI 86) ont la même formule, `V(~C)!#V(~Be)`. C'est la « fausse monnaie » sous forme économique.
- **Des tensions rendues visibles.** La loi déclarée « chose policée » (VI 72) contre le rejet de la convention ; le vieillard sans ressources « misérable » (VI 51) contre l'autarcie ; la rougeur « couleur de la vertu » (VI 54) contre l'absence de honte ; la nature comme norme de genre (VI 65) contre « même vertu pour l'homme et la femme » (VI 12).

---

## 6. Le performatif

La moitié du livre VI est faite de chries : 115 passages sur 229. Une notation qui les perdrait perdrait le cynisme.

**Le catalyseur.** Dix-huit formules l'utilisent. L'enfant qui boit dans ses mains fait tomber une dépendance : `S~E>[enfant]>S(!~E)` (VI 37). Quelqu'un nie le mouvement, Diogène se lève et marche : `{Q!-B}>[marche]>Q-B` (VI 39). La lampe en plein jour : `Vu-[Anthropos]>[lampe]>Vu!-[Anthropos]` (VI 41). Le geste n'est ni prémisse ni conclusion ; il abaisse le coût de la transformation chez le témoin.

**La théorie cynique de la chrie.** Elle est dans le texte (VI 35) : comme le chef de chœur, Diogène donne le ton trop haut pour que les autres trouvent le ton juste. Soit `S-A(!=C)^{Vu-A(=N)}` : son excès produit leur mesure. L'outrance est un moyen, pas la norme. Cela rejoint l'écart entre norme dite et norme jouée du § 4.1 : la nature animale est peut-être le ton donné trop haut.

**La force illocutoire.** Le préfixe `|~` marque l'ironie : `|~ S-K-{S!-K}` pour Socrate. Dans le livre VI, il sert surtout à signaler qu'une lecture littérale est douteuse (le vin d'autrui, le syllogisme de la loi).

**Ce qui reste perdu.** Dix-huit passages gardent la mention « performatif » parmi leurs lacunes, dont dix malgré un catalyseur : le corps, le ton, la situation échappent. Cinq reposent sur un jeu de mots, hors de portée.

---

## 7. Limites

1. **Un seul annotateur**, qui est aussi l'auteur de la notation, et qui n'est pas helléniste. Les points de langue signalés sont à vérifier.
2. **Sous-détermination herméneutique.** Chaque formule tranche un débat. Le remède est de stocker les variantes : neuf passages en ont déjà. Le désaccord entre annotateurs n'est pas un bruit, c'est la donnée.
3. **Le tri des thèses** (342 phrases couvertes sur 828) n'est pas documenté passage par passage.
4. **Le biais par les atomes.** Les douze nouveaux atomes viennent d'un texte grec. Leur neutralité n'est pas établie ; seule l'annotation d'un corpus sanskrit ou chinois dira s'ils tiennent.
5. **Lacunes de la notation** relevées sur le livre VI : l'analogie (20 passages), le comparatif (8), la possession et la mise en commun (6), la quantification (4), le temps et l'âge (3).
6. **Forme canonique.** C'est une liste d'arêtes : deux graphes qui répètent un même atome peuvent recevoir la même chaîne.
7. **Homologie ou convergence.** Deux formules proches peuvent venir d'une filiation ou d'une convergence indépendante. La notation pose la question à l'historien, sans y répondre.
8. **Fausse précision.** Une formule a l'air exacte. Elle vaut comme prothèse de comparaison, non comme définition de la doctrine.

---

## 8. Programme de recherche

**Fait dans cette version** : grammaire et parseur ; annotation intégrale d'un livre ; extension de l'alphabet à partir des manques constatés.

**À faire.**

1. **Seconde annotation indépendante** du livre VI par un spécialiste, et mesure de l'accord par distance d'édition de graphe. C'est le préalable à tout le reste.
2. **Un second texte, d'une autre tradition** (par exemple un chapitre du *Zhuangzi* ou des *Yogasūtra*), pour voir quels atomes à deux lettres survivent au changement de langue.
3. **Apprendre les atomes.** Entraîner des autoencodeurs parcimonieux (Cunningham et al., 2023 ; Bricken et al., 2023) sur les activations d'un modèle de langue exposé à des corpus grecs, sanskrits et chinois, et chercher les traits partagés entre langues. Les fréquences du § 5.2 donnent une liste de candidats à retrouver.
4. **Liaisons manquantes** : préférence (comparatif), possession, et un dispositif pour l'analogie.
5. **Forme canonique** par numérotation à la Morgan (1965), empreintes de voisinage (Rogers & Hahn, 2010), et variante robuste à la SELFIES (Krenn et al., 2020) pour explorer les cases vides.
6. **La traduction comme foncteur.** Chaque tradition définit une catégorie : atomes pour objets, chemins de liaisons pour flèches. Dans l'esprit de Lawvere, chercher des paires adjointes entre traditions : le défaut d'isomorphie de l'unité mesure ce qui se perd à l'aller-retour.
7. **Symétries** : classer les doctrines par groupe d'automorphismes sur un corpus large.

---

## 9. Conclusion

La première version annonçait trois succès. L'épreuve d'un texte entier en a nuancé deux : le cynique ne se distingue pas du stoïcien par un atome, et il ne déclare pas la convention mauvaise. Elle en a confirmé un, le cœur commun de non-dépendance avec le jaïnisme, et en a ajouté d'autres : l'indifférent cynique et la quatrième case du tétralemme sont la même modalité ; le besoin est une norme à part entière ; l'objection de vanité est dans le texte lui-même.

Le résultat le plus utile est peut-être celui-là : la notation s'est laissé corriger. Une formule fausse se voit, se discute et se remplace, là où une impression de ressemblance ne se réfute pas. Elle ne remplace pas la lecture ; elle oblige à dire, pour chaque thèse, *ce qui est relié à quoi et comment*, et c'est quand deux lecteurs écrivent deux formules différentes pour la même phrase que le travail philosophique commence.

---

## Matériel associé

- `spiles.py` : parseur, validateur, similarité, recherche de motifs.
- `dl6_full.jsonl` : les 229 passages annotés du livre VI.
- `dl6_table.md` : les mêmes en table lisible.
- `README-dl6.md` : protocole et comptages détaillés.

---

## Références

- Austin, J. L. (1962). *How to Do Things with Words*. The William James Lectures delivered at Harvard University in 1955. Oxford : Clarendon Press.
- Banarescu, L., Bonial, C., Cai, S., Georgescu, M., Griffitt, K., Hermjakob, U., Knight, K., Koehn, P., Palmer, M. & Schneider, N. (2013). Abstract Meaning Representation for Sembanking. *Proceedings of the 7th Linguistic Annotation Workshop and Interoperability with Discourse*, 178–186. Sofia : ACL.
- Belnap, N. D. (1977). A useful four-valued logic. In J. M. Dunn & G. Epstein (dir.), *Modern Uses of Multiple-Valued Logic*, 5–37. Dordrecht : Reidel.
- Bemis, G. W. & Murcko, M. A. (1996). The properties of known drugs. 1. Molecular frameworks. *Journal of Medicinal Chemistry*, 39(15), 2887–2893.
- Benzmüller, C. & Woltzenlogel Paleo, B. (2014). Automating Gödel's ontological proof of God's existence with higher-order automated theorem provers. In *ECAI 2014*, Frontiers in Artificial Intelligence and Applications 263, 93–98. IOS Press.
- Béziau, J.-Y. (2012). The power of the hexagon. *Logica Universalis*, 6(1–2), 1–43.
- Blanché, R. (1966). *Structures intellectuelles. Essai sur l'organisation systématique des concepts*. Paris : Vrin.
- Bricken, T., Templeton, A., Batson, J. et al. (2023). Towards monosemanticity: decomposing language models with dictionary learning. *Transformer Circuits Thread*, 4 octobre 2023.
- Cassin, B. (dir.) (2004). *Vocabulaire européen des philosophies. Dictionnaire des intraduisibles*. Paris : Seuil / Le Robert.
- Cunningham, H., Ewart, A., Riggs, L., Huben, R. & Sharkey, L. (2023). Sparse autoencoders find highly interpretable features in language models. arXiv:2309.08600 (publié à ICLR 2024).
- Diogène Laërce. *Vies et doctrines des philosophes illustres*, livre VI. Texte grec et traduction anglaise de R. D. Hicks (Loeb Classical Library, 1925), édition numérique du Perseus Digital Library, `urn:cts:greekLit:tlg0004.tlg001`, CC BY-SA 4.0.
- Inhelder, B. & Piaget, J. (1955). *De la logique de l'enfant à la logique de l'adolescent. Essai sur la construction des structures opératoires formelles*. Paris : PUF.
- Kahn, C. H. (1973). *The Verb 'Be' in Ancient Greek*. Dordrecht : Reidel (rééd. avec nouvelle introduction, Hackett, 2003).
- Krenn, M., Häse, F., Nigam, A., Friederich, P. & Aspuru-Guzik, A. (2020). Self-referencing embedded strings (SELFIES): a 100% robust molecular string representation. *Machine Learning: Science and Technology*, 1(4), 045024.
- Lawvere, F. W. (1969). Adjointness in foundations. *Dialectica*, 23, 281–296 (rééd. *Reprints in Theory and Applications of Categories*, 16, 2006, 1–16).
- Morgan, H. L. (1965). The generation of a unique machine description for chemical structures — a technique developed at Chemical Abstracts Service. *Journal of Chemical Documentation*, 5(2), 107–113.
- Priest, G. (2010). The logic of the catuskoti. *Comparative Philosophy*, 1(2), 24–54.
- Rogers, D. & Hahn, M. (2010). Extended-connectivity fingerprints. *Journal of Chemical Information and Modeling*, 50(5), 742–754.
- Sextus Empiricus. *Esquisses pyrrhoniennes*, livre I.
- Smolensky, P. (1990). Tensor product variable binding and the representation of symbolic structures in connectionist systems. *Artificial Intelligence*, 46(1–2), 159–216.
- Sowa, J. F. (1984). *Conceptual Structures: Information Processing in Mind and Machine*. Reading (Mass.) : Addison-Wesley.
- Weininger, D. (1988). SMILES, a chemical language and information system. 1. Introduction to methodology and encoding rules. *Journal of Chemical Information and Computer Sciences*, 28(1), 31–36.
- Wierzbicka, A. (1996). *Semantics: Primes and Universals*. Oxford : Oxford University Press.

*Références vérifiées en ligne le 8 décembre 2026. Les sources antiques sont citées par livre et section.*
