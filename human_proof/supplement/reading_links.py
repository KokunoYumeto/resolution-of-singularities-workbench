"""Add reverse references to the PDF outline without changing any typeset page.
Requires Python 3.10+ and PyMuPDF. Run after the last pdfLaTeX pass.
"""
from pathlib import Path
from collections import defaultdict
import fitz, re, sys, os, csv
from bisect import bisect_right
root=Path(__file__).resolve().parent
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else root/'book.pdf'
d=fitz.open(pdf)
outline=d.get_toc(simple=False)
def name(t):return t[-1].get('nameddest','')
results={name(t):t for t in outline if name(t).startswith('theorem.')}
chapters=[(t[2],t[1]) for t in outline if name(t).startswith('chapter.')]
starts=[p for p,title in chapters]
assert len(chapters)==217 and len(results)==2383
if any(d.xref_get_key(t[-1]['xref'],'First')[0]!='null' for t in results.values()):
    raise ValueError('Rebuild the base PDF before adding reading links.')
first=next(t[2] for t in outline if name(t).startswith('part.'))
end=next(t[2] for t in outline if t[1].startswith('Appendix A'))
parts={t[2]:t[1] for t in outline if name(t).startswith('part.')}
refs=defaultdict(dict)
headers=[]
# Collect the printed page of each actual link. Named destinations in this
# edition distinguish a result heading from a chapter, footnote or equation.
for p in range(first,end):
    page=d[p-1]
    title=parts.get(p) or chapters[bisect_right(starts,p)-1][1]
    linked=[lk for lk in page.get_links() if lk.get('nameddest') in results]
    if not linked:continue
    words=page.get_text('words',flags=fitz.TEXT_PRESERVE_LIGATURES)
    for lk in linked:
        key=lk['nameddest']; t=results[key]; rect=lk['from']
        if t[2]==p:continue
        line=' '.join(w[4] for w in words if w[0]<rect.x0 and w[2]<=rect.x0+2 and abs((w[1]+w[3]-rect.y0-rect.y1)/2)<4)
        isproof=bool(re.search(r'^Proof of (?:Theorem|Lemma|Corollary|Proposition|Claim)\s*$',line,re.I))
        priority=(not isproof,rect.y0)
        if p in refs[key] and refs[key][p][0]<=priority:continue
        short=title if p in parts else 'Ch. '+title.replace(' ','  ·  ',1)
        descr=('Proof  ·  ' if isproof else '')+f'p. {p}   '+short
        refs[key][p]=(priority,descr,page.xref,round(page.rect.height-rect.y0+48,2))
# All leaves are closed. Counts on ancestors therefore stay unchanged.
records=[]
print('Collected',len(refs),flush=True)
for key,locations in refs.items():
    target=results[key]; oid=target[-1]['xref']
    seq=sorted(locations.items(),key=lambda pair:(pair[1][0][0],pair[0]))
    ids=[d.get_new_xref() for _ in seq]
    for i,(page,(priority,title,x,y)) in enumerate(seq):
        new='<< /Parent %d 0 R /Title %s /Dest [%d 0 R /XYZ null %.2f null]'%(oid,fitz.get_pdf_str(title),x,min(840,y))
        if i:new+=' /Prev %d 0 R'%ids[i-1]
        if i+1<len(ids):new+=' /Next %d 0 R'%ids[i+1]
        d.update_object(ids[i],new+' >>')
        records.append([target[1].partition(' ')[0],target[2],page,title])
    d.xref_set_key(oid,'First',f'{ids[0]} 0 R')
    d.xref_set_key(oid,'Last',f'{ids[-1]} 0 R')
    d.xref_set_key(oid,'Count',str(-len(ids)))
tmp=pdf.with_suffix('.new.pdf')
d.save(tmp,deflate=True,garbage=0,no_new_id=True,use_objstms=1)
d.close()
with fitz.open(tmp) as check:
    toc=check.get_toc(simple=False)
    assert len(toc)==len(outline)+len(records)
    actual=[];last=None
    for t in toc:
        if name(t) in results:last=t
        if t[1].startswith(('p. ','Proof  ·  p. ')):
            actual.append([last[1].partition(' ')[0],last[2],t[2],t[1]])
    assert sorted(actual)==sorted(records),'Unexpected reverse reference destination'
os.replace(tmp,pdf)
with open(pdf.with_name('Citing-pages.tsv'),'w',encoding='utf8',newline='') as stream:
    w=csv.writer(stream,delimiter='\t');w.writerow(['Result','Statement page','Citing page','PDF bookmark']);w.writerows(records)
print(len(records),'page returns for',len(refs),'results')
