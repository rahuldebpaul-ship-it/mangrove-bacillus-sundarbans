import csv, json, os, random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
BASE=os.path.expanduser('~/workspace/your_files/Mangrove_Bacillus_Sundarbans/upgrade')
rows=list(csv.DictReader(open(f'{BASE}/data_v3/cellulase_sequence_metrics_v3.csv')))
for r in rows:
    for k in ['length','acidic_DE_pct','basic_KR_pct','aromatic_FWY_pct','hydrophobic_pct','gravy','proteinaseK_per100','net_charge_proxy']:
        r[k]=float(r[k])
S=json.load(open(f'{BASE}/data_v3/summary_v3.json'))
halo=[r for r in rows if r['group']=='halophilic_bacillaceae']
ref=[r for r in rows if r['group']=='bacillus_reference']
# FIGURE
random.seed(7)
panels=[('length','Enzyme length (aa)'),('acidic_DE_pct','Acidic D+E (%)'),('aromatic_FWY_pct','Aromatic F+W+Y (%)'),
        ('basic_KR_pct','Basic K+R (%)'),('net_charge_proxy','Net charge proxy\n(K+R minus D+E, per 100 aa)'),
        ('proteinaseK_per100','Proteinase K sites\n(per 100 aa)')]
fig,axes=plt.subplots(2,3,figsize=(11,6.2))
for ax,(key,title) in zip(axes.flat,panels):
    data=[[r[key] for r in halo],[r[key] for r in ref]]
    bp=ax.boxplot(data, patch_artist=True, widths=0.55, medianprops=dict(color='black',linewidth=1.4))
    for patch,c in zip(bp['boxes'],['#2a9d8f','#e9c46a']): patch.set_facecolor(c); patch.set_alpha(0.75)
    for i,d in enumerate(data,1):
        ax.scatter([i+random.uniform(-0.16,0.16) for _ in d], d, s=9, color='#264653', alpha=0.45, zorder=3)
    p=S['all'][key]['p']
    ax.set_title(f"{title}\np = {p:.2g}", fontsize=10)
    ax.set_xticks([1,2]); ax.set_xticklabels([f"Halophilic\nn={len(halo)}",f"Bacillus ref.\nn={len(ref)}"],fontsize=8.5)
    ax.grid(axis='y',alpha=0.25)
