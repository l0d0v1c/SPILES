import sys, re, json
import xml.etree.ElementTree as ET
NS={'t':'http://www.tei-c.org/ns/1.0'}
def load(path):
    root=ET.parse(path).getroot()
    out={}
    for b in root.iter('{http://www.tei-c.org/ns/1.0}div'):
        if b.get('subtype')=='book' and b.get('n')=='6':
            for d in b.iter('{http://www.tei-c.org/ns/1.0}div'):
                if d.get('subtype')=='section':
                    # drop notes
                    for p in list(d.iter()):
                        for c in list(p):
                            if c.tag.endswith('note'):
                                tail=c.tail or ''; c.clear(); c.tail=tail
                    out[int(d.get('n'))]=re.sub(r'\s+',' ',''.join(d.itertext())).strip()
    return out
g=load(sys.argv[1]); e=load(sys.argv[2])
json.dump({'grc':g,'eng':e},open(sys.argv[3],'w',encoding='utf-8'),ensure_ascii=False)
print(len(g),len(e),min(g),max(g))
