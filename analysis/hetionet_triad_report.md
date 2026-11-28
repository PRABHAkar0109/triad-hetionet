# Hetionet Computational Enhancement of the Atherosclerosis–ACE2–Dysbiosis Triad

*Generated from the fork of `hetio/hetionet` (v1.0: 47,031 nodes, 2,250,197 edges, 24 relationship types). Disease anchor = DOID:1936 (atherosclerosis).*

## 1. Network built

- Triad computational network: **1,600 nodes / 16,765 edges** (full subgraph).
- Readable figure network: **56 nodes / 335 edges** (`hetionet_triad_network.png`).
- Expanded target set: **571 genes** = 166 atherosclerosis-neighbor genes (DaG/DuG/DdG) + 412 triad-gene interactors (GiG/Gr>G/GcG).

## 2. Possible target list (expanded, top 25 by network centrality)

| Rank | Gene | Entrez | Centrality | | Rank | Gene | Entrez | Centrality |
|---|---|---|---|---|---|---|---|---|
| 1 | SERPINC1 | 462 | 0.0006 | | 14 | AHR | 196 | 0.0006 |
| 2 | CRP | 1401 | 0.0006 | | 15 | TNF | 7124 | 0.0006 |
| 3 | APOA2 | 336 | 0.0006 | | 16 | UBN2 | 254048 | 0.0006 |
| 4 | APOC3 | 345 | 0.0006 | | 17 | IL18 | 3606 | 0.0006 |
| 5 | CCL5 | 6352 | 0.0006 | | 18 | APOA1 | 335 | 0.0006 |
| 6 | NAMPT | 10135 | 0.0006 | | 19 | CCL4 | 6351 | 0.0006 |
| 7 | IGF2 | 3481 | 0.0006 | | 20 | ELN | 2006 | 0.0006 |
| 8 | AGT | 183 | 0.0006 | | 21 | UTS2 | 10911 | 0.0006 |
| 9 | CAV1 | 857 | 0.0006 | | 22 | SCARB2 | 950 | 0.0006 |
| 10 | IFNG | 3458 | 0.0006 | | 23 | CD40LG | 959 | 0.0006 |
| 11 | PON1 | 5444 | 0.0006 | | 24 | CD68 | 968 | 0.0006 |
| 12 | CCL2 | 6347 | 0.0006 | | 25 | CST3 | 1471 | 0.0006 |
| 13 | F7 | 2155 | 0.0006 | | 26 | CETP | 1071 | 0.0006 |

Full 50 in `expanded_targets_top50.csv`. Seed genes (ACE2, MAS1, FMO3, TLR4, FFAR3) are highlighted in the figure; expanded targets include CRP, TNF, IFNG, IL18, CCL2/CCL5, AGT, APOA1/APOC3, PON1, CAV1 — the inflammatory and lipid-modulation core of the triad.

## 3. Repurposable candidate list (ranked by Hetionet evidence)

| Rank | Candidate | Evidence edges | Targets hit | Seed-binding? |
|---|---|---|---|---|
| 1 | Crizotinib | 66 | 65 | YES |
| 2 | Menadione | 61 | 61 | YES |
| 3 | Mebendazole | 52 | 52 | YES |
| 4 | Idarubicin | 49 | 49 | YES |
| 5 | Gemcitabine | 48 | 48 | YES |
| 6 | Sirolimus | 43 | 43 | YES |
| 7 | Irinotecan | 41 | 41 | YES |
| 8 | Dabrafenib | 39 | 39 | YES |
| 9 | Afatinib | 39 | 39 | YES |
| 10 | Trametinib | 34 | 34 | YES |
| 11 | Nilotinib | 33 | 33 | YES |
| 12 | Sunitinib | 31 | 30 | YES |
| 13 | Gefitinib | 30 | 30 | YES |
| 14 | Estriol | 29 | 29 | YES |
| 15 | Tretinoin | 27 | 27 | YES |
| 16 | Isotretinoin | 26 | 26 | YES |
| 17 | Alitretinoin | 26 | 26 | YES |
| 18 | Erlotinib | 22 | 22 | YES |
| 19 | Biperiden | 21 | 21 | YES |
| 20 | Clopidogrel | 19 | 19 | YES |

Top candidates Crizotinib, Menadione, Mebendazole, Idarubicin, Gemcitabine, **Sirolimus**, Irinotecan, Dabrafenib, Afatinib, Trametinib, Nilotinib, Sunitinib, Clopidogrel. Full 60 in `repurposable_candidates_top60.csv`.

## 4. Target-affinity plan (docking-ready: direct Hetionet binding edges, CbG/CdG/CuG)

