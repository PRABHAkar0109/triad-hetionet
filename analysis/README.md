# Triad computational enhancement via Hetionet

This folder extends the Atherosclerosis-ACE2-Dysbiosis triad analysis using the
forked `hetio/hetionet` network (v1.0: 47,031 nodes, 2,250,197 edges).

## Data
The full Hetionet JSON (16 MB bz2) is NOT committed (large, reproducible).
Fetch it once:
```
cd data && curl -sL -o hetionet.zip https://zenodo.org/api/records/268568/files/dhimmel%2Fhetionet-v1.0.0.zip/content
unzip -o -j hetionet.zip 'dhimmel-hetionet-*/hetnet/json/hetionet-v1.0.json.bz2' -d .
unzip -o -j hetionet.zip 'dhimmel-hetionet-*/describe/edges/metaedges.tsv' -d .
# metaedges.tsv can also be copied from ../describe/edges/
```

## Pipeline
1. `hetnet_triad.py` — build triad network + expanded targets (571 genes; network 1,600 nodes/16,765 edges)
2. `hetnet_candidates.py` — compounds treating disease + binding seed genes
3. `hetnet_ranking.py` — expanded-target compound ranking + network centrality
4. `hetnet_affinity.py` — docking-ready target-affinity plan (CbG/CdG/CuG edges)
5. `fig_hetionet_network.py` — publication figure

## Outputs
- `hetionet_triad_report.md` — consolidated: network, target list, candidates, affinity plan
- `expanded_targets_top50.csv` — top targets by centrality
- `repurposable_candidates_top60.csv` — ranked candidates
- `target_affinity_plan.csv` — docking-ready drug-target pairs
- `hetionet_triad_network.png` — publication network figure
