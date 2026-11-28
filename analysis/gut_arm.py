"""Dysbiosis / gut-barrier arm of the triad network.
Host barrier genes from Hetionet + curated bacterial/microbial nodes + bridges."""
import bz2, json
from collections import defaultdict
import networkx as nx

with bz2.open('data/hetionet-v1.0.json.bz2','rt') as f:
    net=json.load(f)
nodes={}
for n in net['nodes']: nodes[(n['kind'],n['identifier'])]=n['name']
meta={}
for line in open('data/metaedges.tsv'):
    if line.startswith('metaedge'): continue
    p=line.rstrip('\n').split('\t')
    if len(p)>=2: meta[p[0]]=p[1]
nb=defaultdict(dict)
for e in net['edges']:
    s=tuple(e['source_id']);t=tuple(e['target_id'])
    mk=meta.get(f"{s[0]} - {e['kind']} - {t[0]}",'')
    nb[s][t]=mk; nb[t][s]=mk

# ---- host barrier genes (all present in Hetionet) ----
HOST={
 'TJP1':7082,'TJP2':9414,'OCLN':100506658,'JAM2':58494,'JAM3':83700,
 'MUC2':4583,'MUC5B':727897,'MUC20':200958,'CLDN1':9076,'CLDN4':1364,
 'CDH1':999,'CTNNB1':1499,'PRKCD':5580,'PARD6A':50855,'PARD6B':84612,
}
SEEDS={'ACE2':59272,'MAS1':4142,'FMO3':2328,'TLR4':7099,'FFAR3':2865}

# ---- curated microbial / dysbiosis nodes (NOT in Hetionet; human disease-biome literature) ----
# bacterial taxa (genus level) dysbiosis-associated
pathobionts=['Escherichia (pathobiont)','Enterococcus (pathobiont)','Streptococcus (pathobiont)','Parabacteroides']
commensals=['Akkermansia muciniphila','Faecalibacterium prausnitzii','Roseburia','Bifidobacterium','Lactobacillus','Eubacterium']
# bacterial products / pathways
products=['LPS (lipopolysaccharide)','Flagellin','TMA (gut)','SCFA (butyrate/propionate)','TMAO (circulating)','Mucin degradation']

G=nx.Graph()
# add host barrier genes + tight junction pathway (PC7_8276) + LPS processes from Hetionet
G.add_node('Bicellular tight junction', nt='cc')
G.add_node('Tight junction interactions', nt='pw')
for s,e in HOST.items():
    G.add_node(s, nt='host_barrier', entrez=e)
# Hetionet REAL edges among host barrier genes and to pathway/processes
for g1,e1 in HOST.items():
    for (nxt,mk),cnt in nb[('Gene',e1)].items():
        if nxt[0] in ('Gene','Pathway','Cellular Component','Biological Process','Molecular Function'):
            nm=nodes.get(nxt, str(nxt))
            if nm is None: continue
            # keep only relevant neighbors
            if nxt[0]=='Gene' and nm in HOST: G.add_edge(g1,nm, kind='GiG')
            elif nxt[0]=='Pathway' and 'tight junction' in nm.lower(): G.add_edge(g1,'Tight junction interactions',kind='GpPW')
            elif nxt[0]=='Cellular Component' and 'tight junction' in nm.lower(): G.add_edge(g1,'Bicellular tight junction',kind='GpCC')
print(f"Host-barrier Hetionet subgraph: {G.number_of_nodes()} nodes / {G.number_of_edges()} edges (real Hetionet edges where linked)")

# ---- bridges: host barrier <-> microbial products <-> triad seeds ----
# mechanistic bridges (curated from triad review + gut-heart axis literature)
bridges=[
 # gut barrier permeability feeds LPS to TLR4
 ('TJP1','LPS (lipopolysaccharide)'), ('OCLN','LPS (lipopolysaccharide)'), ('CLDN1','LPS (lipopolysaccharide)'),
 ('TJP1','Flagellin'),
 # microbial product -> receptor
 ('LPS (lipopolysaccharide)','TLR4'), ('Flagellin','TLR4'),
 # mucin degradation <-> pathobionts
 ('MUC2','Akkermansia muciniphila'), ('MUC2','Mucin degradation'), ('Mucin degradation','Escherichia (pathobiont)'),
 # TMA pathway
 ('TMA (gut)','TMAO (circulating)'), ('TMA (gut)','FMO3'), ('Parabacteroides','TMA (gut)'),
 ('Escherichia (pathobiont)','TMA (gut)'),
 # SCFA protective
 ('SCFA (butyrate/propionate)','FFAR3'), ('Akkermansia muciniphila','SCFA (butyrate/propionate)'),
 ('Faecalibacterium prausnitzii','SCFA (butyrate/propionate)'), ('Roseburia','SCFA (butyrate/propionate)'),
 ('Bifidobacterium','SCFA (butyrate/propionate)'), ('Lactobacillus','SCFA (butyrate/propionate)'),
]
for a,b in bridges:
    G.add_node(a, nt='bacterial' if a in pathobionts+commensals else 'product')
    G.add_node(b, nt='bacterial' if b in pathobionts+commensals else 'product')
    G.add_edge(a,b, kind='CURATED-BRIDGE')
# seeds
for s in SEEDS:
    if s not in G: G.add_node(s, nt='seed')
for a,b in bridges:
    if a in G and b in G: pass
# connect host barrier to seeds where 2-hop exists in Hetionet (honest: via gene-gene)
# report 2-hop shortest Hetionet paths host->seed
import itertools
def hop2(a,b):
    ea=HOST.get(a); eb=SEEDS.get(b)
    if not ea or not eb: return None
    for mid,mk1 in nb[('Gene',ea)].items():
        if mid[0]=='Gene' and ('Gene',eb) in nb[mid]:
            return nodes.get(mid,'')
    return None
print("\n2-hop Hetionet bridges host-barrier -> triad seed:")
for a in list(HOST)[:12]:
    for b in SEEDS:
        m=hop2(a,b)
        if m: print(f"   {a} -- {m} -- {b}")

json.dump({"nodes":list(G.nodes(data=True))[:0] if False else [{'n':n,'nt':d['nt']} for n,d in G.nodes(data=True)],
           "edges":[{'a':u,'b':v,'k':d.get('kind','')} for u,v,d in G.edges(data=True)]},
          open('analysis/gut_arm_network.json','w'), indent=0)
print("\nSaved analysis/gut_arm_network.json:", G.number_of_nodes(),"nodes /", G.number_of_edges(),"edges")
