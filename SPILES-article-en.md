# SPILES: a linear graph notation for comparing the structure of theses across traditions

*Position paper, version 2 — December 2026. Revised after a full annotation of Diogenes Laertius, book VI.*

DOI: [10.5281/zenodo.24978387](https://doi.org/10.5281/zenodo.24978387) · Repository: <https://github.com/l0d0v1c/SPILES>

---

## Abstract

We propose to represent a philosophical thesis as a molecule: a graph of conceptual primitives (atoms) joined by typed relations (bonds), serialized as a character string on the model of the chemists' SMILES notation. The notation, called **SPILES** (Simplified Philosophical Input Line Entry System, on the model of the SMILES acronym), borrows seven devices from cheminformatics: valence, bond order, branching, isotopes, isomerism, catalysed reactions and substructure search. A comparative table of 51 theses (Greek, Indian, Chinese, Islamic, African, modern) illustrates its use. The notation is then tested on a whole text: the 105 sections of book VI of Diogenes Laertius, giving 229 passages and 233 formulas validated by a parser. Results: (1) five shared "scaffolds" cut across traditions; (2) the Klein four-group acts on formulas and recovers the square of opposition, and four bond modalities recover the tetralemma, whose fourth corner coincides with the Cynics' *indifferent*; (3) the whole-text test corrected two formulas of the first version, forced twelve new atoms, and brought out a norm, need, that the initial alphabet could not write. The annotation is still the work of a single reader and has not been reviewed: the formulas are reading hypotheses.

**Keywords**: SPILES, comparative philosophy, knowledge representation, typed graphs, SMILES, semantic primes, logical oppositions, catuṣkoṭi, Cynicism, Diogenes Laertius.

---

## 1. Introduction

### 1.1 The problem

Comparing Greek Cynicism with Jain asceticism, Parmenides with Śaṅkara, Berkeley with Yogācāra: the exercise is old, and it always runs into the same difficulty. Either we compare *words* (physis and prakṛti, logos and dao) and collide with the untranslatables (Cassin, 2004). Or we compare *impressions of resemblance*, with no criterion for saying when two doctrines have "the same form".

### 1.2 Why not a latent space

Vector embeddings give a measure of proximity, but a vector is, to a first approximation, a sum: "being is the one" and "the one is being" use the same ingredients and land in the same place. A thesis, however, is a *structure*: what is subject, what is predicate, what depends on what. Structures can be encoded in vectors, but only with an explicit mechanism binding roles to fillers (Smolensky, 1990). We may as well write the graph down directly.

### 1.3 The chemical analogy

Chemistry met the same problem and solved it twice. The molecular formula (C₂H₆O) does not distinguish ethanol from dimethyl ether; the structural formula does. And SMILES (Weininger, 1988) makes that structural formula *linear*, hence writable, comparable and computable.

Our wager: a thesis has a structural formula, and the history of philosophy is in part a chemistry of substitutions, isomerizations and reactions. Hence the name, SPILES, modelled on SMILES. By a happy accident, a *spile* is the small spout driven into a tree or a cask to draw off what is inside.

### 1.4 Foundations

- **Kahn (1973)** shows that the verb *einai* layers several uses (copulative, existential, veridical): the argument for *typing the bonds*.
- **Wierzbicka (1996)** defends the existence of universal semantic primes: the argument for a small *alphabet of atoms*.
- **Piaget** (the INRC group), **Blanché (1966)** and **Béziau (2012)** provide a geometry of oppositions: the algebra of *transformations* of a formula.
- **Priest (2010)** formalizes the Buddhist tetralemma in a four-valued logic close to Belnap's (1977): the model for *bond modalities*.
- **Lawvere (1969)** treats logical relations as adjunctions between categories: the framework for thinking about *translation* between traditions.
- **AMR** (Banarescu et al., 2013) and conceptual graphs (Sowa, 1984) are the project's linguistic cousins; computational metaphysics (Benzmüller & Woltzenlogel Paleo, 2014) is its logical cousin.

### 1.5 What changes in this version

The first version rested on forty chosen theses. This one adds the test of a text taken whole, without selection (§ 5). Three claims of the first version did not survive it and are corrected: the Cynic / Stoic opposition by animal versus rational nature, the formula for "defacing the currency", and the sufficiency of the alphabet.

---

## 2. The SPILES notation

### 2.1 One-letter atoms

| Atom | Primitive | Atom | Primitive |
|---|---|---|---|
| `S` | subject, self, the sage | `B` | being |
| `A` | acting | `U` | one |
| `N` | nature | `P` | plurality, the many |
| `C` | convention | `T` | the whole, world |
| `E` | external goods (generic) | `D` | the divine, absolute |
| `V` | good, value | `I` | form, idea |
| `L` | logos, reason | `K` | knowing, thinking |
| `Z` | animality | `Q` | becoming |
| `M` | liberation | `R` | appearing, phenomenon |
| `W` | desire, will | `X` | a (particular) thing |
| `J` | pleasure | `O` | the other |
| `F` | suffering | `Y` | duty, law |
| `G` | virtue | `H` | happiness |

All 26 capitals are taken. `G` and `H` were added in the first sections of book VI.

### 2.2 Two-letter atoms

Like `Cl` or `Br` in chemistry: a capital followed by a lowercase letter. These twelve atoms come from the test of § 5: they are the notions missing from the alphabet that recurred most often. The codes are French mnemonics.

| Atom | Primitive | Atom | Primitive |
|---|---|---|---|
| `Vu` | the common run, ordinary people | `Po` | power, the powerful |
| `Nu` | ordinary food | `Be` | need, use |
| `Lx` | luxury, refinement | `Fo` | fortune, chance |
| `Ri` | wealth | `Er` | erotic desire |
| `Re` | reputation, opinion | `Ci` | city |
| `Na` | birth | `Ex` | training, exercise |

`Nu`, `Lx`, `Ri`, `Re` and `Na` form the **family of `E`**: they are the species of external goods. `E` remains available when the text speaks of external goods in general. Like the halogens, members of a family occupy the same place in formulas without having the same reactivity (§ 5.3).

### 2.3 Special atoms

- `*`: generic atom ("anything"), taken from SMARTS.
- `[Name]`: an atom proper to one tradition, or still provisional, in brackets: `[Dao]`, `[Typhos]`.
- `[xx.N]`: **isotope**. Same place in the table, different mass: `[gr.N]` physis, `[sk.N]` prakṛti, `[zh.N]` ziran. The isotope does not solve the Greek bias: it makes it visible in the formula.
- `{φ}`: a whole thesis taken as an object (nominalization).
- Digit suffix (`S1 … S1`): **coreference** label, for reflexivity.

### 2.4 Bonds

A bond is read left to right. All are directed except `#`.

| Bond | Relation | Reading of `a ∘ b` |
|---|---|---|
| `-` | predication (default if omitted) | a is b |
| `=` | conformity | a takes b as its rule |
| `#` | identity (symmetric) | a is none other than b |
| `~` | dependence | a depends on b |
| `:` | participation | a participates in b |
| `^` | production, grounding | a produces or grounds b |

"Bond order" rises with ontological commitment: to predicate, to conform, to be identical. The `:` bond reuses the sign of the aromatic bond, where electrons are shared without belonging to one atom: a fair image of *methexis*.

### 2.5 Modalities

| Prefix | Value | Example |
|---|---|---|
| (none) | affirmed | `X-B` |
| `!` | denied | `X!-B` |
| `&` | affirmed and denied | `X&-B` |
| `%` | neither affirmed nor denied | `X%-B` |
| `?` | from a standpoint | `X?-B` |

A `!` placed before an **atom** is term negation: `J-!V`, "pleasure is an evil". Placed before a **bond**, it is propositional negation: `J!-V`, "pleasure is not a good". The distinction is Aristotelian, and it gives the Klein group (§ 4.2).

### 2.6 Branching, juxtaposition, reaction

- `a(∘b)(∘c)`: b and c attach to a. `a∘b∘c`: c attaches to b. A branch always attaches to the atom immediately before it.
- `φ.ψ`: two fragments set side by side, unbonded.
- `φ>>ψ`: φ leads to ψ, or turns into ψ. The dot binds tighter than the arrow.
- `φ>[χ]>ψ`: **catalysed** reaction. SMILES places agents between the two angle brackets; we place the **performative act** there: gesture, chreia, kōan, Socratic question. The catalyst does not enter the product and is not a proposition.
- **Force** prefix: `|-` assertion, `|!` injunction, `|?` question, `|~` irony.

### 2.7 Valence

The verbal atoms `A`, `K`, `W` are bivalent: agent on the left, object or norm on the right (`S-K-R`: the subject knows the phenomenon). A valence left open flags an incomplete thesis.

### 2.8 Grammar and tool

```
thesis    ::= fragment ( '.' fragment )*
reaction  ::= force? thesis ( '>>' thesis | '>[' act ']>' thesis )*
fragment  ::= node ( bond? ( node | branch ) )*
branch    ::= '(' bond? fragment ')'
node      ::= '!'? ( ATOM | '*' | '[' (TRAD '.')? NAME ']' | '{' thesis '}' ) DIGIT?
ATOM      ::= UPPERCASE lowercase?
bond      ::= modality* type
type      ::= '-' | '=' | '#' | '~' | ':' | '^'
modality  ::= '!' | '&' | '%' | '?'
force     ::= '|-' | '|!' | '|?' | '|~'
```

A parser (`spiles.py`, Python, standard library) implements this grammar, checks atoms and valences, and computes an edge-list canonical form, a Tanimoto similarity and a motif search. Every formula in this paper and in the dataset passes the parser.

---

## 3. Comparative table: 51 theses

Each formula is a *reading hypothesis*. A thesis often admits several defensible transcriptions; we call them **tautomers**.

### 3.1 Greek and Hellenistic world

Rows 10 to 18 come from the annotation of book VI (§ 5), with the reference.

| # | Thesis | Formula | Reading |
|---|---|---|---|
| 1 | Parmenides, being is one | `B#U(!-Q)(!-P)` | being is none other than the one, with no becoming and no plurality |
| 2 | Parmenides, fr. 3 | `K#B` | thinking and being are the same |
| 3 | Heraclitus | `T-Q(=L)` | everything becomes, and that becoming follows the logos |
| 4 | Protagoras | `X-B(~S)` | the being of things depends on the subject |
| 5 | Socrates | `S-K-{S!-K}` | I know that I do not know |
| 6 | Plato, separate forms | `X:I(!~X)` | the thing participates in a form that does not depend on it |
| 7 | Plato, the Good | `V^B` | the good grounds being |
| 8 | Aristotle, immanent form | `X-I(~X)` | the thing has a form that depends on it |
| 9 | Aristotle, eudaimonia | `V#A(=L)` | the good is activity ruled by reason |
| 10 | Antisthenes, pleasure (VI 3) | `J-!V` | pleasure is an evil |
| 11 | Cynicism, the stated norm (VI 38) | `S-A(=N)(!=C)(=L)` | act according to nature and reason, against convention |
| 12 | Cynicism, the enacted norm (VI 22, 34, 60) | `S-A(=N(Z))` | act as an animal: the mouse, raw meat, the dog |
| 13 | Cynicism, autarkeia (VI 11) | `S(!~E)` | the sage does not depend on external goods |
| 14 | Cynicism, defacing the currency (VI 71) | `C-V>[chreia]>C!-V.N-V` | grant convention none of the weight granted to nature |
| 15 | Cynicism, need (VI 58, 104) | `S-A(=Be)` | take need as the rule of action |
| 16 | Cynicism, the indifferents (VI 105) | `E%-V` | external goods are neither a good nor an evil |
| 17 | Cynicism, pleasure as product (VI 71) | `S(!-W-J)>[training]>J` | not seeking pleasure, once trained, yields it |
| 18 | Cynicism, cosmopolitanism (VI 63) | `S:T(!:Ci)` | to have a share in the world, not in a city |
| 19 | Stoicism, *kata physin* | `S-A(=N(L))` | act according to rational nature |
| 20 | Epicurus | `V#J(#!F)` | the good is pleasure, which is absence of suffering |
| 21 | Pyrrhonism | `S(%-K)>>S(!-F)` | neither affirm nor deny, hence freedom from disturbance |
| 22 | Plotinus | `U(!-B)^B^P` | the One, beyond being, produces being, which produces the many |

### 3.2 India

| # | Thesis | Formula | Reading |
|---|---|---|---|
| 23 | Advaita Vedānta | `S#B(#U).P-R(%-B)` | the self is the one being; the many is an appearance, neither real nor unreal |
| 24 | Buddhism, anātman | `*(!-S)` | nothing is a self |
| 25 | Buddhism, dependent origination | `*~*` | everything depends on something else |
| 26 | Buddhism, four truths | `F~W.S(!-W)>>S(!-F)>>M` | suffering depends on craving; no craving, no suffering, liberation |
| 27 | Nāgārjuna, emptiness | `*!-N(!~*)` | nothing has an independent nature |
| 28 | Yogācāra | `*#R(~K)` | everything is only representation, dependent on cognition |
| 29 | Jainism, aparigraha | `S(!~E)>>M` | non-possession leads to liberation |
| 30 | Jainism, syādvāda | `X(?-B)(?!-B)(?%-B)` | from one standpoint it is, from another it is not, from another it is inexpressible |
| 31 | Sāṃkhya | `S-K-{S!#[sk.N]}>>M` | knowing that the self is not prakṛti liberates |
| 32 | Gītā, action without fruit | `S-A(!~E)>>M` | action detached from its results liberates |

### 3.3 China

| # | Thesis | Formula | Reading |
|---|---|---|---|
| 33 | Confucius, ritual | `S-A(=C)>>V` | action ruled by ritual produces virtue |
| 34 | Mengzi | `N(S)-V` | human nature is good |
| 35 | Xunzi | `N(S)-!V.C^V` | human nature is bad; artifice produces the good |
| 36 | Daoism, wuwei | `S-!A(=[zh.N])(!=C)` | non-action following the spontaneous, against convention |
| 37 | Daoism, the unsayable | `[Dao](!-L)` | the dao cannot be said |

### 3.4 Islamic world and Africa

| # | Thesis | Formula | Reading |
|---|---|---|---|
| 38 | Ibn ʿArabī, unity of being | `D#B(#U).P-R(~D)` | God is the one being; the many is dependent manifestation |
| 39 | Ubuntu | `S-B(~O)` | I am through others |

### 3.5 Moderns and contemporaries

| # | Thesis | Formula | Reading |
|---|---|---|---|
| 40 | Descartes, cogito | `S-K>>S-B` | I think, therefore I am |
| 41 | Spinoza | `D#N(#U).P~D` | God, that is nature, one substance; the modes depend on it |
| 42 | Berkeley | `B#R(~S)` | to be is to be perceived |
| 43 | Hume | `B!^Y` | is does not ground ought |
| 44 | Kant, limit of knowledge | `S(-K-R)(!-K-X(!~S))` | we know the phenomenon, not the thing independent of the subject |
| 45 | Kant, imperative | `S-A(=Y(~L)(!~W))` | act according to a law that depends on reason, not on desire |
| 46 | Hegel, opening of the Logic | `B.!B>>Q` | being and nothing pass into becoming |
| 47 | Schopenhauer | `T#W.W^F.S(!-W)>>M` | the world is will; will produces suffering; its negation liberates |
| 48 | Nietzsche, revaluation | `C-V>>C-!V>>W^V` | received values overturned, then the will posits value |
| 49 | Marx | `K~B(O)` | consciousness depends on social being |
| 50 | Utilitarianism | `V#J(-*)` | the good is pleasure, anyone's |
| 51 | Sartre | `S(-B)(!~N).A^N` | the subject exists with no prior nature; acting produces the nature |

---

## 4. Comparative results

### 4.1 Five cross-traditional scaffolds

In medicinal chemistry, one strips the substituents to keep the scaffold shared by a family (Bemis & Murcko, 1996). The same move yields five families here. `★` marks the variable position.

**a) The conformity scaffold: `S-A(=★)`**

