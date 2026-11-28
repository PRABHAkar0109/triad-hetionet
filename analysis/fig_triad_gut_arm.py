"""Publication-grade full triad figure INCLUDING the dysbiosis / gut-barrier arm.
Three vertical columns: Gut-Luminal (microbial) | Gut Barrier (host) | Triad core.
Edges: curated microbial (solid), Hetionet bridge (dashed), Hetionet seed edges (solid)."""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
from matplotlib.lines import Line2D

OUT='analysis'
# ---------------- groups (full triad+gut arm) ----------------
DISEASE=['Atherosclerosis (DOID:1936)']
SEEDS=['ACE2','MAS1','FMO3','TLR4','FFAR3/GPR41']
CORE=['Ang II \u2191','Ang-(1-7)\u2193','CRP','TNF','TMAO']
GUT_MICRO=['Escherichia (pathobiont)','Enterococcus (pathobiont)','Streptococcus (pathobiont)','Parabacteroides',
           'Akkermansia muciniphila','Faecalibacterium prausnitzii','Roseburia','Bifidobacterium','Lactobacillus',
           'LPS','Flagellin','TMA (gut)','SCFA (butyrate)']
GUT_BARRIER=['TJP1 / ZO-1 (zonulin)','OCLN (occludin)','JAM2','JAM3','MUC2','CLDN1','CLDN4','CDH1 (E-cadherin)',
             'CTNNB1 (\u03b2-catenin)','PRKCD','PARD6A/B','Tight junction pathway']

# Hetionet-verified bridges (host barrier -> seed) with real intermediate
HET_BRIDGES={('TJP1 / ZO-1 (zonulin)','TLR4'):'EGFR','CLDN1':None,'MUC2':None,'JAM3':None,
             ('TJP1 / ZO-1 (zonulin)','MAS1'):'XBP1','CLDN1':'HDAC6','CDH1':'CTSL','CTNNB1':'EGFR'}
# curated microbial edges (microbe -> microbial product -> receptor/enzyme)
MICRO_TO_SEED=[('LPS','TLR4'),('Flagellin','TLR4'),('TMA (gut)','FMO3'),('SCFA (butyrate)','FFAR3/GPR41')]
MICRO_PROD=[('Escherichia (pathobiont)','LPS'),('Streptococcus (pathobiont)','LPS'),
            ('Enterococcus (pathobiont)','Flagellin'),
            ('Parabacteroides','TMA (gut)'),('Escherichia (pathobiont)','TMA (gut)'),
            ('Akkermansia muciniphila','SCFA (butyrate)'),('Faecalibacterium prausnitzii','SCFA (butyrate)'),
            ('Roseburia','SCFA (butyrate)'),('Bifidobacterium','SCFA (butyrate)'),('Lactobacillus','SCFA (butyrate)'),
            ('Akkermansia muciniphila','MUC2'),('Parabacteroides','MUC2')]
BRIDGE_BARRIER=[('TJP1 / ZO-1 (zonulin)','LPS'),('OCLN (occludin)','LPS'),('CLDN1','LPS'),
                ('TJP1 / ZO-1 (zonulin)','Flagellin'),('MUC2','LPS')]

def place(n, x0, y0, w, h, pad=0.16):
    pts=[]
    for i in range(n):
        col = i // max(1, int(h/(1+pad)))
        row = i %  max(1,int(h/(1+pad)))
        pts.append((x0+col*w, y0 - row*(1+pad)-0.5))
    return pts

fig,ax=plt.subplots(figsize=(16,10))
fig.patch.set_facecolor('white')

# ----- draw edges first -----
def edge(a,b,color,lw,style='-',alpha=0.8):
    if a not in pos or b not in pos: return
    ax.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=color,lw=lw,ls=style,alpha=alpha,zorder=1)

# 3-column layout x-centers
CX=[0.0, 5.5, 11.0]
pos={}
# gut-microbial col (left)
micro=GUT_MICRO.copy()
for i,name in enumerate(micro):
    pos[name]=(CX[0], 0.0 - i*1.15 + 3.0)
# gut barrier (middle)
bar=GUT_BARRIER.copy()
for i,name in enumerate(bar):
    pos[name]=(CX[1], 0.0 - i*1.15 + 5.4)
# seeds + core + disease (right)
for i,name in enumerate(SEEDS+CORE):
    pos[name]=(CX[2], 0.0 - i*1.15 + 6.6)
pos[DISEASE[0]]=(CX[2], 7.6)

