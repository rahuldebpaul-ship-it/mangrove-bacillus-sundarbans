import urllib.request, urllib.parse, csv, io, json, collections, statistics, os
BASE=os.path.expanduser('~/workspace/your_files/Mangrove_Bacillus_Sundarbans/upgrade/data_v3')
HALO=['Halobacillus','Oceanobacillus','Virgibacillus','Salinibacillus','Alkalihalobacillus','Shouchella','Lentibacillus','Salimicrobium','Piscibacillus','Thalassobacillus','Terribacillus','Gracilibacillus','Aquisalibacillus','Sediminibacillus','Pontibacillus','Halolactibacillus','Alkalibacillus','Salisediminibacterium','Amphibacillus','Jeotgalibacillus','Filobacillus','Marinibacillus','Tenuibacillus','Salipaludibacillus','Halalkalibacillus','Alteribacillus','Salsuginibacillus']
REF=['Bacillus','Priestia','Peribacillus','Metabacillus','Cytobacillus','Neobacillus','Lysinibacillus','Rossellomorea','Heyndrickxia','Sutcliffiella','Fictibacillus','Solibacillus','Mesobacillus']
FIELDS='accession,id,protein_name,organism_name,organism_id,length,ec,ft_signal,sequence,reviewed'
def fetch(genus):
    q=f'(protein_name:endoglucanase) AND (taxonomy_name:{genus}) AND (length:[300 TO 750])'
    url='https://rest.uniprot.org/uniprotkb/search?'+urllib.parse.urlencode({'query':q,'format':'tsv','fields':FIELDS,'size':'500'})
    req=urllib.request.Request(url, headers={'User-Agent':'Jarvis research for Rahul Deb Paul'})
    with urllib.request.urlopen(req, timeout=60) as r:
        text=r.read().decode()
    rows=list(csv.DictReader(io.StringIO(text), delimiter='\t'))
    for row in rows: row['query_genus']=genus
    return rows
allrows={}
for group,genera in [('halophilic',HALO),('reference',REF)]:
    rows=[]
    for g in genera:
        r=fetch(g); print(group,g,len(r)); rows+=r
    allrows[group]=rows
    with open(f'{BASE}/{group}_raw_v3.tsv','w',newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter='\t'); w.writeheader(); w.writerows(rows)
    # filter
    std=set('ACDEFGHIKLMNPQRSTVWY')
    kept=[]
    allowed=set(HALO if group=='halophilic' else REF)
    for r in rows:
        org=r['Organism']; parts=org.split()
        if not parts or parts[0] not in allowed: continue
        if len(parts)<2 or parts[1] in ('sp.','spp.'): continue
        if 'Fragment' in r['Protein names']: continue
        seq=r['Sequence'].strip().upper()
        if not seq or set(seq)-std: continue
        if not (300<=len(seq)<=750): continue
        r['species']=' '.join(parts[:2]); r['seq']=seq; kept.append(r)
    # exact duplicate sequences: prefer reviewed
    byseq={}
    for r in sorted(kept, key=lambda x:(x.get('Reviewed')!='reviewed', x['Entry'])):
        byseq.setdefault(r['seq'], r)
    kept=list(byseq.values())
    # one per species: reviewed first, then length closest to species median, then accession
    bysp=collections.defaultdict(list)
    for r in kept: bysp[r['species']].append(r)
    reps=[]
    for sp,cands in bysp.items():
        med=statistics.median(len(c['seq']) for c in cands)
        reps.append(sorted(cands, key=lambda x:(x.get('Reviewed')!='reviewed', abs(len(x['seq'])-med), x['Entry']))[0])
    print(group,'raw',len(rows),'after filters+dedup',len(kept),'species reps',len(reps))
    print(' genera in reps', collections.Counter(r['species'].split()[0] for r in reps))
    with open(f'{BASE}/{group}_reps_v3.json','w') as f: json.dump(reps,f,indent=1)
