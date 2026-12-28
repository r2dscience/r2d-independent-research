"""Build the three figures for Evaluation 006. Needs NumPy and Matplotlib."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import font_manager
from spectral_006 import compute, read_ordinates, PAIRS
import numpy as np

root = Path(__file__).resolve().parents[1]/'evaluations'/'assets'
root.mkdir(exist_ok=True, parents=True)
available = {f.name for f in font_manager.fontManager.ttflist}
font = 'IBM Plex Sans' if 'IBM Plex Sans' in available else 'DejaVu Sans'
ink, sea, rust, mute = '#142F41','#006B62','#AE3A0B','#486579'
pale, line, ivory = '#E3F4F0','#C2D5DD','#F5F9FA'
mpl.rcParams.update({'font.family':font, 'text.color':ink,
    'font.size':11,'axes.labelcolor':ink, 'xtick.color':mute, 'ytick.color':mute})
def base(height):
    f=plt.figure(figsize=(7.55,height))
    ax=f.add_axes([0,0,1,1],xlim=(0,755),ylim=(0,100*height))
    ax.set_axis_off()
    return f,ax
def finish(f,name):
    f.savefig(root/('openai-'+name+'.png'),dpi=275)
    plt.close(f)
def text(ax,x,y,t,size=11,c=ink,w='normal',ha='center'):
    ax.text(x,y,t,fontsize=size,color=c,fontweight=w,va='center',ha=ha)

def orders():
    f,a=base(1.94)
    for j,(s,kind,steps) in enumerate([('4 to 8','One doubling',[(0,1)]),
               ('4 to 16','Two doublings',[(0,1),(1,2)]),
               ('4 to 24','Two possible orders',[(0,1),(0,2),(1,3),(2,3)])]):
        x=128+250*j
        c=sea if j!=2 else rust
        a.add_patch(FancyBboxPatch((x-119,3),238,187,boxstyle='round,pad=0,rounding_size=5',fc=ivory,ec='none'))
        text(a,x,168,s,12,ink,'bold')
        marks = [[(-65,97,4),(65,97,8)],[(-80,97,4),(0,97,8),(80,97,16)],
                 [(-80,97,4),(0,127,8),(0,67,12),(80,97,24)]][j]
        for start,end in steps:
            u,v,_=marks[start]
            r,t,_=marks[end]
            a.plot([x+u,x+r],[v,t],color=c,lw=1.6,zorder=1)
        for u,v,n in marks:
            a.scatter(x+u,v,s=630,edgecolors=c,facecolors='white',lw=1.3,zorder=2)
            text(a,x+u,v,str(n),12,c,'bold')
        text(a,x,24,kind,11.4,c,'bold')
    finish(f,'orders')

def compare():
    f,a=base(2.23)
    vals=compute(read_ordinates(),192)[:,-1]
    weights=[0,4*np.log(2),4*np.log(3),4*np.log(2),0]
    labels=['0','4 ln 2','4 ln 3','4 ln 2','0']
    for x,t,h in [(16,'READINGS','left'),(151,'R²D COUNT','center'),(508,'PREDICTED','right'),(730,'FROM 320 ZEROS','right')]:
        text(a,x,204,t,9.6,mute,'bold',h)
    for k,(pair,v,t,lab) in enumerate(zip(PAIRS,vals,weights,labels)):
        y=169-33*k
        if k%2==0:a.axhspan(y-16,y+16,color=ivory)
        text(a,17,y,'%d and %d'%pair,11.6,ink,'bold','left')
        text(a,151,y,lab,11.8,sea,'bold')
        text(a,508,y,'%.8f'%t,11.6,ink,'normal','right')
        text(a,730,y,('%.8f'%v) if abs(v)>1e-8 else '0.00000000',11.6,rust,'bold','right')
        a.plot([215,375],[y,y],color=line,lw=1.0)
        if t>0: a.plot([215,215+160*t/4.5],[y,y],color=sea,lw=4,solid_capstyle='round')
        a.scatter([215+160*v/4.5],[y],s=42,color=rust,edgecolors='white',lw=0.75,zorder=4)
    text(a,15,8,'Values rounded to eight decimal places. The green bar and orange dot use the same scale.',9.7,mute,'normal','left')
    finish(f,'comparison')

def depth():
    f,a=base(1.92)
    text(a,9,178,'Fraction of the full length that remains visible',12.1,ink,'bold','left')
    stages=np.array([2,4,8,16,32,64])
    x=np.arange(6)*90+58
    for y,t in [(38,'0'),(91,'½'),(144,'1')]:
        a.plot([48,515],[y,y],lw=0.8,color=line)
        text(a,21,y,t,11,mute)
    for r,c,lab,jy in [(stages,ink,'Full depth  r = n',144),(stages/2,sea,'Half depth  r = n/2',91),(np.ones(6),rust,'Fixed depth  r = 1',38)]:
        a.plot(x,38+106*r/stages,color=c,lw=2.1,marker='o',ms=4.5)
        text(a,546,jy,lab,11.3,c,'bold','left')
    for k,n in enumerate(stages):
        text(a,x[k],15,str(n),10.5,mute)
    text(a,546,15,'Stage size  n',10,mute,'normal','left')
    finish(f,'depth')
if __name__=="__main__":
    orders()
    compare()
    depth()