fig.suptitle('Endoglucanase sequence composition: 153 species-level sequences',fontsize=13,weight='bold')
fig.tight_layout(rect=[0,0,1,0.95])
os.makedirs(f'{BASE}/figures',exist_ok=True)
fig.savefig(f'{BASE}/figures/sequence_metrics_v3_153.png',dpi=300)
plt.close(fig)
# DOCX
doc=Document()
for s in doc.sections: s.top_margin=s.bottom_margin=Inches(0.7); s.left_margin=s.right_margin=Inches(0.8)
style=doc.styles['Normal']; style.font.name='Calibri'; style.font.size=Pt(11)
t=doc.add_heading('Mangrove Bacillus Upgrade v3: 153-Species Cellulase Sequence Analysis',level=0)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('Rahul Deb Paul — Biotechnology, BRAC University, Dhaka, Bangladesh\n26 December 2026'); r.font.size=Pt(11)
doc.add_heading('Simple summary',1)
doc.add_paragraph('I expanded the dataset from 72 to 153 species-level endoglucanase sequences: 88 from halophilic or haloalkaliphilic Bacillaceae genera and 65 from Bacillus sensu lato reference genera. One sequence was kept per species, so the same species does not count many times.')
doc.add_paragraph('The bigger dataset changed the story in an important way. In the full dataset, halophilic enzymes still look more acidic and lower in aromatic residues. But when I compared only enzymes of similar length (330–430 amino acids), the acidic and aromatic differences mostly disappeared. The difference that stayed strong was charge: halophilic enzymes had fewer basic residues (K+R) and a more negative net charge. Proteinase K cleavage-site density was almost the same in the full dataset, so salt-associated enzymes should not be assumed to be protease-resistant.')
doc.add_paragraph('For BioLoop, this means mangrove and salt-associated Bacillus are still a good screening source, but each isolate must be tested for real cellulase activity and real protease survival in the lab. Sequence composition alone cannot prove it.')
doc.add_heading('Why 150 sequences?',1)
doc.add_paragraph('The first upgrade used 19 sequences. The second used 72. A larger species-level dataset reduces the chance that a few unusual enzymes decide the result. I did not force the number to exactly 150. After clean filtering, 153 species remained, and I kept all of them.')
doc.add_heading('Methods',1)
doc.add_paragraph('Sequences were retrieved from UniProt on 26 December 2026 using the protein name “endoglucanase” and a length range of 300–750 amino acids.')
doc.add_paragraph('Halophilic group genera: Halobacillus, Oceanobacillus, Virgibacillus, Salinibacillus, Alkalihalobacillus, Shouchella, Lentibacillus, Salimicrobium, Piscibacillus, Thalassobacillus, Terribacillus, Gracilibacillus, Aquisalibacillus, Sediminibacillus, Pontibacillus, Halolactibacillus, Alkalibacillus, Salisediminibacterium, Amphibacillus, Jeotgalibacillus, Salipaludibacillus, Halalkalibacillus, Alteribacillus and Salsuginibacillus.')
doc.add_paragraph('Reference group genera: Bacillus, Priestia, Peribacillus, Metabacillus, Cytobacillus, Neobacillus, Lysinibacillus, Rossellomorea, Heyndrickxia, Sutcliffiella, Fictibacillus, Solibacillus and Mesobacillus. Thermophilic genera such as Anoxybacillus, Aeribacillus, Parageobacillus and Ureibacillus were left out so heat adaptation does not confuse the salt comparison.')
bullets=['Removed unnamed “sp.” entries and fragments.',
 'Removed sequences with non-standard amino-acid letters.',
 'Removed exact duplicate sequences.',
 'Kept one representative sequence per species. Reviewed entries were preferred; otherwise the sequence closest to the species median length was kept.',
 'The organism genus had to match the predefined genus list. This removed former-Bacillus entries now placed in other families, such as Paenibacillus and Alicyclobacillus.',
 'Calculated length, acidic D+E %, basic K+R %, aromatic F+W+Y %, hydrophobic %, GRAVY, Proteinase K site proxy per 100 amino acids, trypsin site proxy (K+R) and net charge proxy (K+R minus D+E).',
 'Compared groups with the Mann–Whitney U test and Cliff’s delta effect size. I also ran a length-matched sensitivity analysis using only 330–430 amino-acid enzymes.']
for b in bullets: doc.add_paragraph(b,style='List Bullet')
def fmt_p(p):
    return f"{p:.2g}" if p>=0.001 else f"{p:.1e}"
def add_table(title,data):
    doc.add_heading(title,1)
    labels=[('length','Length (aa)'),('acidic_DE_pct','Acidic D+E (%)'),('basic_KR_pct','Basic K+R (%)'),
            ('aromatic_FWY_pct','Aromatic F+W+Y (%)'),('hydrophobic_pct','Hydrophobic (%)'),('gravy','GRAVY'),
            ('proteinaseK_per100','Proteinase K sites /100 aa'),('net_charge_proxy','Net charge proxy /100 aa')]
    table=doc.add_table(rows=1,cols=5); table.style='Light Grid Accent 1'; table.alignment=WD_TABLE_ALIGNMENT.CENTER
    hdr=['Measure','Halophilic mean','Reference mean','p-value',"Cliff's delta"]
    for i,h in enumerate(hdr): table.rows[0].cells[i].text=h
    for key,label in labels:
        d=data[key]; cells=table.add_row().cells
        cells[0].text=label
        cells[1].text=f"{d['mean_halo']:.2f} (n={d['n_halo']})"
        cells[2].text=f"{d['mean_ref']:.2f} (n={d['n_ref']})"
        cells[3].text=fmt_p(d['p']); cells[4].text=f"{d['cliffs_delta']:+.2f}"
    doc.add_paragraph('Cliff’s delta near 0 means little separation between groups. Values around 0.33 are medium and around 0.47 or more are large.',style='Intense Quote')