# curated microbial-product edges (teal)
for a,b in MICRO_PROD: edge(a,b,'#1e8449',1.1,style='-')
# barrier bridges to LPS/flagellin (dark red)
for a,b in BRIDGE_BARRIER: edge(a,b,'#b03a2e',1.1,style=':')
# microbial product -> seed receptor (teal bold)
for a,b in MICRO_TO_SEED: edge(a,b,'#148f77',1.6,style='-')
# Hetionet bridges barrier->seed (orange dashed)
for (a,b) in [tuple(k) if isinstance(k,tuple) else (k,None) for k in HET_BRIDGES]:
    if a and b and a in pos and b in pos:
        edge(a,b,'#e67e22',1.2,style='--')
# seed->disease (magenta)
for s in SEEDS: edge(s,DISEASE[0],'#c2185b',1.3,style='-')

# ----- draw nodes -----
def box(x,y,w,h,fc,ec,text,fs=8,weight='normal',tc='#111'):
    bb=FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.02',fc=fc,ec=ec,lw=1.1,zorder=3)
    ax.add_patch(bb)
    ax.text(x,y,text,ha='center',va='center',fontsize=fs,color=tc,fontweight=weight,zorder=4)

W=2.6; H=0.62
# microbial
for name in micro:
    fc={'Akkermansia muciniphila':'#d5f5e3','Faecalibacterium prausnitzii':'#d5f5e3','Roseburia':'#d5f5e3',
        'Bifidobacterium':'#d5f5e3','Lactobacillus':'#d5f5e3'}.get(name,'#fadbd8')
    box(*pos[name], W,H,fc,'#1e8449',name,fs=7.6)
# barrier
for name in bar:
    box(*pos[name], W,H,'#fdebd0','#ca6f1e',name,fs=7.8,weight='bold')
# seeds
for name in SEEDS:
    box(*pos[name], W,H,'#f9e79f','#d4ac0d',name,fs=8.5,weight='bold')
# core (CRP/TNF/TMAO/Ang)
for name in CORE:
    box(*pos[name], W,H,'#f5b7b1','#c2185b',name,fs=7.5)
# disease
box(*pos[DISEASE[0]], W+0.4,H+0.2,'#c2185b','#7b0f35',DISEASE[0],fs=9,weight='bold',tc='white')

# column labels
ax.text(CX[0],9.2,'GUT LUMEN (dysbiosis)\ncurated microbial taxa + products',ha='center',fontsize=10,fontweight='bold',color='#1e8449')
ax.text(CX[1],9.2,'GUT BARRIER (host)\nzonulin / tight-junction / mucin\n(Hetionet genes)',ha='center',fontsize=10,fontweight='bold',color='#ca6f1e')
ax.text(CX[2],9.2,'TRIAD CORE\natherosclerosis + RAS + TMAO',ha='center',fontsize=10,fontweight='bold',color='#c2185b')

# legend
leg=[
 (Line2D([0],[0],color='#1e8449',lw=1.4),'Curated microbial-taxa \u2192 product edge (dysbiosis literature)'),
 (Line2D([0],[0],color='#148f77',lw=1.6),'Microbial product \u2192 triad receptor/enzyme'),
 (Line2D([0],[0],color='#b03a2e',lw=1.2,ls=':'),'Barrier breach \u2192 LPS/flagellin translocation'),
 (Line2D([0],[0],color='#e67e22',lw=1.2,ls='--'),'Hetionet-verified bridge (e.g. TJP1\u2013EGFR\u2013TLR4)'),
 (Line2D([0],[0],color='#c2185b',lw=1.3),'Seed \u2192 atherosclerosis'),
]
ax.legend(handles=[h for h,_ in leg],labels=[l for _,l in leg],loc='upper right',fontsize=8.5,frameon=True,edgecolor='#ccc',bbox_to_anchor=(0.99,0.99))
ax.set_xlim(-1.6,13.4); ax.set_ylim(-2.2,9.6)
ax.set_axis_off()
ax.set_title("The atherosclerosis\u2013ACE2\u2013dysbiosis triad with the explicit gut-barrier and microbial (dysbiosis) arm\n",fontsize=13,fontweight='bold',pad=8)
plt.tight_layout()
pth=f'{OUT}/fig_triad_full_gut_arm.png'
fig.savefig(pth,dpi=300,bbox_inches='tight',facecolor='white')
plt.close(fig)
print("saved",pth)
