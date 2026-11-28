"""Publication-grade Hetionet triad network figure (Cytoscape-style)."""
import json, math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
from matplotlib.lines import Line2D

OUT='analysis'
G=nx.read_gexf(f'{OUT}/hetnet_triad_fig.gexf')

# node groups
disease=[n for n in G.nodes if G.nodes[n].get('nt')=='disease']
seeds=[n for n in G.nodes if G.nodes[n].get('nt')=='seed']
targets=[n for n in G.nodes if G.nodes[n].get('nt')=='target']
compounds=[n for n in G.nodes if G.nodes[n].get('nt')=='compound']

# spring layout
pos=nx.spring_layout(G, seed=7, k=0.42, iterations=160)

fig,ax=plt.subplots(figsize=(13,13))
fig.patch.set_facecolor("white")

# edges by color: disease-gene grey, gene-gene light, gene-compound green
for u,v,d in G.edges(data=True):
    t=d.get('t','')
    col='#b9c6d9'
    lw=0.5
    if t.startswith('C'): col='#8fd694'; lw=0.6     # compound edges
    elif t in ('DaG','DuG','DdG'): col='#d8b0c0'; lw=0.6
    ax.plot([pos[u][0],pos[v][0]],[pos[u][1],pos[v][1]],color=col,lw=lw,alpha=0.5,zorder=2)

# nodes
for n in disease:
    p=pos[n]; ax.add_patch(Circle(p,0.085,fc='#c2185b',ec='#7b0f35',lw=2,zorder=4))
    ax.text(p[0],p[1],'Athero-\nsclerosis',color='white',ha='center',va='center',fontsize=9,fontweight='bold',zorder=5)
for n in seeds:
    p=pos[n]; ax.add_patch(Circle(p,0.042,fc='#f2a03d',ec='#b96e14',lw=1.5,zorder=4))
    ax.text(p[0],p[1],n,fontsize=8,ha='center',va='center',color='#7a4a0a',fontweight='bold',zorder=5,bbox=dict(boxstyle='round,pad=0.12',fc='white',ec='none',alpha=0.75))
for n in targets:
    p=pos[n]; r=0.030
    ax.add_patch(Circle(p,r,fc='#3a7bd5',ec='#1f4d8b',lw=0.7,zorder=4))
    ax.text(p[0]+0.005,p[1],n,fontsize=6.4,ha='left',va='center',zorder=6)
for n in compounds:
    p=pos[n]; ax.add_patch(Rectangle((p[0]-0.04,p[1]-0.014),0.08,0.028,fc='#7bc67e',ec='#2f6d3a',lw=0.6,zorder=4,alpha=0.95))
    ax.text(p[0],p[1]-0.030,n,fontsize=5.6,ha='center',va='center',color='#256b30',zorder=6)

# legend
leg=[
 (Line2D([0],[0],marker='o',color='w',markerfacecolor='#c2185b',markersize=12,markeredgecolor='#7b0f35'),'Atherosclerosis (DOID:1936)'),
 (Line2D([0],[0],marker='o',color='w',markerfacecolor='#f2a03d',markersize=11,markeredgecolor='#b96e14'),'Triad seed genes (ACE2, MAS1, FMO3, TLR4, FFAR3)'),
 (Line2D([0],[0],marker='o',color='w',markerfacecolor='#3a7bd5',markersize=9,markeredgecolor='#1f4d8b'),'Expanded triad targets (Hetionet neighborhood)'),
 (Line2D([0],[0],marker='s',color='w',markerfacecolor='#7bc67e',markersize=9,markeredgecolor='#2f6d3a'),'Repurposable candidates (bind seed/target)'),
]
ax.legend(handles=[h for h,_ in leg],labels=[l for _,l in leg],loc='upper left',bbox_to_anchor=(-0.01,1.02),fontsize=9,frameon=True,edgecolor='#cccccc')
ax.set_axis_off()
ax.set_title("Hetionet-based computational network of the atherosclerosis-ACE2-dysbiosis triad\n(56 nodes: disease, seeds, expanded targets, repurposable compounds; 335 edges)",
             fontsize=12,pad=16,fontweight='bold')
ax.set_xlim(-1.4,1.4); ax.set_ylim(-1.35,1.35)
plt.tight_layout()
pth=f'{OUT}/hetionet_triad_network.png'
fig.savefig(pth,dpi=300,bbox_inches='tight',facecolor='white')
plt.close(fig)
print("saved",pth)
