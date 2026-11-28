"""Rank repurposable candidates + target-affinity plan from Hetionet."""
import bz2, json
from collections import defaultdict

with bz2.open('data/hetionet-v1.0.json.bz2','rt') as f:
    net=json.load(f)

nodes={}
for n in net['nodes']:
    nodes[(n['kind'],n['identifier'])]=n['name']

meta={}
for line in open('data/metaedges.tsv'):
    if line.startswith('metaedge'): continue
    p=line.rstrip('\n').split('\t')
    if len(p)>=2: meta[p[0]]=p[1]

nbr_meta=defaultdict(dict)
nbr=defaultdict(set)
for e in net['edges']:
    s=tuple(e['source_id']); t=tuple(e['target_id'])
    mk=meta.get(f"{s[0]} - {e['kind']} - {t[0]}", '')
    nbr_meta[s][(t,mk)]=nbr_meta[s].get((t,mk),0)+1
    nbr_meta[t][(s,mk)]=nbr_meta[t].get((s,mk),0)+1
    nbr[s].add(t); nbr[t].add(s)

ATH='DOID:1936'
TRIAD={"ACE2":59272,"MAS1":4142,"FMO3":2328,"TLR4":7099,"FFAR3":2865,"FFAR2":2867,"CUTC":51076}
def cname(x): return nodes.get(x, str(x))

# ---------- A. Compounds that TREAT atherosclerosis ----------
treat=[]
for cid in nbr[('Disease',ATH)]:
    if cid[0]=='Compound':
        for (nb_,mk),cnt in nbr_meta[('Disease',ATH)].items():
            if nb_==cid:
                treat.append((cname(cid), cid[1], mk, cnt))
treat=sorted(treat, key=lambda x:-x[3])
print("== Compounds treating atherosclerosis (CtD) ==")
for t in treat[:25]: print("  ", t)

# ---------- B. Compounds that BIND the triad seed genes (CbG) = high-affinity candidates ----------
print("\n== Compounds binding triad seed genes (CbG) ==")
bind={}
for sym,eid in TRIAD.items():
    rows=[]
    for (nb_,mk),cnt in nbr_meta[('Gene',eid)].items():
        if nb_[0]=='Compound' and mk=='CbG':
            rows.append((cname(nb_), nb_[1], cnt))
    bind[sym]=sorted(rows, key=lambda x:-x[2])
    print(f"  {sym:6s}: {len(rows)} binders; top: {[ (r[0],r[2]) for r in bind[sym][:4] ]}")

# ---------- C. compounds binding expanded target set ----------
expanded=set()
for eid in nbr[('Disease',ATH)]:
    if eid[0]=='Gene': expanded.add(eid)
for g in TRIAD.values():
    for (nb_,mk) in nbr_meta[('Gene',g)]:
        if nb_[0]=='Gene': expanded.add(nb_)
depth_bind=defaultdict(int)
for g in expanded:
    for (nb_,mk),cnt in nbr_meta[('Gene',g)].items():
        if nb_[0]=='Compound':
            depth_bind[cname(nb_)] += cnt
print("\n== Compounds binding the expanded (%d) target set (top 30 by evidence count) ==" % len(expanded))
for name,cnt in sorted(depth_bind.items(), key=lambda x:-x[1])[:30]:
    print(f"  {cnt:4d}  {name}")

json.dump({
  "treating_atherosclerosis": [dict(zip(['compound','id','metaedge','count'],t)) for t in treat],
  "seed_gene_binders": {k:[dict(zip(['compound','id','count'],r)) for r in v] for k,v in bind.items()},
  "expanded_binders_top": [dict(zip(['compound','evidence_count'],r)) for r in sorted(depth_bind.items(), key=lambda x:-x[1])[:50]],
}, open('analysis/hetnet_candidates.json','w'), indent=1)
print("\nSaved analysis/hetnet_candidates.json")
