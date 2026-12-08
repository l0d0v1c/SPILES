#!/usr/bin/env python3
"""SPILES (Simplified Philosophical Input Line Entry System): parser, validator, fingerprints and search for philosophical theses
written as typed graphs.  Standard library only.

Usage
  python spiles.py parse    "S-A(=N(Z))(!=C)"
  python spiles.py sim      "S-A(=N(Z))(!=C)" "S-A(=N(L))"
  python spiles.py validate dataset.jsonl
  python spiles.py search   dataset.jsonl "S(!~E)"
"""
import json
import re
import sys

# ---------------------------------------------------------------- alphabet --
ATOMS = {
    "S": "sujet, soi", "A": "agir", "N": "nature", "C": "convention",
    "E": "biens exterieurs", "V": "bien, valeur", "L": "logos, raison",
    "Z": "animalite", "M": "liberation", "W": "desir, vouloir",
    "J": "plaisir", "F": "souffrance", "B": "etre", "U": "un",
    "P": "pluralite", "T": "tout, monde", "D": "divin", "I": "forme",
    "K": "connaitre, penser", "Q": "devenir", "R": "apparaitre",
    "X": "une chose", "O": "autrui", "Y": "devoir, loi",
    "G": "vertu (arete)", "H": "bonheur (eudaimonia)",
    # two-letter atoms (capital + lowercase), added after the full pass on Diogenes Laertius VI
    "Vu": "le commun, les gens ordinaires (polloi)",
    "Nu": "nourriture ordinaire (trophe)", "Lx": "luxe, raffinement (tryphe)",
    "Ri": "richesse (ploutos)", "Re": "reputation, opinion (doxa)", "Na": "naissance (eugeneia)",
    "Po": "pouvoir, les puissants (arche)", "Be": "besoin, usage (chreia)",
    "Fo": "fortune (tyche)", "Er": "desir amoureux (eros)", "Ci": "cite (polis)",
    "Ex": "exercice (askesis)",
}
# Nu, Lx, Ri, Re, Na are the species of E (external goods); E stays as the generic atom.
E_FAMILY = ("Nu", "Lx", "Ri", "Re", "Na")
VERBAL = {"A", "K", "W"}          # bivalent atoms: agent on the left, object on the right
BOND_TYPES = "-=#~:^"
MODALITIES = "!&%?"
FORCES = {"|-": "assertion", "|!": "injonction", "|?": "question", "|~": "ironie"}


class PhiError(ValueError):
    pass


class Node:
    def __init__(self, label, atom, neg, inner=None):
        self.label, self.atom, self.neg, self.inner = label, atom, neg, inner

    def __repr__(self):
        return self.label


class Thesis:
    """One side of a reaction: a set of nodes and typed, directed edges."""

    def __init__(self):
        self.nodes, self.edges, self._coref = [], [], {}

    def triples(self):
        out = set()
        linked = set()
        for s, d, typ, mods in self.edges:
            a, b = s.label, d.label
            if typ == "#" and b < a:          # identity is symmetric
                a, b = b, a
            out.add((a, mods + typ, b))
            linked.update((id(s), id(d)))
        for n in self.nodes:
            if id(n) not in linked:
                out.add((n.label, ".", ""))   # isolated node
            if n.inner is not None:           # nominalised thesis: keep its content, marked
                for a, bond, b in n.inner.triples():
                    out.add((a, "{" + bond, b))
        return out

    def canonical(self):
        return ".".join(sorted(a + bond.replace(".", "") + b for a, bond, b in self.triples()))


class Formula:
    def __init__(self, source, force, steps, catalysts):
        self.source, self.force, self.steps, self.catalysts = source, force, steps, catalysts

    def triples(self):
        out = set()
        for st in self.steps:
            out |= st.triples()
        return out

    def canonical(self):
        parts = [self.steps[0].canonical()]
        for cat, st in zip(self.catalysts, self.steps[1:]):
            parts.append((">[%s]>" % cat) if cat else ">>")
            parts.append(st.canonical())
        return (self.force + " " if self.force else "") + "".join(parts)

    def warnings(self):
        w = []
        for st in self.steps:
            deg = {}
            for s, d, _, _ in st.edges:
                deg[id(s)] = deg.get(id(s), 0) + 1
                deg[id(d)] = deg.get(id(d), 0) + 1
            for n in st.nodes:
                if n.atom in VERBAL and deg.get(id(n), 0) == 0:
                    w.append("valence: %s isole (ni agent ni objet)" % n.label)
        return w