| Doctrine | Substituent at `★` | Particularity |
|---|---|---|
| Cynicism, stated | `N` and `L` | plus a branch `(!=C)` |
| Cynicism, enacted | `N(Z)` | practice, never statement |
| Cynicism, measure | `Be` | need as the norm |
| Stoicism | `N(L)` | |
| Daoism | `[zh.N]` | negated acting (`!A`), plus `(!=C)` |
| Confucianism | `C` | product `V` |
| Kant | `Y(~L)(!~W)` | |

Seven positions, one scaffold: *rule one's acting by some instance*.

**Correction.** The first version separated the Cynic from the Stoic by the substituent: animal nature versus rational nature. Book VI does not support that division. In his statements, Diogenes puts nature and reason on the same side (VI 24, VI 38), and the doxography calls the Cynic end identical to the Stoics' (VI 104). Animal nature does appear, but elsewhere: in what Diogenes *does* (VI 22, 34, 60). The difference between the two schools is therefore not an atom. It lies in the branch `(!=C)`, which the Stoic lacks, and in the gap between the stated norm and the enacted one.

**b) The soteriological scaffold: `★(!~E)>>M`**

The Cynic stops at `S(!~E)`; the Jain adds `>>M`. The Gītā moves the branch from the subject to the act: `S-A(!~E)>>M`. This is **positional isomerism**: same atoms, same bond, different point of attachment. It records the difference between renouncing *having* and renouncing the *fruits of acting*.

