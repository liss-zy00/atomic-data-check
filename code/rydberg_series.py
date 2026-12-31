"""Series de Rydberg: T_n = L - R z^2/(n-d)^2, d = d0 + d1/(n-d0)^2. Ajusta cada serie sem um nivel e ve se ele cai fora."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import glob,re,sys,numpy as np,pandas as pd
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
R=109737.31568; Z={'I':1,'II':2,'III':3}
def limpa(s):
    s=str(s).strip().strip('"'); 
    if not re.fullmatch(r'[\d.]+',s): return np.nan      # [] interpolado, () teorico, ? duvidoso: fora
    return float(s)
def niveis(f):
    d=pd.read_csv(f,sep='\t',dtype=str,quoting=3,on_bad_lines='skip',keep_default_na=False)
    if 'conf_i' not in d: return None
    o=[]
    for a in 'ik':
        x=d[[f'conf_{a}',f'term_{a}',f'J_{a}',f'E{a}(cm-1)']].copy(); x.columns=['conf','term','J','raw']; o.append(x)
    x=pd.concat(o); x=x.apply(lambda c:c.str.strip('"')); x['E']=x.raw.map(limpa); return x.drop_duplicates()
def series(f):
    x=niveis(f)
    if x is None: return []
    sp=re.split(r'[\\/]',f)[-1][:-4]; z=Z[sp.split('_')[1]]; out=[]
    m=x.conf.str.extract(r'^(.*?)\.?(\d+)([spdfghik])$'); x['core'],x['n'],x['l']=m[0],m[1].astype(float),m[2]
    x=x[x.n.notna()&(x.J!='')&(x.term!='')&~x.J.str.contains(',')]
    for k,g in x.groupby(['core','l','term','J']):
        cont=g.groupby('n').E.nunique(); g=g[g.E.notna()&g.n.map(cont).eq(1)].drop_duplicates('n').sort_values('n')
        if len(g)>=6: out.append((sp,z,k,g.n.values,g.E.values))
    return out
def aj(n,E,z):
    """grade em (d0,d1) com L pela mediana (resiste a 1 nivel ruim), depois ajuste fino robusto"""
    d0=np.arange(0,min(n.min()-.7,5.2),.02)[:,None,None]; d1=np.linspace(-1.5,1.5,41)[None,:,None]
    q=n-d0-d1/np.maximum(n-d0,.5)**2; t=R*z*z/np.maximum(q,.3)**2; w=np.maximum(n-d0,.7)**3/(2*R*z*z)
    L=np.median((E+t)[...,-5:],axis=-1,keepdims=True); c=np.median(np.abs((E+t-L)*w),axis=-1)+.05*np.minimum(np.abs((E+t-L)*w),.1).mean(-1)
    a,b=np.unravel_index(np.nanargmin(c),c.shape); p0=[L[a,b,0],d0[a,0,0],d1[0,b,0]]; W=w[a,0]
    f=lambda p:np.nan_to_num((E-prev(n,p,z))*W,nan=9)
    return least_squares(f,p0,loss='cauchy',f_scale=3e-4,x_scale=[1,.01,.05],max_nfev=300).x
def prev(n,p,z): return p[0]-R*z*z/(n-p[1]-p[2]/(n-p[1])**2)**2
def testa(a):
    sp,z,k,n,E=a
    try:
        n,E=n[1:],E[1:]                         # o 1o membro foge da regra naturalmente
        p=aj(n,E,z); w=(n-p[1])**3/(2*R*z*z); i=int(np.argmax(np.abs((E-prev(n,p,z))*w)))
        m=np.arange(len(n))!=i; p=aj(n[m],E[m],z); w=(n-p[1])**3/(2*R*z*z); r=(E-prev(n,p,z))*w; s=np.sqrt(np.sum(r[m]**2)/max(1,m.sum()-3))
        return [dict(sp=sp,serie=k[0]+' n'+k[1],term=k[2],J=k[3],n=int(n[i]),N=len(n),E=E[i],previsto=round(prev(n[i],p,z),2),dif_cm=round(E[i]-prev(n[i],p,z),2),dd=r[i],s=s,sig=abs(r[i])/max(s,2e-4),defeito=p[1],bordo=i in(0,len(n)-1))]
    except Exception: return []
if __name__=='__main__':
    S=[a for f in glob.glob('dados/*.tsv') for a in series(f)]; print(len(S),'series',sum(len(a[3]) for a in S),'niveis',len({a[0] for a in S}),'especies')
    with ProcessPoolExecutor(6) as ex: r=[y for x in ex.map(testa,S,chunksize=4) for y in x]
    d=pd.DataFrame(r); d.to_csv('dados/_rydberg.csv',index=False)
    c=d[(d.sig>12)&(d.dd.abs()>.01)&(d.s<.01)].sort_values('sig',ascending=False)
    # um nivel ruim estraga os vizinhos: fica o pior de cada serie
    c=c.drop_duplicates(['sp','serie','term','J']); print(len(d),len(c)); print(c.head(45).drop(columns='defeito').round(4).to_string())
