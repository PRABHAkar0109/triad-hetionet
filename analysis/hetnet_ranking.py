"""Corrected: expanded-target compound binders + network centrality for the triad genes."""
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
nbr_meta=defaultdict(dict)
for e in net['edges']:
    s=tuple(e['source_id']); t=tuple(e['target_id'])
    mk=meta.get(f"{s[0]} - {e['kind']} - {t[0]}", '')
    nbr_meta[s][(t,mk)]=nbr_meta[s].get((t,mk),0)+1
    nbr_meta[t][(s,mk)]=nbr_meta[t].get((s,mk),0)+1

ATH=('Disease','DOID:1936')
TRIAD_SEEDS=[('Gene',59272),('Gene',4142),('Gene',2328),('Gene',7099),('Gene',2865),('Gene',2867),('Gene',51076)]

# expanded gene set (disease genes + triad 1-hop gene interactors)
expanded=set()
for nb_,mk in nbr_meta[ATH]:
    if nb_[0]=='Gene': expanded.add(nb_)
for g in TRIAD_SEEDS:
    for nb_,mk in nbr_meta[g]:
        if nb_[0]=='Gene': expanded.add(nb_)
print("expanded genes:", len(expanded))

# compounds binding expanded genes (CbG/CuG/CdG counts as evidence)
comp_ev=defaultdict(int)
comp_bind=defaultdict(list)
for g in expanded:
    for (nb_,mk),cnt in nbr_meta[g].items():
        if nb_[0]=='Compound':
            comp_ev[nb_]+=cnt
            comp_bind[nb_].append((nodes.get(g,str(g)), mk))
print("distinct compounds touching expanded targets:", len(comp_ev))

# ---- build NetworkX triad network for centrality ----
G=nx.Graph()
G.add_node('ATH')
for g in expanded: G.add_node(('g',g[1]))
for nb_ in comp_ev: G.add_node(('c',nb_[1]))
for g in expanded:
    for (nb_,mk) in nbr_meta[g].items():
        if nb_[0]=='Gene': G.add_edge(('g',g[1]),('g',nb_[1]),k=1)
        elif nb_[0]=='Compound': G.add_edge(('g',g[1]),('c',nb_[1]),k=1)
for nb_,mk in nbr_meta[ATH]:
    if nb_[0]=='Gene': G.add_edge('ATH',('g',nb_[1]),k=1)
print("network: nodes",G.number_of_nodes(),"edges",G.number_of_edges())

deg=nx.degree_centrality(G)
# rank target genes by centrality
gene_cent=[(nodes.get(('Gene',g[1]), str(g[1])), g[1], round(deg[('g',g[1])],4)) for g in expanded if ('g',g[1]) in deg]
gene_cent.sort(key=lambda x:-x[2])
print("\n== Top 25 expanded targets by network centrality ==")
for name,eid,c in gene_cent[:25]:
    tag=' <seed>' if eid in [s[1] for s in TRIAD_SEEDS] else ''
    print(f"  {c:.4f}  {name} (entrez {eid}){tag}")

# ---- compound ranking: bind evidence + how many targets + network closeness ----
compound_scores=[]
for nb_,cnt in comp_ev.items():
    ct=len(set(t for t,mk in comp_bind[nb_]))
    # closeness to disease/seeds via 2-step: count seed genes it binds
    seeds_touched=sum(1 for t,mk in comp_bind[nb_] if t in [nodes.get(s,str(s)) for s in TRIAD_SEEDS])
    compound_scores.append((nodes.get(nb_,str(nb_)), nb_[1], cnt, ct, seeds_touched))
compound_scores.sort(key=lambda x:(-x[4],-x[2]))
print("\n== Repurposable candidates: compounds binding expanded targets (top 30) ==")
for name,cid,cnt,nt,st in compound_scores[:30]:
    seedmark=' *seed-binding' if st>0 else ''
    print(f"  ev={cnt:3d} targets={nt:3d} {name} ({cid}){seedmark}")

json.dump({
  "expanded_gene_count":len(expanded),
  "top_targets_by_centrality": gene_cent[:50],
  "top_compounds": [dict(zip(['name','id','evidence','n_targets','n_seed_targets'],c)) for c in compound_scores[:60]],
  "compound_touching_count": len(comp_ev),
}, open('analysis/hetnet_ranking.json','w'), indent=1)
print("\nSaved analysis/hetnet_ranking.json")
