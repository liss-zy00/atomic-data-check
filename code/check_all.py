"""Confere o NIST ASD contra ele mesmo: regras de selecao, energia x comprimento de onda, medido x calculado."""
import glob,os
import numpy as np,pandas as pd
num=lambda s: pd.to_numeric(s.astype(str).str.extract(r'(\d+\.?\d*(?:[eE][-+]?\d+)?)')[0],errors='coerce')
def J(s):
    a=s.str.strip().str.extract(r'^(\d+)(/2)?$'); x=pd.to_numeric(a[0],errors='coerce'); return x.where(a[1].isna(),x/2)
out=[]
for f in sorted(glob.glob('dados/*.tsv')):
    if not open(f,encoding='utf-8',errors='replace').read(6)=='obs_wl': continue
    h=None;rows=[]
    for L in open(f,encoding='utf-8',errors='replace'):
        c=[x.strip().strip('"').strip() for x in L.rstrip('\n').split('\t')]
        if c[0].startswith('obs_wl'): h=[x.replace('_vac','').replace('_air','').replace('(nm)','') for x in c]; vac='vac' in L; continue
        if h and len(c)>=len(h)-1: r=dict(zip(h,c)); r['vac']=vac; rows.append(r)
    d=pd.DataFrame(rows); d['sp']=os.path.basename(f)[:-4]; out.append(d)
t=pd.concat(out,ignore_index=True).fillna(''); print('especies',len(out),'linhas',len(t))
A=t['Aki(s^-1)']; t['A']=num(A); t['Ei']=num(t['Ei(cm-1)']); t['Ek']=num(t['Ek(cm-1)']); t['ji']=J(t.J_i); t['jk']=J(t.J_k)
for a in 'ik': t['p'+a]=np.where(t['term_'+a]=='',np.nan,t['term_'+a].str.contains(r'\*').astype(float))
e1=t[(t.Type=='')&t.Ek.gt(0)]
show=['sp','obs_wl','ritz_wl','Aki(s^-1)','Acc','Ei(cm-1)','Ek(cm-1)','conf_i','term_i','J_i','conf_k','term_k','J_k','Type','tp_ref','line_ref']
pd.set_option('display.width',300,'display.max_colwidth',28,'display.max_columns',30)
par=e1[(e1.pi==e1.pk)]; dj=e1[((e1.ji-e1.jk).abs()>1)|((e1.ji==0)&(e1.jk==0))]
print('\nE1 com paridade igual',len(par),'com A',par.A.notna().sum(),par.sp.value_counts().head(25).to_dict())
print('\nE1 com J proibido',len(dj),'com A',dj.A.notna().sum(),dj.sp.value_counts().head(25).to_dict())
m1=t[t.Type.isin(['M1','E2','M1+E2'])&(t.pi!=t.pk)&t.pi.notna()&t.pk.notna()]; print('\nM1/E2 com paridade trocada',len(m1)); print(m1[show].head(25).to_string(index=False))
g=t.g_k.pipe(num); bad=t[(2*t.jk+1-g).abs()>.1]; print('\ng diferente de 2J+1',len(bad))
# ritz contra energias
def n_ar(w): s=1e6/w**2; return 1+0.0000834254+0.02406147/(130-s)+0.00015998/(38.9-s)   # w em nm, Ciddor/Peck simplificado
w=num(t.ritz_wl); dE=t.Ek-t.Ei; lam=1e7/dE; ar=(~t.vac)&(w>200)&(w<2000); lam=np.where(ar,lam/n_ar(np.where(w>0,w,500)),lam); r=(w-lam)/lam
x=t[(np.abs(r)>2e-5)&w.gt(0)&dE.gt(0)]; print('\nRitz nao bate com as energias',len(x)); print(x.assign(r=r[x.index])[['r']+show].head(12).to_string(index=False))
o=num(t.obs_wl); u=np.hypot(num(t.unc_obs_wl),num(t.unc_ritz_wl)); s=(o-w)/u; rel=((o-w)/w).abs()
z=t[(s.abs()>8)&(rel>5e-5)]; print('\nMedido x calculado > 8 sigma e > 5e-5:',len(z),z.sp.value_counts().head(15).to_dict()); print(z.assign(sig=s[z.index].round(0),rel=rel[z.index]).sort_values('rel',ascending=False)[['sig','rel']+show].head(40).to_string(index=False))
t.to_pickle('dados/tudo.pkl')
print('\nParidade com A:'); print(par[par.A.notna()][show].head(40).to_string(index=False)); print('\nJ com A:'); print(dj[dj.A.notna()][show].head(40).to_string(index=False))