The Buddhist and Schopenhauerian branch (`S(!-W)>>…>>M`) has the same shape with `W` in place of `E`. The Schopenhauer / Buddhism kinship shows up as a near-identity of subgraphs.

**c) The monist scaffold: `★#B(#U)`**

| Doctrine | Fate of the many |
|---|---|
| Parmenides | `U(!-P)`: excluded |
| Advaita | `P-R(%-B)`: neither real nor unreal |
| Ibn ʿArabī | `P-R(~D)`: dependent manifestation |
| Spinoza | `P~D`: dependent modes |
| Plotinus | `B^P`: produced |

**d) The idealist scaffold: `★(~S)` or `★(~K)`**

Protagoras `X-B(~S)`, Berkeley `B#R(~S)`, Yogācāra `*#R(~K)`. Kant adds a negated fragment that *reserves* the inverse position: `X(!~S)`, the independent thing, under a negated knowledge bond.

**e) The revaluation operator: `C-V>>…`**

Cynicism and Nietzsche share the *form*: a reaction that starts from conventional value. The reaction notation confirms the reading of Cynicism as an operator on values rather than a system.

**Correction.** The first version gave both the same formula, `C-V>>C-!V`. The Greek of VI 71 is comparative: grant convention none of the weight granted to nature. The Cynic product is `C!-V.N-V`, not `C-!V`. Diogenes withdraws value from convention; Nietzsche overturns it, then adds a step (`>>W^V`). Same reactant, different products. Xunzi supplies the antithesis on the `C` branch: `C^V`, artifice as the *source* of the good.

