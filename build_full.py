import json, re, sys, collections
import spiles as phi
from records_full import RECS
book = json.load(open(sys.argv[1], encoding="utf-8"))
def gsplit(t): return [s for s in re.split(r'(?<=[.;·])\s+', t) if s]
def esplit(t): return [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z])', t) if s]
URN = "urn:cts:greekLit:tlg0004.tlg001.perseus-grc2:6.%d"
out = open(sys.argv[2], "w", encoding="utf-8"); cnt = collections.Counter(); errs = 0
for R in RECS:
    sec = R["sec"]; g = gsplit(book["grc"][str(sec)])
    try:
        grc = " ".join(g[i] for i in R["g"])
        full = book["eng"][str(68 if (sec==67 and R["eng"].startswith("Lovers")) else sec)]; a = full.index(R["eng"]); eng = " ".join(esplit(full[a:])[:R["n"]])
        if sec == 11: eng = eng.split(";")[0]
        if sec == 67: grc = grc[grc.index("τοὺς ἐρῶντας"):]
    except (ValueError, IndexError) as e:
        errs += 1; print("ALIGN", sec, R["eng"][:40], e); continue
    for rd in R["readings"]:
        try:
            f = phi.parse(rd["formula"]); rd["canonical"] = f.canonical()
            for w in f.warnings(): print("WARN", sec, rd["formula"], w)
        except phi.PhiError as e:
            errs += 1; print("PARSE", sec, e)
    cnt[sec] += 1
    rec = {"id": "DL6-%03d-%d" % (sec, cnt[sec]), "locus": "6.%d" % sec, "urn": URN % sec,
           "work": "Diogene Laerce, Vies, livre VI", "speaker": R["spk"], "reporter": R["rep"],
           "kind": R["kind"], "force": R["force"], "grc": grc, "eng": eng,
           "readings": R["readings"], "gaps": R["gaps"],
           "annotation": {"annotator": "Claude (modele de langue)", "pass": 1, "reviewed": False}}
    out.write(json.dumps(rec, ensure_ascii=False) + "\n")
out.close()
print(len(RECS), "passages,", sum(len(r["readings"]) for r in RECS), "formules,", errs, "erreurs,", len(cnt), "sections couvertes")