# ------------------------------------------------------------------ parser --
class _Parser:
    def __init__(self, text):
        self.s, self.i = text, 0

    def peek(self, k=1):
        return self.s[self.i:self.i + k]

    def ws(self):
        while self.peek() == " ":
            self.i += 1

    def fail(self, msg):
        raise PhiError("%s (position %d dans %r)" % (msg, self.i, self.s))

    def thesis(self, closing=""):
        th = Thesis()
        self.fragment(th)
        self.ws()
        while self.peek() == ".":
            self.i += 1
            self.fragment(th)
            self.ws()
        if self.i < len(self.s) and self.peek() not in closing:
            self.fail("caractere inattendu %r" % self.peek())
        return th

    def fragment(self, th, attach=None, bond=None):
        self.ws()
        cur = self.node(th)
        if attach is not None:
            th.edges.append((attach, cur, bond[0], bond[1]))
        while True:
            self.ws()
            c = self.peek()
            if c == "(":
                self.i += 1
                b = self.bond()
                self.fragment(th, cur, b)
                self.ws()
                if self.peek() != ")":
                    self.fail("parenthese non fermee")
                self.i += 1
            elif c and (c in BOND_TYPES or c in MODALITIES or c.isalpha() or c in "*[{"):
                b = self.bond()
                nxt = self.node(th)
                th.edges.append((cur, nxt, b[0], b[1]))
                cur = nxt
            else:
                return

    def bond(self):
        """modality* type ; if no type follows, the bond is an implicit predication."""
        self.ws()
        j = self.i
        while j < len(self.s) and self.s[j] in MODALITIES:
            j += 1
        if j < len(self.s) and self.s[j] in BOND_TYPES:
            mods = "".join(sorted(set(self.s[self.i:j])))
            typ = self.s[j]
            self.i = j + 1
            return typ, mods
        return "-", ""

    def node(self, th):
        self.ws()
        neg = ""
        if self.peek() == "!":
            neg, self.i = "!", self.i + 1
        c = self.peek()
        inner = None
        if c == "*":
            atom, self.i = "*", self.i + 1
        elif c == "[":
            j = self.s.find("]", self.i)
            if j < 0:
                self.fail("crochet non ferme")
            atom = self.s[self.i:j + 1]
            if not re.fullmatch(r"\[([a-z]{2,3}\.)?[A-Za-z]+\]", atom):
                self.fail("atome entre crochets mal forme %r" % atom)
            self.i = j + 1
        elif c == "{":
            self.i += 1
            sub = _Parser(self.s)
            sub.i = self.i
            inner = sub.thesis(closing="}")
            self.i = sub.i
            if self.peek() != "}":
                self.fail("accolade non fermee")
            self.i += 1
            atom = "{" + inner.canonical() + "}"
        elif c.isalpha() and c.isupper():
            two = self.s[self.i:self.i + 2]
            if len(two) == 2 and two[1].islower():      # two-letter atom, as Cl or Br in SMILES
                if two not in ATOMS:
                    self.fail("atome inconnu %r" % two)
                atom, self.i = two, self.i + 2
            else:
                if c not in ATOMS:
                    self.fail("atome inconnu %r" % c)
                atom, self.i = c, self.i + 1
        else:
            self.fail("atome attendu")
        m = re.match(r"\d+", self.s[self.i:])
        label = neg + atom
        node = Node(label, atom, bool(neg), inner)
        if m:                                   # coreference label: same node
            self.i += len(m.group())
            key = (label, m.group())
            if key in th._coref:
                return th._coref[key]
            th._coref[key] = node
        th.nodes.append(node)
        return node


def _split_steps(text):
    """Split on '>>' and '>[act]>' outside braces."""
    steps, cats, depth, start, i = [], [], 0, 0, 0
    while i < len(text):
        c = text[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif depth == 0 and text.startswith(">>", i):
            steps.append(text[start:i]); cats.append(""); i += 2; start = i; continue
        elif depth == 0 and text.startswith(">[", i):
            j = text.find("]>", i)
            if j < 0:
                raise PhiError("catalyseur non ferme dans %r" % text)
            steps.append(text[start:i]); cats.append(text[i + 2:j].strip()); i = j + 2; start = i; continue
        i += 1
    steps.append(text[start:])
    return steps, cats


def parse(text):
    src = text.strip()
    force = ""
    for f in FORCES:
        if src.startswith(f):
            force, src = f, src[len(f):].strip()
            break
    raw, cats = _split_steps(src)
    steps = []
    for r in raw:
        if not r.strip():
            raise PhiError("etape de reaction vide dans %r" % text)
        steps.append(_Parser(r.strip()).thesis())
    return Formula(text.strip(), force, steps, cats)


# ---------------------------------------------------- similarity and search --
def tanimoto(f1, f2):
    a, b = parse(f1).triples(), parse(f2).triples()
    return len(a & b) / len(a | b) if a | b else 1.0


def contains(target, pattern):
    """True if every edge of the pattern occurs in the target ('*' in the pattern is a wildcard)."""
    tt = parse(target).triples()

    def ok(p, t):
        return p[1] == t[1] and all(x == "*" or x == y for x, y in ((p[0], t[0]), (p[2], t[2])))

    def one(p):
        if any(ok(p, t) for t in tt):
            return True
        if p[1].endswith("#"):                  # symmetric bond: try the other order
            q = (p[2], p[1], p[0])
            return any(ok(q, t) for t in tt)
        return False

    return all(one(p) for p in parse(pattern).triples())


# --------------------------------------------------------------------- CLI --
def _records(path):
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    cmd = argv[1]
    if cmd == "parse":
        f = parse(argv[2])
        print("canonique :", f.canonical())
        for t in sorted(f.triples()):
            print("  ", t)
        for w in f.warnings():
            print("avertissement :", w)
    elif cmd == "sim":
        print("%.2f" % tanimoto(argv[2], argv[3]))
    elif cmd == "validate":
        n = bad = 0
        for rec in _records(argv[2]):
            for rd in rec["readings"]:
                n += 1
                try:
                    for w in parse(rd["formula"]).warnings():
                        print(rec["id"], rd["formula"], "->", w)
                except PhiError as e:
                    bad += 1
                    print("ERREUR", rec["id"], e)
        print("%d formules, %d invalides" % (n, bad))
        return 1 if bad else 0
    elif cmd == "search":
        for rec in _records(argv[2]):
            for rd in rec["readings"]:
                if contains(rd["formula"], argv[3]):
                    print("%-10s %-28s %s" % (rec["locus"], rd["formula"], rd["label"]))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
