"""Run with Pandoc, XeLaTeX and PyMuPDF after generating figures."""
from pathlib import Path
import re,subprocess,fitz,os
here=Path(__file__).resolve().parent
root=here.parents[2]
os.chdir(root)
import tempfile
work=tempfile.TemporaryDirectory()
out=Path(work.name)
(root/'print').mkdir(exist_ok=True)
tex=(here/'preamble.tex').read_text()
def conv(md):
    x=subprocess.run(['pandoc','--wrap=none','-f','markdown','-t','latex'],input=md,text=True,check=True,capture_output=True).stdout
    return re.sub(r'\\label\{[^}]+\}', '',x).strip()
md=Path('evaluations/007-buehler.md').read_text()
# The Pandoc Markdown reader expects dollar-delimited display equations.
md=re.sub(r'(?ms)^```math\n(.*?)\n```$', lambda m: '$$\n'+m[1]+'\n$$', md)
toc=[]
sizes=[(12.8,16.8),(12.45,16.1),(12.9,16.9),(12.2,15.9),(12.6,16.6),(12.6,16.55),(12.25,15.75),(12.65,16.5)]
for i,page in enumerate(md.split('<!-- page -->')):
    if i:tex+='\\clearpage\n'
    page=page.strip()
    tex+='\\normalbody{%s}{%s}\n'%sizes[i]
    if i==0:
        title,sub,by,page=page.split('\n\n',3)
        title=title[2:]
        tex+=r'{\fontsize{28}{30}\selectfont\bfseries '+title+r'\par}'+'\n'
        tex+=r'{\fontsize{14.15}{16}\selectfont\color{sea}'+sub.strip('*')+r'\par}'+'\n'
        tex+=r'{\fontsize{9.45}{11.6}\selectfont\sffamily\color{grayblue}'+conv(by)+r'\par}'+'\n'
    else:title=page.splitlines()[0][3:]
    toc.append([1,title,i+1])
    t=conv(page).replace('\\subsubsection{','\\minor{').replace('\\subsection{','\\pgtitle{')
    t=re.sub(r'\\begin\{figure\}.*?\\includegraphics(?:\[[^]]+\])?\{([^}]+)\}.*?\\end\{figure\}',lambda m:r'\par\noindent\includegraphics[width=\linewidth]{evaluations/'+m.group(1).replace('.png','.pdf')+r'}\par',t,flags=re.S)
    tex+=t.replace(r'\tightlist','')+'\n'
(out/'evaluation.tex').write_text(tex+r'\end{document}'+'\n')
s=subprocess.run(['xelatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory='+str(out),str(out/'evaluation.tex')],capture_output=True,text=True)
if s.returncode:
    print(s.stdout[-1550:]);raise SystemExit(1)
print([r for r in s.stdout.splitlines() if 'Overfull' in r or 'Missing character' in r or 'Underfull' in r])
doc=fitz.open(out/'evaluation.pdf')
for p in doc:
    boxes=[b for b in p.get_text('blocks') if b[1]>51 and b[1]<736]
    if boxes:print(p.number+1, int(max(b[3] for b in boxes)),boxes[0][4][:31].strip(),boxes[-1][4][-33:].strip(),len(p.get_links()))
    assert '�' not in p.get_text()
assert len(doc)==len(toc)==8
doc.set_toc(toc)
doc.save('print/R2D-Evaluation-007-Buehler.pdf',garbage=4,deflate=True)
