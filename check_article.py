import re,sys,json
import spiles as phi
txt=open(sys.argv[1],encoding='utf-8').read()
txt=re.sub(r'```.*?```','',txt,flags=re.S)
bad=0;n=0
for m in re.findall(r'`([^`]+)`',txt):
    f=m.replace('\\|','|')
    if '★' in f or '…' in f or '∘' in f or f.endswith(('.py','.jsonl','.md')) or f.startswith('urn:') or f in ('|-','|!','|?','|~','!~','>[acte]>','>>') : continue
    if re.fullmatch(r'[!&%?#~:^=*-]|>>|\(!=C\)|\(!~…\)',f): continue
    n+=1
    try: phi.parse(f)
    except phi.PhiError as e: bad+=1; print("KO",f,'|',e)
print(sys.argv[1],n,"formules testees,",bad,"KO")
