import pandas as pd,numpy as np
for s in ('S_I','O_I','Se_I'):
    rows=[[x.strip().strip('"') for x in L.rstrip('\n').split('\t')] for L in open(f'fontes/f_{s}.tsv',encoding='utf-8')]
    if not rows[0][0].startswith('obs_wl'): print(s,rows[0][:1]); continue
    d=pd.DataFrame([r[:len(rows[0])] for r in rows[1:] if len(r)>=len(rows[0])-1],columns=rows[0]); N=lambda c: pd.to_numeric(d[c],errors='coerce')
    d['w']=N([c for c in d if c.startswith('ritz')][0]); A,f,S,lg,gi,gk=[N(c) for c in ('Aki(s^-1)','fik','S(a.u.)','log_gf','g_i','g_k')]; ji,jk=N('J_i'),N('J_k')
    k=1.49919e-14*d.w**2                       # w em nm
    ok=A.notna()&f.notna()&(d.Type=='')&(jk>0)
    print(s,'linhas com A e f',ok.sum()); print('  f/A usando g da tabela:',(f/(k*A*gk/gi))[ok].median().round(4),'| usando 2J+1:',(f/(k*A*(2*jk+1)/(2*ji+1)))[ok].describe()[['min','50%','max']].round(3).to_dict())
    gf=10**lg; print('  gf/(A lambda2): g implicito / (2J+1):',(gf/(k*A)/(2*jk+1))[ok].describe()[['min','50%','max']].round(3).to_dict(),' | S implicito:',(S/(A*d.w**3*4.9355e-10*1e-0)/(2*jk+1))[ok].median())
    print(d[ok][['w','Aki(s^-1)','fik','S(a.u.)','log_gf','term_i','J_i','term_k','J_k','g_i','g_k']].head(5).to_string(index=False))
