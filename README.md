# SPILES

**Simplified Philosophical Input Line Entry System** — a line notation that writes philosophical theses as typed graphs, so that they can be compared across traditions.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24978387.svg)](https://doi.org/10.5281/zenodo.24978387)

**Illustrated introduction: <https://l0d0v1c.github.io/SPILES/>**

> Status: research prototype. One annotator (a language model), no independent review yet. Every formula is a reading hypothesis, not a result.

## The idea

A vector embedding treats a thesis roughly as a sum of its ingredients: "being is the one" and "the one is being" land in the same place. A thesis is a structure: what is subject, what is predicate, what depends on what.

Chemistry had the same problem. A molecular formula (C₂H₆O) does not tell ethanol from dimethyl ether; the structural formula does. **SMILES** made that structural formula a plain character string, which is what made molecules searchable and comparable by machine.

SPILES borrows that move. A thesis is a graph of conceptual primitives (**atoms**) joined by typed relations (**bonds**), written as a string:

| Thesis | Formula | Reading |
|---|---|---|
| Cynic self-sufficiency | `S(!~E)` | the sage does not depend on external goods |
| Jain non-possession | `S(!~E)>>M` | the same, leading to liberation |
| Stoic "according to nature" | `S-A(=N(L))` | act in conformity with rational nature |
| Plato, separate forms | `X:I(!~X)` | the thing participates in a form that does not depend on it |
| Aristotle, immanent form | `X-I(~X)` | the thing has a form that depends on it |
| Cynic indifferents | `E%-V` | external goods are neither good nor bad |

Once theses are strings, the cheminformatics toolbox applies: shared scaffolds, isomers, substructure search, similarity, reactions.

### What SPILES is built on, and what it is not

- **SMILES is graph notation, not category theory.** SPILES takes from SMILES its syntax and its tooling ideas (branches, bond types, isotopes, reaction arrows, canonical forms). The underlying mathematics is that of labelled graphs.
- **Logic of oppositions.** Negating the bond (`a!-b`) or the term (`a-!b`) generates the Klein four-group, which recovers the square of opposition. Four bond modalities (affirmed, `!`, `&`, `%`) match the four corners of the Buddhist tetralemma.
- **Category theory enters only as a proposal.** The papers suggest treating translation between traditions as a functor, and looking for adjoint pairs in the spirit of Lawvere. Nothing in this repository implements that; it is listed under future work.

## Notation in brief

**Bonds** (read left to right):

| Bond | Meaning |
|---|---|
| `-` | predication: a is b (default when omitted) |
| `=` | conformity: a takes b as its rule |
| `#` | identity (symmetric) |
| `~` | dependence: a depends on b |
| `:` | participation |
| `^` | production, grounding |

**Modalities** (prefix on a bond): `!` denied, `&` both, `%` neither, `?` from a standpoint. A `!` before an atom negates the term instead.

**Structure**: `a(∘b)(∘c)` branches; `φ.ψ` juxtaposition; `φ>>ψ` leads to; `φ>[act]>ψ` reaction catalysed by a performative act (gesture, chreia, kōan); `{φ}` a thesis taken as an object; `[Name]` a tradition-specific or provisional atom; `[gr.N]`, `[sk.N]` isotopes of the same atom across languages.

**Atoms**: 26 one-letter atoms (`S` subject, `A` acting, `N` nature, `C` convention, `E` external goods, `V` good, `L` reason, `G` virtue, `W` desire, `J` pleasure, `K` knowing, `B` being, …) and 12 two-letter atoms added after the full-text test (`Vu` ordinary people, `Nu` food, `Lx` luxury, `Ri` wealth, `Re` reputation, `Na` birth, `Po` power, `Be` need, `Fo` fortune, `Er` eros, `Ci` city, `Ex` training). The two-letter codes are French mnemonics. The full tables and the grammar are in the paper, section 2.

## Repository contents

| File | What it is |
|---|---|
| `SPILES-article-en.md` | The paper, in English (version 2) |
| `SPILES-article-fr.md` | The paper, in French (original) |
| `index.html` | Illustrated, interactive introduction, served at <https://l0d0v1c.github.io/SPILES/> (self-contained, no build step) |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are, without Jekyll |
| `spiles.py` | Parser, validator, similarity and motif search. Python 3, standard library only |
| `dl6_full.jsonl` | Dataset: Diogenes Laertius, book VI, annotated in full (229 passages, 233 formulas) |
| `dl6_table.md` | The same dataset as a readable table (glosses in French) |
| `README-dl6.md` | Protocol and detailed counts for the dataset (in French) |
| `records_full.py` | The annotation itself, as source: one entry per passage |
| `build_full.py` | Builds `dl6_full.jsonl` from `records_full.py` and `book6.json`, checking every formula |
| `book6.json` | Greek and English text of book VI, by section, extracted from Perseus |
| `extract.py` | Extracts `book6.json` from the Perseus TEI files |
| `analyze.py` | Atom, bond, gap and coverage statistics |
| `make_table.py` | Generates `dl6_table.md` |
| `check_article.py` | Parses every formula quoted in a paper |
| `sents.py` | Sentence-splitting helper |

## Quick start

No installation and no dependencies.

```bash
git clone https://github.com/l0d0v1c/SPILES.git
cd SPILES
```

```bash
# Parse a formula: canonical edge list and valence warnings
python spiles.py parse "S-A(=N(Z))(!=C)"

# Tanimoto similarity between two formulas (shared typed edges)
python spiles.py sim "S-A(=N)(!=C)(=L)" "S-A(=N(L))"

# Check every formula in a dataset
python spiles.py validate dl6_full.jsonl

# Find every passage containing a motif ('*' is a wildcard)
python spiles.py search dl6_full.jsonl "A(=Be)"
```

Rebuild the dataset and its derived files:

```bash
python build_full.py book6.json dl6_full.jsonl
python make_table.py dl6_full.jsonl dl6_table.md
python analyze.py dl6_full.jsonl book6.json
python check_article.py SPILES-article-en.md
```

`check_article.py` reports a dozen "KO" lines: these are the placeholder expressions of the paper (`a-b`, `φ>>ψ`, `Cl`), not real formulas.

## The dataset

Each line of `dl6_full.jsonl` is one passage:

| Field | Content |
|---|---|
| `id`, `locus`, `urn` | identifier, reference (e.g. `6.56`), CTS URN of the section |
| `speaker`, `reporter` | who the thesis is attributed to; the source Diogenes Laertius cites, if any |
| `kind` | chreia, saying, doctrine, practice, argument (values in French) |
| `force` | asserted, reported, ironic, objection, doubtful attribution (values in French) |
| `grc`, `eng` | the Greek sentence and R. D. Hicks's translation |
| `readings` | one or more competing readings |
| `gaps` | what the notation could not express (analogy, comparative, possession, …) |
| `annotation` | annotator, pass number, reviewed or not |

Each reading has a `formula`, its `canonical` form, a `label`, a `confidence` (what the passage *alone* supports), a French gloss, and optional `support` and `note`.

Coverage: 92 of 105 sections have at least one passage; 342 of 828 Greek sentences are covered. The rest is biography, catalogues, and witticisms from which no thesis was extracted. That sorting is the annotator's judgement and is not documented passage by passage.

## What has been found so far

- **Five scaffolds recur across traditions**, for example `S-A(=★)`: Cynic, Stoic, Daoist, Confucian and Kantian ethics differ in the instance one conforms to, not in the form.
- **The Cynic "indifferent" and the fourth corner of the tetralemma are the same modality** (`%`), applied in one case to value and in the other to being.
- **The whole-text test corrected the first version of the paper.** Two formulas chosen by hand did not survive a full reading of book VI, and the alphabet needed twelve more atoms.
- **A third norm in Cynic ethics.** Between pleasure and refusal, the text repeatedly takes *need* as the measure of action (`S-A(=Be)`), which the first alphabet could not write.

## Limitations

- A single annotator, who is also the author of the notation and not a Hellenist. Points of Greek flagged in the notes need checking.
- The twelve new atoms come from one Greek text; their neutrality across traditions is untested.
- The canonical form is an edge list: two graphs that repeat the same atom can collide. A proper canonical numbering is not implemented.
- No bond yet for analogy, the comparative, or possession.
- Similar formulas do not distinguish historical filiation from independent convergence.

## Roadmap

1. An independent second annotation of book VI by a specialist, with agreement measured on the graphs.
2. A text from another tradition (Sanskrit or classical Chinese), to see which atoms survive.
3. Missing bonds; a true canonical form; neighbourhood fingerprints.
4. Learning candidate atoms from multilingual corpora with sparse autoencoders.
5. Translation between traditions as a functor (the category-theory proposal).

## Sources and licence

- **Texts.** Greek text and R. D. Hicks's English translation (Loeb Classical Library, 1925) of Diogenes Laertius, as published by the Perseus Digital Library in `PerseusDL/canonical-greekLit` (`tlg0004.tlg001`), under CC BY-SA 4.0. `book6.json` and the `grc` / `eng` fields of the dataset are derived from them and carry the same licence.
- **Annotations, papers and code.** No licence has been chosen yet. Until one is added, they are not licensed for reuse.

## Citing

Please cite the paper in this repository (`SPILES-article-en.md`), with its DOI, <https://doi.org/10.5281/zenodo.24978387>, and the repository address <https://github.com/l0d0v1c/SPILES>, and, for the texts, the Perseus Digital Library edition above.

## GitHub Pages

The site is the `index.html` at the root of the repository. To publish it: repository **Settings → Pages → Build and deployment → Deploy from a branch**, branch `main`, folder `/ (root)`. The links in the page point to the files on the `main` branch.

The empty-looking `.nojekyll` file at the root is required. Without it, GitHub Pages runs Jekyll over the Markdown files, and Jekyll mistakes formulas such as `[Philia](~G)` for links to a home directory, which stops the build (`user G doesn't exist`).
