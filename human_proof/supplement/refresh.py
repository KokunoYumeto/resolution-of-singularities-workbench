"""Synchronize the result and paper indexes with the last pdfLaTeX pass."""
from pathlib import Path
import re, csv, os
base = Path(__file__).resolve().parent
def read(path):
    with (base/path).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def write(path,rows):
    temp=(base/path).with_suffix('.tmp')
    with temp.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    os.replace(temp,base/path)
def main():
    pages={}
    pat=re.compile(r'^\\newlabel\{([^}]+)\}\{\{([^{}]*)\}\{(\d+)\}')
    for line in (base/'book.aux').read_text(encoding='utf-8').splitlines():
        m=pat.match(line)
        if m: pages[m[1]]=(m[2],m[3])
    lines={}
    for f in sorted(base.glob('resolution_part*.tex')):
        for i,line in enumerate(f.read_text(encoding='utf-8').splitlines(),1):
            for key in re.findall(r'\\label\{([^}]+)\}',line):
                if key in lines: raise ValueError('Duplicate label '+key)
                lines[key]=(f.name,i)
    entries=read('Concordance.tsv')
    paper=read('Paper-passages.tsv')
    index={row['Key']:row for row in entries}
    assert len(index)==len(entries)==2385 and len(set(row['Result'] for row in entries))==2383
    assert len(paper)==2215
    for key,row in index.items():
        assert row['Result']==pages[key][0], (row,pages[key])
        row['Source'],row['Line']=lines[key]
        row['Page']=pages[key][1]
        row.pop('Original page',None)
        row.pop('Original result',None)
    for row in paper:
        key=row['Key']
        assert index[key]['Result']==row['Book result'],(row,index[key])
        row['Book page']=index[key]['Page']
    write('Concordance.tsv',entries)
    write('Paper-passages.tsv',paper)
    print(len(entries),'result keys and',len(paper),'paper passages synchronized')
if __name__=='__main__':main()
