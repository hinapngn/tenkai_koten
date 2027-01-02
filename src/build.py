import re,art,art2,art3,art4,art5,art6,art7,art8
o=open('old.html',encoding='utf8').read()
data=o[o.index('const G=['):o.index('const EX=')]
i=data.index('\n];\nconst S=');data=data[:i].rstrip().rstrip(',')+',\n'+open('books2.txt',encoding='utf8').read().strip().rstrip(',')+',\n'+open('books3.txt',encoding='utf8').read().strip().rstrip(',')+',\n'+open('books4.txt',encoding='utf8').read().strip().rstrip(',')+',\n'+open('books5.txt',encoding='utf8').read().strip().rstrip(',')+',\n'+open('books6.txt',encoding='utf8').read().strip().rstrip(',')+data[i:]
# 市販の本6冊は2026-12-30に外した
for t in ["アクロイド殺し", "そして誰もいなくなった", "木曜日だった男", "嵐が丘", "高慢と偏見", "モンテ・クリスト伯"]:
    data,n=re.subn(r'\n\["'+re.escape(t)+r'".*','',data); assert n==1,t
data=open('groups.js',encoding='utf8').read()+data[data.index('// 題名,著者'):]
NM=dict(re.findall(r'(\w+):"([^"]+)"',data[:data.index('const ids=')]))
for l in open('tags.txt',encoding='utf8'):
    k,ts=l.strip().split('|')
    for t in ts.split('、'):
        r=re.search(r'^\["'+re.escape(t)+r'",.*$',data,re.M).group(0)
        n=re.sub(r'(,\{[^{}]*)\}',lambda m:m[1]+','+k+':"'+NM[k]+'"}',r,count=1); assert n!=r,t
        data=data.replace(r,n,1)
data=re.sub(r'\nconst S=\[.*?\]\];(?=\n|$)','',data,flags=re.S); assert 'const S=' not in data
art.A['shamisen']='<g transform="translate(20 46) scale(.88)">'+art.A['shamisen']+'</g>'
art.A['island']=art.A['island'].replace('<path d="M20 98H176V114H20Z" fill="#000"/>','<path d="M14 98H128V114H14Z" fill="#000"/>').replace('<path d="M60 70H150" />','')
for k in ['phone', 'island', 'calendar', 'moor', 'quill', 'chest']: art.A.pop(k)
p=open('page.html',encoding='utf8').read()
p=p.replace('/*ART*/',art.DEFS+'\n'+'\n'.join(map(art.sym,art.A))).replace('/*DATA*/',data.strip())
# あらすじ2行(b[8])を lines.txt、本文から引いた一文(Q)を quotes.txt から入れる。前の紹介文は検索語として残す
import json
q=lambda s:json.dumps(s,ensure_ascii=False)
for l in open('lines.txt',encoding='utf8'):
    t,l1,l2=l.rstrip('\n').split('|')
    row=re.search(r'^\['+re.escape(q(t))+r',.*$',p,re.M).group(0)
    k=row.index(',{'); j=row[:k].rindex('","')+2; old=json.loads(row[j:k]); end=re.search(r'"(?=\],?;?$)',row).start()
    p=p.replace(row,row[:j]+q(l1+'\n'+l2)+row[k:end]+' '+old+row[end:],1)
Q=dict(l.rstrip('\n').split('|') for l in open('quotes.txt',encoding='utf8'))
p=p.replace('/*QUOTES*/','{'+',\n'.join(q(a)+':'+q(c) for a,c in Q.items())+'}')
# 絵の名前が重なると、前の本の絵が消えるので止める
_q=p[p.index('const P={'):]; _n=re.findall(r'\["([a-z0-9]+)","#',_q[:_q.index('};')]); assert len(_n)==len(set(_n)),'絵の名前が重複'
open('index.html','w',encoding='utf8').write(p);print(len(p))