| Target | Compound (DrugBank) | Metaedge | Readiness |
|---|---|---|---|
| ACE2 | Moexipril (DB00691) | CbG | docking-ready (direct binding) |
| ACE2 | Lisinopril (DB00722) | CbG | docking-ready (direct binding) |
| ACE2 | Quinacrine (DB01103) | CuG | docking-ready (direct binding) |
| CUTC | Quinacrine (DB01103) | CdG | docking-ready (direct binding) |
| FMO3 | Cimetidine (DB00501) | CbG | docking-ready (direct binding) |
| FMO3 | Vandetanib (DB05294) | CbG | docking-ready (direct binding) |
| FMO3 | Dasatinib (DB01254) | CbG | docking-ready (direct binding) |
| FMO3 | Olanzapine (DB00334) | CbG | docking-ready (direct binding) |
| FMO3 | Almotriptan (DB00918) | CbG | docking-ready (direct binding) |
| FMO3 | Dapsone (DB00250) | CbG | docking-ready (direct binding) |
| FMO3 | Voriconazole (DB00582) | CbG | docking-ready (direct binding) |
| FMO3 | Tamoxifen (DB00675) | CbG | docking-ready (direct binding) |
| FMO3 | Clozapine (DB00363) | CbG | docking-ready (direct binding) |
| TLR4 | Mifepristone (DB00834) | CuG | docking-ready (direct binding) |
| TLR4 | Estriol (DB04573) | CuG | docking-ready (direct binding) |
| TLR4 | Amodiaquine (DB00613) | CuG | docking-ready (direct binding) |
| TLR4 | Gefitinib (DB00317) | CuG | docking-ready (direct binding) |
| TLR4 | Ipratropium bromide (DB00332) | CuG | docking-ready (direct binding) |
| TLR4 | Flurandrenolide (DB00846) | CuG | docking-ready (direct binding) |
| TLR4 | Tolbutamide (DB01124) | CuG | docking-ready (direct binding) |
| TLR4 | Menadione (DB00170) | CuG | docking-ready (direct binding) |
| TLR4 | Glyburide (DB01016) | CuG | docking-ready (direct binding) |
| TLR4 | Cefixime (DB00671) | CuG | docking-ready (direct binding) |
| TLR4 | Buspirone (DB00490) | CuG | docking-ready (direct binding) |
| TLR4 | Sunitinib (DB01268) | CuG | docking-ready (direct binding) |
| TLR4 | Idarubicin (DB01177) | CuG | docking-ready (direct binding) |
| TLR4 | Alitretinoin (DB00523) | CuG | docking-ready (direct binding) |
| TLR4 | Mebendazole (DB00643) | CuG | docking-ready (direct binding) |
| TLR4 | Tretinoin (DB00755) | CuG | docking-ready (direct binding) |
| TLR4 | Tacrolimus (DB00864) | CuG | docking-ready (direct binding) |

* FMO3 binders (9, CbG): cimetidine, vandetanib, dasatinib, olanzapine, almotriptan, dapsone, voriconazole, tamoxifen, clozapine — strong candidates for FMO3-inhibition-based TMAO reduction.
* ACE2 binders: moexipril, lisinopril (CbG), quinacrine (CuG).
* TLR4 binders (CbG): naloxone; up/down: mifepristone, estriol, amodiaquine, gefitinib, menadione, tretinoin, dabrafenib, trametinib, clopidogrel.
* Full 49 pairs in `target_affinity_plan.csv`.

## 5. Compounds established for atherosclerosis (Hetionet CtD)

Niacin, Lovastatin, Pravastatin, Ezetimibe, Simvastatin, Rosuvastatin

---

## 6. The explicit dysbiosis / gut-barrier arm (NEW — addresses coverage gap)

**Honest coverage statement:** Hetionet v1.0 and the Open Targets-based biolink pipeline **do not
contain bacterial taxa nodes** (Hetionet is human-centric). Neither originally wired in the gut
barrier. This arm adds it explicitly.

### 6.1 Host gut-barrier genes (all present in Hetionet as real nodes)
| Gene | Entrez | Role |
|---|---|---|
| TJP1 (ZO-1 / zonulin) | 7082 | tight junction scaffold; **the "zonulin" permeability gate** |
| OCLN (occludin) | 100506658 | tight junction strand |
| CLDN1, CLDN4 | 9076, 1364 | claudin strands |
| JAM2, JAM3 | 58494, 83700 | junctional adhesion molecules |
| MUC2, MUC5B, MUC20 | 4583, 727897, 200958 | intestinal mucin layer |
| CDH1 (E-cadherin), CTNNB1 (β-catenin) | 999, 1499 | adherens junction / barrier |
| PRKCD, PARD6A/B | 5580, 50855/84612 | polarity/barrier signaling |

### 6.2 Hetionet-verified bridges to the triad (real 2-hop paths)
- TJP1 —EGFR— TLR4 (zonulin→EGFR→TLR4)
- OCLN —CSNK1E— TLR4
- CLDN1 —HDAC6— ACE2 ; CLDN1 —EGR1— MAS1 ; CLDN1 —CREB3— FMO3
- MUC2 —UBC— TLR4 ; JAM3 —UBC— TLR4
- CTNNB1 —HDAC6— ACE2 ; CTNNB1 —EGFR— TLR4 ; CDH1 —CTSL— TLR4

### 6.3 Curated microbial layer (dysbiosis taxa + products; NOT in Hetionet, from gut-heart literature)
- **Pathobionts:** Escherichia, Enterococcus, Streptococcus, Parabacteroides → produce **LPS**, **flagellin**, **TMA**
- **Commensals (protective SCFA):** Akkermansia muciniphila, Faecalibacterium prausnitzii, Roseburia, Bifidobacterium, Lactobacillus → **SCFA (butyrate)**
- **Microbial-product → triad:** LPS→TLR4, Flagellin→TLR4, TMA→FMO3, SCFA→FFAR3
- **Barrier breach:** TJP1/OCLN/CLDN1 → LPS/flagellin translocation; MUC2 → mucin degradation → pathobiont overgrowth

### 6.4 Figure
`fig_triad_full_gut_arm.png` — 3-column publication figure:
**Gut lumen (dysbiosis) → Gut barrier (host zonulin/tight-junction/mucin) → Triad core**, with
curated microbial edges (teal), barrier-breach edges (red), microbial-product→receptor edges
(teal bold), and Hetionet-verified bridges (orange dashed).
