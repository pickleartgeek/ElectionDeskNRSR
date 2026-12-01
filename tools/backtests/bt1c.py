import json, numpy as np
E=json.load(open('elections.json')); W=json.load(open('appw.json'))
def prep(eb,et,MAP):
    Eb,Et=E[eb],E[et]; codes=[c for c in Et['municipalities'] if c in Eb['municipalities'] and Et['municipalities'][c]['total_votes']>30 and Eb['municipalities'][c]['total_votes']>30]
    w=np.array([Et['municipalities'][c]['total_votes'] for c in codes],float)
    sh=lambda E_,c,ss:(lambda m:sum(m['votes'].get(s,0) for s in ss)/m['total_votes']*100)(E_['municipalities'][c])
    items=[]
    for sb,st in MAP:
        b=np.array([sh(Eb,c,[sb]) for c in codes]); a=np.array([sh(Et,c,st) for c in codes]); wt=np.array([W[eb]['w'][sb][c] for c in codes]); items.append((b,a,wt))
    return w,items
def score(w,items,lam,cap=None):
    r=[]
    for b,a,wt in items:
        B=np.average(b,weights=w); A=np.average(a,weights=w); d=A-B
        ww=1+lam*(wt-1)
        ww=np.maximum(ww,0)
        p=np.maximum(b+d*ww,0); p=p*(A/np.average(p,weights=w)); r.append(np.sqrt(np.average((p-a)**2,weights=w)))
    return np.mean(r), r
M=[('smer_sd',['smer_sd']),('sas',['sas']),('sns',['sns']),('kdh',['kdh']),('sme_rodina',['sme_rodina']),('olano',['olano_a_priatelia_ku_a_za_ludi']),('koalicia_ps_a_spolu',['ps','demokrati'])]
M2=[('smer_sd',['smer_sd']),('sas',['sas']),('sns',['sns']),('kdh',['kdh']),('sme_rodina',['sme_rodina']),('olano_a_priatelia_ku_a_za_ludi',['olano']),('ps',['koalicia_ps_a_spolu'])]
f=prep('nrsr2020','nrsr2023',M); g=prep('nrsr2023','nrsr2020',M2)
print('lambda  fwd   back   avg')
for lam in [0,0.25,0.5,0.75,1.0,1.25]:
    a=score(*f,lam)[0]; b=score(*g,lam)[0]; print(f'{lam:5.2f}  {a:5.2f}  {b:5.2f}  {(a+b)/2:5.2f}')
# per party best lam
names=['smer','sas','sns','kdh','sme_rod','olano','ps']
for i,n in enumerate(names):
    row=[]
    for lam in [0,0.5,1.0]:
        row.append((round(score(f[0],[f[1][i]],lam)[0],2),round(score(g[0],[g[1][i]],lam)[0],2)))
    print(n,'lam0/.5/1 (fwd,back):',row)