### 4.2 The Klein group acts on formulas

Take a predication `a-b`. Three transformations:

- **N**: negate the bond → `a!-b`
- **R**: negate the term → `a-!b`
- **C**: both → `a!-!b`

With the identity **I**, they form the Klein four-group, the structure of Piaget's INRC group. Applied to pleasure, `J-V`, they sort four attested positions:

| Transformation | Formula | Position |
|---|---|---|
| I | `J-V` | pleasure is a good (hedonism) |
| R | `J-!V` | pleasure is an evil (Antisthenes, VI 3) |
| N | `J!-V` | pleasure is not a good |
| C | `J!-!V` | pleasure is not an evil |

I and R are contraries: both can be false. This is the decisive point for the debate of § 5.4: rejecting asceticism (denying R) does not establish hedonism (I). The conjunction of N and C is a fifth position, indifference, and it is the one the text attributes to the Cynics.

The Mengzi / Xunzi pair (`N(S)-V` / `N(S)-!V`) is an orbit under R. The extension to Blanché's hexagon and Béziau's n-oppositions remains to be done.

### 4.3 The four modalities, the tetralemma and the indifferent

The four states of a bond (affirmed, `!`, `&`, `%`) are the four *koṭi*: is, is not, both, neither. They are also the four values of Belnap's logic, which Priest (2010) uses to formalize the catuṣkoṭi.

