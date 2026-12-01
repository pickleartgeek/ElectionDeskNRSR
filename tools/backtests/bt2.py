import json, numpy as np
from scipy.optimize import nnls, lsq_linear
E=json.load(open('elections.json'))
PK=['smer_sd','ps','demokrati','hlas_sd','olano_a_priatelia_ku_a_za_ludi','kdh','sas','sns','republika','szovetseg_aliancia','sme_rodina','lsns']
A=dict(zip(PK,[.9,.05,.1,1,.25,.3,.1,.8,.35,.35,.6,.25]))   # Pellegrini
B=dict(zip(PK,[.03,.9,.9,.15,.5,.8,.85,.05,.08,.65,.2,.03])) # Korcok
t={k:(A[k]+.04)/(A[k]+B[k]+.08) for k in PK}
E23=E['nrsr2023']; R2=E['prez2024_kolo2']
codes=[c for c in R2['municipalities'] if c in E23['municipalities'] and R2['municipalities'][c]['total_votes']>0 and E23['municipalities'][c]['total_votes']>0]
Vm=np.array([[E23['municipalities'][c]['votes'].get(k,0) for k in PK] for c in codes],float)
other=np.array([E23['municipalities'][c]['total_votes'] for c in codes],float)-Vm.sum(1)
pel=np.array([R2['municipalities'][c]['votes'].get('peter_pellegrini',0) for c in codes],float)
kor=np.array([R2['municipalities'][c]['votes'].get('ivan_korcok',0) for c in codes],float)
tv=pel+kor; actshare=pel/tv*100; w=tv
tt=np.array([t[k] for k in PK])
pred=(Vm@tt)/(Vm.sum(1))*100            # model: share among the listed parties
# national
nat_pred=(Vm@tt).sum()/Vm.sum()*100; nat_act=pel.sum()/tv.sum()*100
print(f'municipalities {len(codes)}; NRSR2023 votes covered by the 12 modelled parties: {Vm.sum()/ (Vm.sum()+other.sum())*100:.1f}% (rest = small parties / not modelled)')
print(f'National Pellegrini share: model {nat_pred:.2f}%  actual {nat_act:.2f}%  (error {nat_pred-nat_act:+.2f} pp)')
def rep(p,label):
    e=p-actshare; rm=np.sqrt(np.average(e**2,weights=w)); mae=np.average(abs(e),weights=w)
    win=((p>50)==(actshare>50)); print(f'{label:34s} RMSE {rm:5.2f} pp  MAE {mae:5.2f} pp  winner correct in {win.mean()*100:4.1f}% of municipalities ({np.average(win,weights=w)*100:4.1f}% of votes)  corr {np.corrcoef(p,actshare)[0,1]:.3f}')
rep(pred,'default affinities (app)')
rep(pred+(nat_act-nat_pred),'default + true national shift')
rep(np.full(len(codes),nat_act),'null: national share everywhere')
# ceiling: fit t
Xw=(Vm/Vm.sum(1,keepdims=True))*np.sqrt(w)[:,None]; yw=(actshare/100)*np.sqrt(w)
fit=lsq_linear(Xw,yw,bounds=(0,1)).x
rep((Vm@fit)/Vm.sum(1)*100,'IN-SAMPLE best-fit transfers (ceiling)')
print('party            default t   best-fit t  (share of Pellegrini among that party\'s 2023 voters)')
for k,a,b in zip(PK,tt,fit): print(f'  {k[:28]:28s} {a:5.2f}      {b:5.2f}')
# 2019 cross check: Caputova R2 vs 2020? skip
