import json, numpy as np
E=json.load(open('elections.json')); S=json.load(open('sh.json')); SH=S['SH']; gid=[g['id'] for g in S['groups']]
node=json.load(open('region.json'))
E20,E23=E['nrsr2020'],E['nrsr2023']
codes=[c for c in E23['municipalities'] if c in E20['municipalities'] and c in SH and E23['municipalities'][c]['total_votes']>30 and E20['municipalities'][c]['total_votes']>30 and c in node]
w=np.array([E23['municipalities'][c]['total_votes'] for c in codes],float)
X=np.array([[SH[c][str(i)] for i in range(len(gid))] for c in codes],float); reg=np.array([node[c] for c in codes])
Xc=X-np.average(X,0,weights=w)
sh=lambda E_,c,ss:(lambda m:sum(m['votes'].get(s,0) for s in ss)/m['total_votes']*100)(E_['municipalities'][c])
PAIRS=[('SMER',['smer_sd'],['smer_sd']),('SaS',['sas'],['sas']),('SNS',['sns'],['sns']),('KDH',['kdh'],['kdh']),('Sme rodina',['sme_rodina'],['sme_rodina']),('OĽANO',['olano'],['olano_a_priatelia_ku_a_za_ludi']),('PS-Spolu→PS+Dem',['koalicia_ps_a_spolu'],['ps','demokrati'])]
def ridge(Xt,yt,wt,lam):
    W=np.diag(wt); return np.linalg.solve(Xt.T@W@Xt+lam*wt.sum()*np.eye(Xt.shape[1]),Xt.T@W@yt)
print(f'{len(codes)} municipalities, {len(set(reg))} regions; leave-one-region-out CV; target = true change in municipal share minus national swing')
print(f'{"party":18s} nat swing | RMSE uniform | RMSE demographic-shifts (CV) | variance explained out-of-sample')
tot=[]
for name,s0,s1 in PAIRS:
    b=np.array([sh(E20,c,s0) for c in codes]); a=np.array([sh(E23,c,s1) for c in codes]); d=np.average(a,weights=w)-np.average(b,weights=w)
    y=(a-b)-d
    best=None
    for lam in [0.001,0.01,0.05]:
        pred=np.zeros_like(y)
        for r in set(reg):
            tr=reg!=r; beta=ridge(Xc[tr],y[tr]-np.average(y[tr],weights=w[tr]),w[tr],lam); pred[~tr]=Xc[~tr]@beta
        sse0=np.sum(w*y**2); sse1=np.sum(w*(y-pred)**2); r2=1-sse1/sse0
        if best is None or r2>best[0]: best=(r2,lam,pred)
    r2,lam,pred=best
    print(f'{name:18s} {d:+5.1f}pp   | {np.sqrt(np.average(y**2,weights=w)):5.2f}       | {np.sqrt(np.average((y-pred)**2,weights=w)):5.2f}  (ridge λ={lam})        | {r2*100:5.1f}%')
    tot.append(r2)
    beta=ridge(Xc,y-np.average(y,weights=w),w,lam); idx=np.argsort(-abs(beta))[:3]
    print('     top in-sample group effects (pp per 100% share):',', '.join(f'{gid[i]} {beta[i]*100:+.0f}' for i in idx))
print('mean out-of-sample variance explained: %.1f%%'%(np.mean(tot)*100))