- **Advaita** *occupies* the fourth corner for the world: `P-R(%-B)`;
- **Jainism** *distributes* the corners across standpoints: `X(?-B)(?!-B)(?%-B)`;
- **Nāgārjuna** *rejects* all four. The notation has no fifth state, and Priest too has to add one for the ineffable;
- the **Cynics**, and the Stoics after them, occupy the fourth corner *for value*: `E%-V`, what lies between virtue and vice is neither good nor bad (VI 105).

This last connection was not looked for. The Greek *adiaphoron* and Advaita's "neither real nor unreal" are the same modality, applied in one case to the good and in the other to being.

### 4.4 Symmetries: Parmenides and Advaita

The automorphism group of a formula measures what the thesis leaves interchangeable.

- `B-U` ("being is one") has a trivial group; `U-B` is a distinct isomer.
- `B#U` is invariant under exchange.
- With fragment 3, Parmenides gives `K#B#U`: a triangle of identities, with S₃ symmetry, on {thinking, being, one}.
- Advaita gives `S#B#U`: same triangle, same group, on {self, being, one}.

The two monisms are **isomorphic as graphs** and differ in the label of a single vertex: `K` versus `S`. Caveat: the identity reading of fragment 3 is contested; on a weaker reading, Parmenides' symmetry drops to Z₂ and the isomorphism disappears.

### 4.5 Unplanned encounters

- **Autarkeia and svabhāva.** The Cynic sage is `S(!~E)`. The "own-nature" that Nāgārjuna denies to everything is `N(!~*)`. Same motif `(!~…)`: the Cynic claims for himself the independence that Madhyamaka denies universally.
- **Stoicism and Sartre.** `A(=N)` versus `A^N`: same pair of atoms, bond inverted.
- **Plato and Aristotle.** `X:I(!~X)` versus `X-I(~X)`: a minimal pair.
- **Cogito and ubuntu.** `S-K>>S-B` versus `S-B(~O)`.
- **Apophatic motif** `★(!-L)` or `★(!-B)`: the Dao, Plotinus' One.

### 4.6 An empty slot, and its occupant

The conformity scaffold admits the combination "act according to convention, *without* affirming that it is good", i.e. `S(%-K)-A(=C)`. No row of the table carries it. Yet it is Sextus Empiricus' rule of life: follow laws and customs without opinion. One example proves nothing, but it shows the test to systematize: enumerate the well-formed formulas neighbouring the corpus, and check whether history has inhabited them.

---

## 5. The test: Diogenes Laertius, book VI

### 5.1 Protocol

Book VI (Antisthenes, Diogenes, Crates and their pupils) was annotated in full, section by section, in order. Greek text and R. D. Hicks's translation, Perseus edition (CC BY-SA 4.0). Each passage carries its reference, the Greek sentence, its translation, the speaker, the source cited, the genre, the force, one or more readings with a confidence level, and the gaps in the notation that were met. Everything the alphabet could not say was written in brackets, then counted.

| Measure | Value |
|---|---|
| Sections | 105, of which 92 with at least one annotated passage |
| Greek sentences | 828, of which 342 covered |
| Passages | 229 (115 chreiai, 65 sayings, 37 doctrinal statements, 7 practices, 5 arguments) |
| Formulas | 233 (59 high confidence, 143 medium, 31 low) |
| Passages with competing readings | 9 |
| Passages with no possible formula | 6 |

The sections without a passage are catalogues, homonyms and biography. Elsewhere, uncovered sentences are narrative or witticisms with no thesis extracted: that sorting is the annotator's judgement.

