# 公開用の public/index.html を作る。src で build.py のあとに実行する
import re
s=open('index.html',encoding='utf8').read()
U='https://tenkai-koten.vercel.app/'; D='好きな物語の展開から、青空文庫で読める古典を選ぶページ。'
# 画面で使わない控え（結末・検索語）は外に出さない
a=s.index('const B=[')+8; e=s.index('const Q=',a); b=s[a:e]; end=b.rindex(']')+1
rows=[]
for l in b[:end].split('\n'):
    m=re.search(r'"(?:[^"\\]|\\.)*","(?:[^"\\]|\\.)*"\](,?|\])$',l)
    if l.startswith(('["','[["')) : assert m,l[:80]
    rows.append(l[:m.start()]+'"",""]'+m[1] if m else l)
s=s[:a]+'\n'.join(rows)+b[end:]+s[e:]
icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23f5b921'/%3E%3Cpath d='M16 9C12 6 7 6 4 7V24C7 23 12 23 16 26C20 23 25 23 28 24V7C25 6 20 6 16 9ZM16 9V26' fill='%23fff' stroke='%23000' stroke-width='2.4' stroke-linejoin='round'/%3E%3C/svg%3E"
head=f'''<meta name="description" content="{D}">
<link rel="canonical" href="{U}">
<link rel="icon" href="{icon}">
<meta property="og:type" content="website"><meta property="og:title" content="展開でえらぶ古典"><meta property="og:description" content="{D}"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="ja_JP"><meta name="twitter:card" content="summary_large_image">'''
s,n=re.subn(r'<meta name="claude:search"[^>]*>',lambda m:head,s); assert n==1
open('../public/index.html','w',encoding='utf8').write(s)
