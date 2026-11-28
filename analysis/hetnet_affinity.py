"""Target-affinity plan: high-confidence seed-gene binders (CbG) with docking-ready set."""
import bz2, json
from collections import defaultdict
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

TRIAD={"ACE2":59272,"MAS1":4142,"FMO3":2328,"TLR4":7099,"FFAR3":2865,"FFAR2":2867,"CUTC":51076}
# seed-gene CbG binders (docking-high-confidence: direct drug-target binding edges)
affinity=[]
for sym,eid in TRIAD.items():
    for (nb_,mk),cnt in nbr_meta[('Gene',eid)].items():
        if nb_[0]=='Compound' and mk in ('CbG','CdG','CuG'):
            affinity.append({"target":sym,"target_entrez":eid,"compound":nodes.get(nb_,str(nb_)),
                             "drugbank":nb_[1],"metaedge":mk,"evidence":cnt,"class":"docking-ready (direct binding)"})
# dedupe by (target, compound)
seen=set(); aff=[]
for a in affinity:
    k=(a['target'],a['drugbank'])
    if k not in seen: seen.add(k); aff.append(a)
aff.sort(key=lambda x:(-x['evidence'], x['target']))
print("== Target-affinity plan: direct Hetionet compound-target binding edges (docking-ready) ==")
for a in aff[:40]:
    print(f"  {a['target']:6s} <- {a['metaedge']} -- {a['compound']} ({a['drugbank']})  ev={a['evidence']}")
json.dump(aff, open('analysis/hetnet_affinity.json','w'), indent=1)
print("Saved analysis/hetnet_affinity.json |", len(aff), "pairs")
