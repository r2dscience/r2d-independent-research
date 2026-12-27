"""Regenerate both plots with NumPy and Matplotlib. IBM Plex Sans is optional."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib import font_manager as fm
import numpy as np
root=Path(__file__).resolve().parents[1]/'evaluations'/'assets'
root.mkdir(parents=True, exist_ok=True)
font = 'IBM Plex Sans' if any(f.name == 'IBM Plex Sans' for f in fm.fontManager.ttflist) else 'DejaVu Sans'
mpl.rcParams.update({'font.family':font, 'font.size':11, 'text.color':'#142f41','axes.labelcolor':'#142f41','axes.spines.top':False,'axes.spines.right':False,'xtick.color':'#42616b','ytick.color':'#42616b'})
ink='#142f41'; muted='#476778'; teal='#006b62'; orange='#b03e10'; line='#c0d3da'; bg='#f3f8f9'
fig=plt.figure(figsize=(7.45,1.80)); ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,740);ax.set_ylim(0,180);ax.axis('off')
def label(x,y,s,c=ink,fs=11,w='normal',ha='center'):
 ax.text(x,y,s,ha=ha,va='center',fontweight=w,color=c,fontsize=fs)
ax.add_patch(patches.Rectangle((0,0),740,180,fc=bg,ec='none'))
for x0 in [195,470]: ax.plot([x0,x0],[15,163],color=line,lw=.75)
for x,top,bottom,col in [(97,'VISIBLE PAIR','Same four readings',muted),(332,'ALL SETTINGS ALLOWED','Two completions per pair',teal),(605,'EVEN NUMBER ON','One completion per pair',orange)]:
 label(x,159,top,col,9.9,'bold'); label(x,18,bottom,col,10.7,'bold')
for i,p in enumerate(['00','01','10','11']):
 y=130-i*28
 for x,s,c in [(97,p,muted),(292,p+'0',teal),(372,p+'1',teal),(605,p+str(p.count('1')%2),orange)]:
  for j,ch in enumerate(s):
   xx=x+(j-(len(s)-1)/2)*17
   if j==2:
    ax.add_patch(patches.FancyBboxPatch((xx-8,y-10),16,20,boxstyle='round,pad=0.3,rounding_size=2.2',fc=c,ec='none',lw=0))
   label(xx,y,ch,ink if j!=2 else 'white',12,'bold')
 label(332,y,'or',muted,9.2)
fig.savefig(root/'mcculloch-panel.png',dpi=300);plt.close(fig)
fig=plt.figure(figsize=(7.45,2.52));ax=fig.add_axes([.094,.245,.873,.612])
x=np.logspace(-3,3,1000); y=(1+np.sqrt(1+4/x))/2
z=100*((.75+(1/y-.5)**2)**(-.25)-1)
mx=100*((4/3)**.25-1)
ax.set_xscale('log');ax.set_xlim(.001,1000);ax.set_ylim(0,8.25)
ax.set_yticks([0,2,4,6,8],labels=['0%','2%','4%','6%','8%']); ax.set_xticks([.001,.01,.1,1,10,100,1000],labels=['0.001','0.01','0.1','1','10','100','1,000'])
ax.minorticks_off()
ax.spines['left'].set_visible(False);ax.spines['bottom'].set_color(line)
ax.grid(axis='y',color='#d8e3e7',lw=.7); ax.tick_params(axis='both',labelsize=10.4,length=0,pad=6)
ax.fill_between(x,z,0,facecolor='#e2f2ee'); ax.plot(x,z,color=teal,lw=2.4)
ax.plot([.5,.5],[0,mx],ls='--',color=orange,lw=1.1)
ax.scatter([.5],[mx],s=51,edgecolor='white',lw=1.1,c=orange,zorder=5)
ax.annotate('7.46%  at  b/q = 0.5',xy=(.5,mx),xytext=(2.4,7.2),fontsize=11.1,fontweight='bold',color=orange,va='center',arrowprops=dict(arrowstyle='-',color=orange,lw=1.1,shrinkB=6))
fig.text(.019,.933,'Predicted speed increase over the published curve,  100 × (v₁/v₂ − 1)',color=ink,fontsize=12.2,fontweight='bold',va='center')
fig.text(.53,.045,'Baryonic acceleration relative to the cosmic scale,  b/q',ha='center',va='center',color=muted,fontsize=10.8)
fig.savefig(root/'mcculloch-speeds.png',dpi=280);plt.close(fig)
