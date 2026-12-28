from math import sin,cos,pi
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import fitz
P=Path(__file__).resolve().parent
folder=P.parents[2]/'evaluations'/'figures'/'007-buehler'
folder.mkdir(parents=True,exist_ok=True)
for weight,f in [('reg','400Regular'),('bold','700Bold')]:
    pdfmetrics.registerFont(TTFont(weight, '/usr/share/fonts/truetype/artifacts/ibm-plex-sans/IBMPlexSans_'+f+'.ttf'))
ink='#142F41';gray='#49616D';teal='#006B62';red='#A7401F';border='#B1CDD0';white='#FFFFFF'
def fig(name,height):
    global c,base
    base=folder/name
    c=canvas.Canvas(str(base)+'.pdf', pagesize=(468,height),invariant=1)
    c.setTitle(name)
def label(x,y,string,sz=10,col=ink,wt='reg',align='center'):
    c.setFillColor(HexColor(col));c.setFont(wt,sz)
    (c.drawCentredString if align=='center' else c.drawRightString if align=='right' else c.drawString)(x,y,string)
def stroke(col,w):
    c.setStrokeColor(HexColor(col));c.setLineWidth(w)
def fill(col):
    c.setFillColor(HexColor(col))
def line(x,y,x2,y2,col=border,w=1):
    stroke(col,w);c.line(x,y,x2,y2)
def dot(x,y,col,r=3):
    fill(col);c.circle(x,y,r,fill=1,stroke=0)
def save():
    c.showPage();c.save()
    doc=fitz.open(str(base)+'.pdf')
    doc[0].get_pixmap(matrix=fitz.Matrix(3,3)).save(str(base)+'.png')
pale='#F2F7F7';sea_light='#D9EFEC';orange_light='#F9E6D9'
def box(x,y,w,h,col,rr=4):
    fill(col);c.roundRect(x,y,w,h,rr,fill=1,stroke=0)


def txt(x,y,t,sz=10,col=ink,wt='reg'):
    label(x,y,t,sz,col,wt,'left')
def tag(x,y,t,col=ink,bg=white):
    box(x-13,y-12,26,24,bg,4)
    label(x,y-4,t,12,col,'bold')
def rule(y):
    line(12,y,456,y)
fig('permission',145)
box(0,1,468,143,pale)
for j,h in enumerate(['First','Second','Third','Fourth can sing','Requested X']):
    label([38,104,170,275,402][j],124,h,9.8,gray,'bold')
for j,syms in enumerate(['XXY','XZY']):
    y=94-42*j
    for i,t in enumerate(syms):tag(38+i*66,y,t,*((teal,sea_light) if i==1 and j else (ink,white)))
    for i,t in enumerate('Z' if j==0 else 'XYZ'):
        tag(275+(i-1)*32*j,y,t,teal,sea_light)
    label(402,y-4,'Excluded' if j==0 else 'Permitted',11,[red,teal][j],'bold')
line(209,32,209,111);rule(27);label(234,10,'Only the second singer changed a note. The fourth singer gained two choices.',9.8,ink,'bold')
save()
fig('trios',160)
box(0,1,468,158,pale)
txt(14,139,'Whose part is missing?',10,gray,'bold')
label(235,139,'Keep these three',10,gray,'bold')
label(396,139,'Complete quartet',10,gray,'bold')
for i,title in enumerate(['First singer','Second singer','Third singer','Fourth singer']):
    y=114-i*29
    txt(15,y-3,title,10,ink,'bold')
    for j,t in enumerate('XXYY'):
        box(170+33*j,y-10,29,21,white if i!=j else orange_light,3)
        label(184+33*j,y-3,t if i!=j else '?',10.5,ink if i!=j else red,'bold')
        box(337+30*j,y-10,28,21,white if i!=j else sea_light,3)
        label(351+30*j,y-3,t if i!=j else 'Z',10.5,ink if i!=j else teal,'bold')
    if i<3:line(12,y-14.5,455,y-14.5)
save()
fig('three-counts',137)
box(0,1,468,135,pale)
for i,(header,vals,names,note) in enumerate([
    ('Trp-cage',[38,28,28],['models','melodies','triples'],'One melody per observed triple'),
    ('BWV 334',['2,000',52,181],['settings','triples','settings*'],'*With the original triple (4, 16, 17)')]):
    x=i*235
    label(x+116,114,header,11,ink,'bold')
    line(x+10,104,x+222,104)
    for j,(v,l) in enumerate(zip(vals,names)):
        cx=x+41+75*j
        label(cx,71,str(v),18,ink if j!=2 else teal,'bold')
        label(cx,53,l,9.4,gray)
    box(x+10,10,212,27,sea_light,3)
    label(x+116,20,note,9.3,teal,'bold')
line(234,10,234,126)
save()
fig('overlap',116)
box(0,1,468,114,pale)
txt(12,96,'40 runs at or below median chord retention',10.3,ink,'bold')
for i in range(40):
    x=12+i*11.12
    box(x,65,8.4,19,teal if i<30 else red,1.75)
line(12,58,343,58,teal,1.1)
line(346,58,455,58,red,1.1)
label(177.5,41,'At least 30 with both changes',10.2,teal,'bold')
label(401,41,'At most 10 others',9.5,red,'bold')
label(234,15,'The bars show the smallest possible overlap consistent with the reported counts.',9.2,gray)
save()
fig('cross',138)
box(0,1,468,136,pale)
label(219,116,'Starting accompaniment',10,gray,'bold')
label(380,116,'Ending accompaniment',10,gray,'bold')
for i,seq in enumerate(['Starting melody','Ending melody']):
    y=86-48*i
    txt(11,y-4,seq,10.6,ink,'bold')
    for j in (0,1):
        x=141+162*j
        box(x,y-20,154,41,white if i==j else sea_light,4)
        label(x+77,y+4,'A'+str(i)+str(j),12,ink if i==j else teal,'bold')
        label(x+77,y-11,['Starting score','Starting notes, new chords','New notes, starting chords','Ending score'][2*i+j],9.25,gray if i==j else teal)
save()