### 5.2 What the test did to the alphabet

**The initial alphabet was cut for metaphysics.** About ten letters carry almost everything: `S` (94 passages), `V` (62), `A` (43), `G` (40), `W` (27), `C` (25). Four are never used: `M`, `U`, `P`, `Y`. They are not useless; this book speaks neither of the one nor of liberation.

**Eleven missing notions each recurred in more than ten passages.** They became the two-letter atoms of § 2.2: `Vu` (22), `Lx` (20), `Re` (19), `Ri` (18), `Po` (18), `Nu` (14), `Be` (13), `Fo` (12), `Er` (11), `Ci` (11), `Ex` (11), plus `Na` (7) to complete the family of `E`. A dozen others stay in brackets pending a second annotation: *typhos* (vanity), man in the normative sense, toil, rite, friendship, shame.

**Three lessons.**

- The atom `E` was too big. It now serves in only 21 passages; its five species occupy 65.
- A second subject was missing. `Vu`, ordinary people, is the most frequent of the new atoms: half of Diogenes' sayings set the sage against the rest.
- The most characteristic bond is not conformity (37 occurrences) but dependence (157), almost always negated. Cynic ethics is written first of all with `!~`.

### 5.3 One family, different reactivities

The species of `E` occupy the same place in formulas, but the text does not treat them alike:

| Species | Dominant treatment | Example |
|---|---|---|
| `Nu` food | use ruled by need | `S-A(-Nu)(=Be)` (VI 104) |
| `Lx` luxury | not an evil in itself; bad when *sought* or when it makes one dependent | `Lx(~Po)-!V` (VI 57) |
| `Ri` wealth | seeking it is the source of evils | `W(-Ri)^!V` (VI 50) |
| `Re` reputation | not to be sought; ill repute is even a good | `!Re-V` (VI 11) |
| `Na` birth | flat rejection, or redefinition | `Na-!V` (VI 72), `Na#G` (VI 10) |

A single atom hid this gradation, which runs from indifference to rejection.

### 5.4 An interpretive debate: does the sage eat cakes?

In VI 56, Diogenes is asked whether the wise eat cakes; he answers that they do, like other men. Two readings compete: a principle of simplicity (eat what is at hand) or a Cynic hedonism.

**What the passage alone guarantees.** The minimal reading: `S-A-Lx.Lx!-!V`, the sage eats them, the cake is not an evil. That is the denial of position R of § 4.2, nothing more.

**The two readings differ by one bond.**

| Reading | Formula |
|---|---|
| Simplicity | `S(-A-Lx)(!-W-Lx)(!~Lx)`: he eats it, does not seek it, does not depend on it |
| Hedonist | `S-W-J.J-V`: he seeks pleasure, which is a good |

The whole question is in `W`: accepting or seeking.

**What the whole book adds.** A third norm, which neither reading named: need. `Be` appears in 13 passages; in nine, it serves as the measure of the act.

- Food: Diogenes asks for wine and figs but refuses the whole jar (VI 26); he ate in the marketplace because that is where he was hungry (VI 58).
- Wine: he drinks in a tavern as one goes to the barber's (VI 66).
- Sex: relieving it alone, wishing hunger gave way as easily (VI 46); for an obol (VI 4); at the brothel (VI 88).
- Gifts: "the gods' gifts are not to be spurned" (VI 66) has exactly the form of the minimal reading, `S-A-E.E!-!V`.
- Luxury: Craterus' table is refused for the dependence, not for itself (VI 57).

The simplicity reading thus gains a more precise formula: `S-A(-Lx)(=Be)`, use even what is refined, to the measure of need. And the pursuit of pleasure is explicitly condemned elsewhere: lovers "come to grief for pleasure" (VI 67), `S(-W-J)(~Er)>>S-!H`.

**What resists.** Three items go against a purely sober reading.

- **VI 55.** Diogenes is breakfasting on olives, a cake is brought in, and "having thrown" (ῥίψας, no object) he quotes: "Stranger, make way for kings". Hicks takes it that he throws the cake away. But the next quip, "he lashed an olive", mistreats the olive: one can take it that he throws the olive to make room for the cake. Both readings are in the dataset, at low confidence.
- He perfumes his feet (VI 39), and one source says he always looked sleek from unguents (VI 81).
- The pleasant wine is other people's (VI 54), said as a joke.

**A point of Greek.** In VI 56, πάντα can be a neuter plural ("everything") or a masculine accusative agreeing with πλακοῦντα ("every kind of cake", as Hicks has it). The first reading serves simplicity; the second sits more easily with hedonism.

**Outcome.** The notation does not settle it. It shows that the debate is not between pleasure and refusal: the text has a third norm, and it is the one that recurs most. It also says what evidence would decide: a passage where Diogenes *seeks* a pleasure for its own sake, that is, an affirmed `W` bond, not ironic, with no `Be`.

