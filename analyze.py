import json, re, sys, collections
import spiles as phi
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
book=json.load(open(sys.argv[2],encoding='utf-8'))
nform=sum(len(r['readings']) for r in rows)
print("passages",len(rows),"formules",nform,"sans formule",sum(1 for r in rows if not r['readings']),"lectures multiples",sum(1 for r in rows if len(r['readings'])>1))
conf=collections.Counter(rd['confidence'] for r in rows for rd in r['readings']); print("confiance",dict(conf))
kinds=collections.Counter(r['kind'] for r in rows); print("genres",dict(kinds))
spk=collections.Counter(r['speaker'] for r in rows); print("locuteurs",dict(spk))
# atoms: number of passages in which each atom occurs
pas=collections.Counter(); occ=collections.Counter()
for r in rows:
    seen=set()
    for rd in r['readings']:
        for a in re.findall(r'\[[^\]]+\]|[A-Z][a-z]?|\*', re.sub(r'>\[[^\]]*\]>','>>',rd['formula'])):
            occ[a]+=1; seen.add(a)
    for a in seen: pas[a]+=1
letters=[(a,pas[a]) for a in phi.ATOMS]; letters.sort(key=lambda x:-x[1])
print("LETTRES", letters)
br=[(a,pas[a]) for a in pas if a.startswith('[')]; br.sort(key=lambda x:-x[1])
print("CROCHETS", br)
gaps=collections.Counter(g for r in rows for g in r['gaps']); print("LACUNES",dict(gaps))
bonds=collections.Counter()
for r in rows:
    for rd in r['readings']:
        for a,b,c in phi.parse(rd['formula']).triples():
            bonds[b.lstrip('{')[-1] if b!='.' else 'isolé']+=1
print("LIAISONS",dict(bonds))
mods=collections.Counter()
for r in rows:
    for rd in r['readings']:
        for a,b,c in phi.parse(rd['formula']).triples():
            for m in b.lstrip('{')[:-1]: mods[m]+=1
print("MODALITES",dict(mods))
cats=sum(1 for r in rows for rd in r['readings'] if '>[' in rd['formula']); print("catalyses",cats)
cov=set(int(r['locus'][2:]) for r in rows); print("sections sans passage",[n for n in range(1,106) if n not in cov])
gs=lambda t:[s for s in re.split(r'(?<=[.;·])\s+',t) if s]
tot=sum(len(gs(book['grc'][str(n)])) for n in range(1,106))
print("phrases grecques",tot)
