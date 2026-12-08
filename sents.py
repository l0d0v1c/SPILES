import json,re,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
def split(t,lang):
    pat=r'(?<=[.;·])\s+' if lang=='grc' else r'(?<=[.?!])\s+(?=[A-Z])'
    return [s for s in re.split(pat,t) if s]
if __name__=='__main__':
    for n in sys.argv[3:]:
        for lang in (sys.argv[2],):
            for i,s in enumerate(split(d[lang][n],lang)):
                print(n,i,s[:150])
        print()
