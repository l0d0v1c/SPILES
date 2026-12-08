import json,sys
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
short={"Diogene de Sinope":"Diogène","Antisthene":"Antisthène","Crates de Thebes":"Cratès","les cyniques (doxographie)":"doxographie","Diogene Laerce (narrateur)":"D. Laërce","Metrocles":"Métroclès","Monime":"Monime","Hipparchia":"Hipparchia","Platon":"Platon","Socrate":"Socrate","Athenee (epigramme)":"Athénée","epigramme des Sinopeens":"épigramme"}
out=["# Diogène Laërce, livre VI — table des 229 passages annotés","","Première passe, un seul annotateur (modèle de langue), non relue. Confiance : H haute, M moyenne, B basse. Les gloses sont sans accents (champ `gloss_fr` du jeu de données).","",
"Atomes à deux lettres : `Vu` le commun, `Nu` nourriture, `Lx` luxe, `Ri` richesse, `Re` réputation, `Na` naissance, `Po` pouvoir, `Be` besoin, `Fo` fortune, `Er` éros, `Ci` cité, `Ex` exercice. Les atomes entre crochets restent provisoires.","",
"| Réf. | Qui | Genre | Glose | Formule | Conf. | Lacune |","|---|---|---|---|---|---|---|"]
for r in rows:
    if not r['readings']:
        out.append("| %s | %s | %s | %s | *(aucune)* | | %s |"%(r['locus'],short[r['speaker']],r['kind'],r['eng'][:70].replace('|','/')+'…',', '.join(r['gaps'])))
    for i,rd in enumerate(r['readings']):
        lab='' if rd['label']=='lecture unique' else ' *('+rd['label']+')*'
        out.append("| %s | %s | %s | %s%s | `%s` | %s | %s |"%(r['locus'] if i==0 else '',short[r['speaker']] if i==0 else '',r['kind'] if i==0 else '',rd['gloss_fr'],lab,rd['formula'].replace('|','\\|'),rd['confidence'][0].upper(),', '.join(r['gaps']) if i==0 else ''))
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out)+'\n')