### 5.5 What only the full pass shows

- **An internal objection, three times.** Socrates (VI 8), then Plato (VI 26, VI 41): displayed self-sufficiency depends on other people's gaze, `{S(!~E)}-[Typhos]`. The text reports it without answering.
- **Exchange value is not use value.** The price of the statue against that of barley meal (VI 35) and Crates' account book (VI 86) have the same formula, `V(~C)!#V(~Be)`. This is "defacing the currency" in economic form.
- **Tensions made visible.** Law declared "a civilized thing" (VI 72) against the rejection of convention; the destitute old man "wretched" (VI 51) against self-sufficiency; the blush "the colour of virtue" (VI 54) against shamelessness; nature as a gender norm (VI 65) against "the same virtue for men and women" (VI 12).

---

## 6. The performative

Half of book VI is made of chreiai: 115 passages out of 229. A notation that lost them would lose Cynicism.

**The catalyst.** Eighteen formulas use it. The child drinking from his hands brings down a dependence: `S~E>[child]>S(!~E)` (VI 37). Someone denies motion; Diogenes gets up and walks: `{Q!-B}>[walking]>Q-B` (VI 39). The lamp in broad daylight: `Vu-[Anthropos]>[lamp]>Vu!-[Anthropos]` (VI 41). The gesture is neither premise nor conclusion; it lowers the cost of the transformation in the witness.

**The Cynic theory of the chreia.** It is in the text (VI 35): like the chorus trainer, Diogenes sets the note too high so that the others find the right one. That is `S-A(!=C)^{Vu-A(=N)}`: his excess produces their measure. Outrage is a means, not the norm. This meets the gap between stated and enacted norm of § 4.1: animal nature may be the note set too high.

