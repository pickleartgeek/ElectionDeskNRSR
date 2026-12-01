import json, numpy as np
E=json.load(open('elections.json')); demo=json.load(open('demo.json')); SHJ=json.load(open('sh.json'))
def run(Ebase,Etgt,MAP,label,combine=None):
    codes=[c for c in Etgt['municipalities'] if c in Ebase['municipalities'] and c in demo and Etgt['municipalities'][c]['total_votes']>30 and Ebase['municipalities'][c]['total_votes']>30]
    w=np.array([Etgt['municipalities'][c]['total_votes'] for c in codes],float)
    V=np.array([demo[c] for c in codes],float); t=np.maximum(V[:,0],1)
    cols=[V[:,4]/t,V[:,2]/t,V[:,1]/t,V[:,5]/t,V[:,6]/t,V[:,7]/t,V[:,8]/t,V[:,9]/t,V[:,10]/t,np.log(t),V[:,12]/t,V[:,14]/np.maximum(V[:,13],1),V[:,15]/np.maximum(V[:,13],1),V[:,17]/t,V[:,18]/t]
    Z=np.array(cols).T; Z=(Z-np.average(Z,0,weights=w))/np.sqrt(np.average((Z-np.average(Z,0,weights=w))**2,0,weights=w)); Z=np.c_[np.ones(len(Z)),Z]
    def ridge(y,lam=0.02):
        W=np.diag(w); A=Z.T@W@Z+lam*w.sum()*np.diag([0]+[1]*(Z.shape[1]-1)); return Z@np.linalg.solve(A,Z.T@W@y)
    def sh(E_,c,ss):
        m=E_['municipalities'][c]; return sum(m['votes'].get(s,0) for s in ss)/m['total_votes']*100
    res={}; rows=[]
    for s0,s1 in MAP:
        b=np.array([sh(Ebase,c,s0) for c in codes]); a=np.array([sh(Etgt,c,s1) for c in codes])
        B=np.average(b,weights=w); A=np.average(a,weights=w); d=A-B; yh=ridge(b)
        out={'persistence':b}
        out['uniform']=np.maximum(b+d,0)
        r=np.clip(b/B,0.05,4); r=r/np.average(r,weights=w); out['prop (own share)^1']=b+d*r
        r=np.clip(b/B,0.05,4)**.5; r=r/np.average(r,weights=w); out['prop ^0.5']=b+d*r
        r=np.clip((0.4*b+0.6*np.maximum(yh,0.2))/B,0.05,4)**0.8; r=r/np.average(r,weights=w); out['APP model (0.4 own+0.6 demog, ^0.8)']=b+d*r
        r=np.clip(np.maximum(yh,0.2)/B,0.05,4)**0.8; r=r/np.average(r,weights=w); out['demographic only']=b+d*r
        out['flat ratio']=b*A/B
        for k,p in out.items():
            p=np.maximum(p,0)
            if k!='persistence': p=p*(A/np.average(p,weights=w))
            e=p-a
            res.setdefault(k,[]).append((np.sqrt(np.average(e**2,weights=w)), np.average(abs(e),weights=w), np.corrcoef(p-b,a-b)[0,1] if k!='persistence' else float('nan')))
        rows.append((s1,B,A))
    print(f'\n=== {label}  ({len(codes)} municipalities, {len(MAP)} parties) ===')
    print('party  national base->target:', ', '.join(f'{s[:10]} {B:.1f}->{A:.1f}' for s,B,A in rows))
    print(f'{"model":42s} RMSE(pp)  MAE(pp)  corr(pred change, true change)')
    for k,v in res.items():
        v=np.array(v); print(f'{k:42s} {v[:,0].mean():7.2f}  {v[:,1].mean():7.2f}   {np.nanmean(v[:,2]):6.2f}')
    return res
M20_23=[(['smer_sd'],['smer_sd']),(['sas'],['sas']),(['sns'],['sns']),(['kdh'],['kdh']),(['sme_rodina'],['sme_rodina']),(['olano'],['olano_a_priatelia_ku_a_za_ludi']),(['koalicia_ps_a_spolu'],['ps','demokrati'])]
run(E['nrsr2020'],E['nrsr2023'],M20_23,'FORWARD 2020 -> 2023 (given true national results)')
M23_20=[(b,a) for a,b in M20_23]
run(E['nrsr2023'],E['nrsr2020'],M23_20,'BACKWARD 2023 -> 2020 (out-of-sample for tuning)')
