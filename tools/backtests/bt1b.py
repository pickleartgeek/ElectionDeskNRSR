import json, numpy as np
E=json.load(open('elections.json')); W=json.load(open('appw.json'))
def go(eb,et,MAP,label):
    Eb,Et=E[eb],E[et]; codes=[c for c in Et['municipalities'] if c in Eb['municipalities'] and Et['municipalities'][c]['total_votes']>30 and Eb['municipalities'][c]['total_votes']>30]
    w=np.array([Et['municipalities'][c]['total_votes'] for c in codes],float)
    def sh(E_,c,ss): m=E_['municipalities'][c]; return sum(m['votes'].get(s,0) for s in ss)/m['total_votes']*100
    R={'uniform':[],'APP real weights':[]}; per=[]
    for sb,st in MAP:
        b=np.array([sh(Eb,c,sb if isinstance(sb,list) else [sb]) for c in codes]); a=np.array([sh(Et,c,st) for c in codes])
        B=np.average(b,weights=w); A=np.average(a,weights=w); d=A-B
        wt=np.array([W[eb]['w'][sb[0] if isinstance(sb,list) else sb][c] for c in codes]); 
        for k,p in (('uniform',b+d),('APP real weights',b+d*wt)):
            p=np.maximum(p,0); p=p*(A/np.average(p,weights=w)); R[k].append(np.sqrt(np.average((p-a)**2,weights=w)))
        per.append((st[0][:9],round(R['uniform'][-1],2),round(R['APP real weights'][-1],2)))
    print(f'\n{label}: mean RMSE uniform {np.mean(R["uniform"]):.2f}  APP {np.mean(R["APP real weights"]):.2f}')
    print('  per party (uniform, app):',per)
M=[('smer_sd',['smer_sd']),('sas',['sas']),('sns',['sns']),('kdh',['kdh']),('sme_rodina',['sme_rodina']),('olano',['olano_a_priatelia_ku_a_za_ludi']),('koalicia_ps_a_spolu',['ps','demokrati'])]
go('nrsr2020','nrsr2023',M,'FORWARD 2020->2023')
M2=[('smer_sd',['smer_sd']),('sas',['sas']),('sns',['sns']),('kdh',['kdh']),('sme_rodina',['sme_rodina']),('olano_a_priatelia_ku_a_za_ludi',['olano']),('ps',['koalicia_ps_a_spolu'])]
go('nrsr2023','nrsr2020',M2,'BACKWARD 2023->2020')
