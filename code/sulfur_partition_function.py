"""Soma de estados do S I e do O I a partir da tabela de niveis do NIST: com o g listado e com g = 2J+1."""
import numpy as np
from fractions import Fraction
for s in ('S_I','O_I'):
    rows=[[x.strip().strip('"').strip('[]') for x in L.rstrip('\n').split('\t')] for L in open(f'fontes/z_{s}.tsv',encoding='utf-8')]
    h=rows[0]; j,g,e=h.index('J'),h.index('g'),h.index('Level (eV)'); T=[];ruim=0
    for x in rows[1:]:
        if len(x)>e and x[0]=='Limit': break
        try: E=float(x[e]); G=float(x[g]); js=[2*float(Fraction(y))+1 for y in x[j].split(',') if y.strip()]
        except ValueError: continue
        if len(js)==1: ruim+=G!=js[0]
        T.append((E,G,js[0] if len(js)==1 else G))
    E,G,Q=np.array(T).T
    print(s,'niveis',len(E),'com g != 2J+1:',ruim)
    for t in (0.5,0.8617,0.4309): b=np.exp(-E/t); print('  T=%.3f eV (%.0f K)  Z listado %.3f  Z certo %.3f  erro %.1f%%'%(t,t/8.617333e-5,(G*b).sum(),(Q*b).sum(),100*((G*b).sum()/(Q*b).sum()-1)))