add_table('Results: full dataset (153 species)',S['all'])
doc.add_paragraph('In the full dataset, halophilic enzymes were shorter on average (363 vs 440 amino acids), more acidic (14.11% vs 12.76% D+E), lower in aromatic residues (6.41% vs 8.38% F+W+Y), lower in basic residues (10.14% vs 10.61% K+R) and more negatively charged (net charge proxy −3.97 vs −2.15 per 100 amino acids). Proteinase K site density was almost identical (50.50 vs 49.99 per 100 amino acids, p = 0.66).')
doc.add_picture(f'{BASE}/figures/sequence_metrics_v3_153.png',width=Inches(6.4))
last_paragraph=doc.paragraphs[-1]; last_paragraph.alignment=WD_ALIGN_PARAGRAPH.CENTER
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('Figure 1. Endoglucanase composition in 88 halophilic Bacillaceae species and 65 Bacillus sensu lato reference species.'); r.italic=True; r.font.size=Pt(9)
add_table('Sensitivity check: length-matched enzymes only (330–430 aa)',S['length_330_430'])
doc.add_paragraph('This check is important because the reference group contains many longer, multi-domain enzymes, while most halophilic enzymes are about 350 amino acids. In the length-matched subset (84 halophilic vs 34 reference), acidic content was almost the same (14.10% vs 14.04%, p = 0.41) and aromatic content was also similar (6.16% vs 6.38%, p = 0.23). Basic K+R stayed lower in halophilic enzymes (10.23% vs 10.89%, p = 0.00011), and net charge stayed more negative (−3.87 vs −3.16, p = 0.00045). Proteinase K sites were slightly lower in the halophilic subset (50.39 vs 51.63 per 100 amino acids, p = 0.025), but this small difference does not prove protease resistance.')
doc.add_heading('What changed from v2?',1)
doc.add_paragraph('Version 2, with 72 sequences, suggested a clear acidic and aromatic salt-adaptation signal and more Proteinase K sites in halophilic enzymes. Version 3 shows that part of that signal came from enzyme length and domain architecture, not salt adaptation alone. The stronger and more honest conclusion is: halophilic endoglucanases tend to carry a more negative surface-charge pattern, mainly through fewer basic residues, while protease sensitivity must be tested experimentally.')
doc.add_heading('Link to BioLoop and the Sundarbans',1)
doc.add_paragraph('Sundarbans Bacillus isolates T2-D2 and C1-BT were reported as strong cellulase producers, but their cellulase gene sequences were not available in the sources checked. Halophilic Bacillaceae sequences were therefore used as comparators, not as proof of the Sundarbans strains’ own sequences. The next step is screening local isolates for cellulase activity, protease activity and enzyme survival after protease challenge, then sequencing the best isolate.')
doc.add_paragraph('The three screening primer assays from the earlier upgrade remain unchanged: Halobacillus mangrovi endoglucanase (420 bp), Bacillus subtilis eglS (470 bp) and Bacillus pumilus eglA (440 bp). They are still in-silico candidates and need Primer-BLAST, PCR and Sanger sequencing validation.')
doc.add_heading('Limits',1)
for b in ['Most sequences are unreviewed UniProt entries, so annotation quality varies.',
 'Genus-level grouping is a proxy. Not every species in a halophilic genus was proven to grow at the same salt level, and a few reference Bacillus species are halotolerant.',
 'Enzyme families and domain architecture differ between groups. The length-matched analysis reduces this problem but does not remove it fully.',
 'Cleavage-site counting includes buried residues. It cannot prove whether a folded enzyme survives protease attack.',
 'No wet-lab result is claimed in this report.']:
    doc.add_paragraph(b,style='List Bullet')
doc.add_heading('Files',1)
for b in ['data_v3/cellulase_sequence_metrics_v3.csv — metrics for all 153 species',
 'data_v3/cellulase_sequences_v3.fasta — all 153 sequences',
 'data_v3/summary_v3.json — full statistics',
 'data_v3/halophilic_raw_v3.tsv and data_v3/reference_raw_v3.tsv — raw UniProt retrievals',
 'figures/sequence_metrics_v3_153.png — Figure 1',
 'scripts/fetch_v3.py and scripts/analyse_v3.py — reproducible retrieval and analysis']:
    doc.add_paragraph(b,style='List Bullet')
doc.add_heading('References',1)
for reftext in ['UniProt Consortium. UniProt: the Universal Protein Knowledgebase. Accessed 26 December 2026. https://www.uniprot.org',
 'Biswas, R. et al. (2020). Isolation and characterization of cellulolytic Bacillus isolates from the Sundarbans. Annals of Microbiology. DOI: 10.1186/s13213-020-01606-4']:
    doc.add_paragraph(reftext)
out=f'{BASE}/Mangrove_Bacillus_Upgrade_Report_v3_153_2026-12-26.docx'
doc.save(out); print(out)