**Illocutionary force.** The prefix `|~` marks irony: `|~ S-K-{S!-K}` for Socrates. In book VI it mostly signals that a literal reading is doubtful (other people's wine, the syllogism about law).

**What remains lost.** Eighteen passages still carry "performative" among their gaps, ten of them despite a catalyst: the body, the tone, the situation escape. Five rest on a pun, out of reach.

---

## 7. Limitations

1. **A single annotator**, who is also the author of the notation, and who is not a Hellenist. The points of language flagged need checking.
2. **Hermeneutic underdetermination.** Each formula settles a debate. The remedy is to store the variants: nine passages already have them. Disagreement between annotators is not noise; it is the data.
3. **The sorting of theses** (342 sentences covered out of 828) is not documented passage by passage.
4. **Bias through the atoms.** The twelve new atoms come from a Greek text. Their neutrality is not established; only the annotation of a Sanskrit or Chinese corpus will tell whether they hold.
5. **Gaps in the notation** found on book VI: analogy (20 passages), the comparative (8), possession and holding in common (6), quantification (4), time and age (3).
6. **Canonical form.** It is an edge list: two graphs that repeat the same atom can receive the same string.
7. **Homology or convergence.** Two close formulas may come from filiation or from independent convergence. The notation puts the question to the historian without answering it.
8. **False precision.** A formula looks exact. It is worth something as a prosthesis for comparison, not as a definition of the doctrine.

---

## 8. Research programme

**Done in this version**: grammar and parser; full annotation of one book; extension of the alphabet from the gaps observed.

**To do.**

1. **A second, independent annotation** of book VI by a specialist, with agreement measured by graph edit distance. This comes before everything else.
2. **A second text, from another tradition** (for instance a chapter of the *Zhuangzi* or of the *Yogasūtra*), to see which two-letter atoms survive the change of language.
3. **Learning the atoms.** Train sparse autoencoders (Cunningham et al., 2023; Bricken et al., 2023) on the activations of a language model exposed to Greek, Sanskrit and Chinese corpora, and look for features shared across languages. The frequencies of § 5.2 give a list of candidates to recover.
4. **Missing bonds**: preference (the comparative), possession, and a device for analogy.
5. **Canonical form** by Morgan-style numbering (1965), neighbourhood fingerprints (Rogers & Hahn, 2010), and a robust variant in the manner of SELFIES (Krenn et al., 2020) to explore the empty slots.
6. **Translation as a functor.** Each tradition defines a category: atoms as objects, paths of bonds as arrows. In the spirit of Lawvere, look for adjoint pairs between traditions: the failure of the unit to be an isomorphism measures what is lost on the round trip.
7. **Symmetries**: classify doctrines by automorphism group over a large corpus.

---

## 9. Conclusion

The first version announced three successes. The test of a whole text qualified two of them: the Cynic is not separated from the Stoic by one atom, and he does not declare convention bad. It confirmed one, the shared core of non-dependence with Jainism, and added others: the Cynic indifferent and the fourth corner of the tetralemma are the same modality; need is a norm in its own right; the objection of vanity is in the text itself.

The most useful result may be this: the notation let itself be corrected. A wrong formula can be seen, argued over and replaced, where an impression of resemblance cannot be refuted. It does not replace reading; it forces one to say, for each thesis, *what is linked to what, and how*, and it is when two readers write two different formulas for the same sentence that the philosophical work begins.

---

## Associated material

- `spiles.py`: parser, validator, similarity, motif search.
- `dl6_full.jsonl`: the 229 annotated passages of book VI.
- `dl6_table.md`: the same as a readable table (glosses in French).
- `README-dl6.md`: protocol and detailed counts (in French).

---

## References

- Austin, J. L. (1962). *How to Do Things with Words*. The William James Lectures delivered at Harvard University in 1955. Oxford: Clarendon Press.
- Banarescu, L., Bonial, C., Cai, S., Georgescu, M., Griffitt, K., Hermjakob, U., Knight, K., Koehn, P., Palmer, M. & Schneider, N. (2013). Abstract Meaning Representation for Sembanking. *Proceedings of the 7th Linguistic Annotation Workshop and Interoperability with Discourse*, 178–186. Sofia: ACL.
- Belnap, N. D. (1977). A useful four-valued logic. In J. M. Dunn & G. Epstein (eds.), *Modern Uses of Multiple-Valued Logic*, 5–37. Dordrecht: Reidel.
- Bemis, G. W. & Murcko, M. A. (1996). The properties of known drugs. 1. Molecular frameworks. *Journal of Medicinal Chemistry*, 39(15), 2887–2893.
- Benzmüller, C. & Woltzenlogel Paleo, B. (2014). Automating Gödel's ontological proof of God's existence with higher-order automated theorem provers. In *ECAI 2014*, Frontiers in Artificial Intelligence and Applications 263, 93–98. IOS Press.
- Béziau, J.-Y. (2012). The power of the hexagon. *Logica Universalis*, 6(1–2), 1–43.
- Blanché, R. (1966). *Structures intellectuelles. Essai sur l'organisation systématique des concepts*. Paris: Vrin.
- Bricken, T., Templeton, A., Batson, J. et al. (2023). Towards monosemanticity: decomposing language models with dictionary learning. *Transformer Circuits Thread*, 4 October 2023.
- Cassin, B. (ed.) (2004). *Vocabulaire européen des philosophies. Dictionnaire des intraduisibles*. Paris: Seuil / Le Robert.
- Cunningham, H., Ewart, A., Riggs, L., Huben, R. & Sharkey, L. (2023). Sparse autoencoders find highly interpretable features in language models. arXiv:2309.08600 (published at ICLR 2024).
- Diogenes Laertius. *Lives of Eminent Philosophers*, book VI. Greek text and English translation by R. D. Hicks (Loeb Classical Library, 1925), digital edition of the Perseus Digital Library, `urn:cts:greekLit:tlg0004.tlg001`, CC BY-SA 4.0.
- Inhelder, B. & Piaget, J. (1955). *De la logique de l'enfant à la logique de l'adolescent. Essai sur la construction des structures opératoires formelles*. Paris: PUF.
- Kahn, C. H. (1973). *The Verb 'Be' in Ancient Greek*. Dordrecht: Reidel (reprinted with a new introduction, Hackett, 2003).
- Krenn, M., Häse, F., Nigam, A., Friederich, P. & Aspuru-Guzik, A. (2020). Self-referencing embedded strings (SELFIES): a 100% robust molecular string representation. *Machine Learning: Science and Technology*, 1(4), 045024.
- Lawvere, F. W. (1969). Adjointness in foundations. *Dialectica*, 23, 281–296 (repr. *Reprints in Theory and Applications of Categories*, 16, 2006, 1–16).
- Morgan, H. L. (1965). The generation of a unique machine description for chemical structures — a technique developed at Chemical Abstracts Service. *Journal of Chemical Documentation*, 5(2), 107–113.
- Priest, G. (2010). The logic of the catuskoti. *Comparative Philosophy*, 1(2), 24–54.
- Rogers, D. & Hahn, M. (2010). Extended-connectivity fingerprints. *Journal of Chemical Information and Modeling*, 50(5), 742–754.
- Sextus Empiricus. *Outlines of Pyrrhonism*, book I.
- Smolensky, P. (1990). Tensor product variable binding and the representation of symbolic structures in connectionist systems. *Artificial Intelligence*, 46(1–2), 159–216.
- Sowa, J. F. (1984). *Conceptual Structures: Information Processing in Mind and Machine*. Reading, MA: Addison-Wesley.
- Weininger, D. (1988). SMILES, a chemical language and information system. 1. Introduction to methodology and encoding rules. *Journal of Chemical Information and Computer Sciences*, 28(1), 31–36.
- Wierzbicka, A. (1996). *Semantics: Primes and Universals*. Oxford: Oxford University Press.

*References checked online on 8 December 2026. Ancient sources are cited by book and section.*
