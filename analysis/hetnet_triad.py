"""Hetionet-based computational enhancement of the atherosclerosis-ACE2-dysbiosis triad.
Expands targets, builds the triad network, and ranks repurposable candidates + affinity."""
import bz2, json
from collections import defaultdict, Counter

with bz2.open('data/hetionet-v1.0.json.bz2','rt') as f:
    net=json.load(f)

# ---------- node / edge index ----------
nodes={}
for n in net['nodes']:
    nodes[(n['kind'],n['identifier'])]=n['name']

meta={}
for line in open('data/metaedges.tsv'):
    if line.startswith('metaedge'): continue
    parts=line.rstrip('\n').split('\t')
    if len(parts)>=2: meta[parts[0]]=parts[1]

# adjacency with metaedge labels
nbr=defaultdict(set)
nbr_meta=defaultdict(dict)   # neighbor -> {metanode_metaedge: count}
for e in net['edges']:
    src=tuple(e['source_id']); tgt=tuple(e['target_id'])
    mk=meta.get(f"{src[0]} - {e['kind']} - {tgt[0]}", '')
    nbr[src].add(tgt); nbr[tgt].add(src)
    nbr_meta[src][(tgt,mk)]=nbr_meta[src].get((tgt,mk),0)+1
    nbr_meta[tgt][(src,mk)]=nbr_meta[tgt].get((src,mk),0)+1

# ---------- seed genes (Entrez ids) ----------
TRIAD={"ACE2":59272,"MAS1":4142,"FMO3":2328,"TLR4":7099,"FFAR3":2865,"FFAR2":2867,"CUTC":51076}
ATH='DOID:1936'

# ---------- 1. Expanded targets: disease-neighbors + gene interactors ----------
def gene_name(eid): return nodes.get(('Gene',eid), '')

# (a) genes associated/up/down with atherosclerosis (Disease-Gene edges)
ath_genes=[]
for eid in nbr[( 'Disease', ATH )]:
    if eid[0]=='Gene':
        ath_genes.append(eid[1])
print("Atherosclerosis-neighbor genes (DaG/DuG/DdG):", len(ath_genes))

# (b) 1-hop gene-neighbors (GiG/Gr>G/GcG) of triad seeds
seed_genes=list(TRIAD.values())
expanded=set(seed_genes)
for g in seed_genes:
    for eid,_ in nbr_meta[('Gene',g)]:
        if eid[0]=='Gene':
            expanded.add(eid[1])
expanded_gene_neighbors = expanded - set(seed_genes)
print("Triad gene 1-hop interactors (GiG/Gr>G/GcG):", len(expanded_gene_neighbors))

# combine: disease genes + triad interactors -> expanded target set
targets = sorted(set(ath_genes) | expanded)
print("Combined expanded target set:", len(targets))
json.dump({"atherosclerosis_genes":[gene_name(x) or x for x in ath_genes],
           "triad_interactors": sorted(gene_name(x) or str(x) for x in expanded_gene_neighbors)[:400],
           "combined": sorted(gene_name(x) or str(x) for x in targets)},
          open('analysis/hetnet_expanded_targets.json','w'), indent=1)

# ---------- 2. Triad computational network (subgraph) ----------
# nodes: disease, seed genes, expanded genes, compounds binding them
net_nodes=set([('Disease',ATH)])
all_genes=set(targets)
for g in all_genes: net_nodes.add(('Gene',g))
# compounds interacting (binds/up/down) with target genes -> candidate space
compounds=set()
for g in all_genes:
    for eid,_ in nbr_meta[('Gene',g)]:
        if eid[0]=='Compound':
            compounds.add(eid)
for c in compounds: net_nodes.add(c)

# build induced subgraph edges
def key(eid): return eid[0]+":"+str(eid[1])
sub_edges=set()
for e in net['edges']:
    src=tuple(e['source_id']); tgt=tuple(e['target_id'])
    if src in net_nodes and tgt in net_nodes:
        sub_edges.add((key(src),key(tgt),meta.get(f"{src[0]} - {e['kind']} - {tgt[0]}", '')))
print("Triad network: %d nodes, %d edges" % (len(net_nodes), len(sub_edges)))
json.dump({"nodes":[key(x) for x in sorted(net_nodes)],
           "edges":sorted(sub_edges),
           "metaedges":sorted(set(me for _,_,me in sub_edges))},
          open('analysis/hetnet_triad_network.json','w'), indent=0)
