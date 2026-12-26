import json, csv, os, statistics
from scipy.stats import mannwhitneyu
BASE=os.path.expanduser('~/workspace/your_files/Mangrove_Bacillus_Sundarbans/upgrade')
KD={'A':1.8,'R':-4.5,'N':-3.5,'D':-3.5,'C':2.5,'Q':-3.5,'E':-3.5,'G':-0.4,'H':-3.2,'I':4.5,'L':3.8,'K':-3.9,'M':1.9,'F':2.8,'P':-1.6,'S':-0.8,'T':-0.7,'W':-0.9,'Y':-1.3,'V':4.2}
def metrics(seq):
    n=len(seq); pct=lambda s:100*sum(c in s for c in seq)/n
    de=pct(set('DE')); kr=pct(set('KR'))
    return dict(length=n, acidic_DE_pct=de, basic_KR_pct=kr, aromatic_FWY_pct=pct(set('FWY')),
      hydrophobic_pct=pct(set('AILMFWVY')), gravy=sum(KD[c] for c in seq)/n,
      proteinaseK_per100=pct(set('AEFILTVWY')), trypsin_per100=kr, net_charge_proxy=kr-de)
rows=[]
for group,label in [('halophilic','halophilic_bacillaceae'),('reference','bacillus_reference')]:
    reps=json.load(open(f'{BASE}/data_v3/{group}_reps_v3.json'))
    for r in reps:
        m=metrics(r['seq'])
        rows.append(dict(group=label, accession=r['Entry'], species=r['species'], organism=r['Organism'],
            protein=r['Protein names'], reviewed=r.get('Reviewed',''), signal_peptide='yes' if r.get('Signal peptide') else 'no',
            query_genus=r['query_genus'], **m, sequence=r['seq']))
# overlap check
from collections import Counter
sp=[r['species'] for r in rows]; print('total',len(rows),'unique species',len(set(sp)),'dup species',[s for s,c in Counter(sp).items() if c>1])
seqs=[r['sequence'] for r in rows]; print('unique seqs',len(set(seqs)))
keys=['length','acidic_DE_pct','basic_KR_pct','aromatic_FWY_pct','hydrophobic_pct','gravy','proteinaseK_per100','trypsin_per100','net_charge_proxy']
def cliffs(a,b):
    gt=sum(1 for x in a for y in b if x>y); lt=sum(1 for x in a for y in b if x<y)
    return (gt-lt)/(len(a)*len(b))
def summarise(subset,label):
    out={}
    print('\n',label)
    for k in keys:
        a=[r[k] for r in subset if r['group']=='halophilic_bacillaceae']
        b=[r[k] for r in subset if r['group']=='bacillus_reference']
        if len(a)<3 or len(b)<3: print(k,'n too small',len(a),len(b)); continue
        u,p=mannwhitneyu(a,b,alternative='two-sided')
        out[k]=dict(n_halo=len(a),n_ref=len(b),mean_halo=statistics.mean(a),sd_halo=statistics.pstdev(a),median_halo=statistics.median(a),
                    mean_ref=statistics.mean(b),sd_ref=statistics.pstdev(b),median_ref=statistics.median(b),p=p,cliffs_delta=cliffs(a,b))
        print(f"{k:22s} halo {statistics.mean(a):8.3f} (med {statistics.median(a):8.3f}, n={len(a)})  ref {statistics.mean(b):8.3f} (med {statistics.median(b):8.3f}, n={len(b)})  p={p:.3g}  delta={cliffs(a,b):+.3f}")
    return out
summary={'n_total':len(rows),'n_halo':sum(r['group']=='halophilic_bacillaceae' for r in rows),
         'n_ref':sum(r['group']=='bacillus_reference' for r in rows),
         'all':summarise(rows,'ALL 153'),
         'length_330_430':summarise([r for r in rows if 330<=r['length']<=430],'LENGTH-MATCHED 330-430 aa'),
         'length_300_450':summarise([r for r in rows if 300<=r['length']<=450],'LENGTH 300-450 aa')}
json.dump(summary,open(f'{BASE}/data_v3/summary_v3.json','w'),indent=1)
# CSV without sequence
with open(f'{BASE}/data_v3/cellulase_sequence_metrics_v3.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=[k for k in rows[0] if k!='sequence']); w.writeheader()
    for r in rows: w.writerow({k:v for k,v in r.items() if k!='sequence'})
with open(f'{BASE}/data_v3/cellulase_sequences_v3.fasta','w') as f:
    for r in rows:
        f.write(f">{r['accession']} {r['species']} | {r['group']} | {r['protein']}\n")
        for i in range(0,len(r['sequence']),60): f.write(r['sequence'][i:i+60]+'\n')
print('\nwrote csv/fasta/summary')
