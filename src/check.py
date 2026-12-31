"""公開前の検査と、確認用の画像を作る。
使い方: src で build.py と site.py のあとに  python3 check.py 8 出力フォルダ   （末尾の8冊を確かめる）
要るもの: playwright、Pillow、npm の @fontsource/zen-antique と @fontsource/zen-kaku-gothic-new（リポジトリ直下に入れる。コミットしない）"""
import sys,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
from PIL import Image
n=int(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
root=os.path.abspath('..')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=root)); threading.Thread(target=sv.serve_forever,daemon=True).start()
B=f'http://127.0.0.1:{sv.server_port}/'; F=B+'node_modules/@fontsource/'
CSS=''.join(f'@import "{F}{x}.css";' for x in('zen-antique/400','zen-kaku-gothic-new/400','zen-kaku-gothic-new/700'))
bad=[]
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    g.on('pageerror',lambda e:bad.append(f'エラー {e}')); g.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=CSS,content_type='text/css'))
    g.goto(B+'public/index.html#books'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(800)
    N=g.evaluate('new Set([...document.querySelectorAll(\'main a[href^="#book-"]\')].map(a=>a.hash)).size'); T=[]
    for w in(320,390,768,1280):
        g.set_viewport_size({'width':w,'height':844})
        for i in range(N) if w==390 else range(N-n,N):
            g.evaluate(f"location.hash='#book-{i}'"); g.wait_for_timeout(50)
            if w==390:
                T.append(g.locator('h1').first.inner_text().replace('\n',''))
                if not g.evaluate("(()=>{const u=document.querySelector('main svg use');return !!u&&!!document.querySelector(u.getAttribute('href'))})()"): bad.append(f'絵なし {T[-1]}')
            if g.evaluate('document.documentElement.scrollWidth-innerWidth')>0: bad.append(f'はみ出し 幅{w} #{i}')
    if len(set(T))!=N: bad.append('題名の重複')
    g.set_viewport_size({'width':390,'height':844}); I=[]
    for i in range(N-n,N):
        g.evaluate(f"location.hash='#book-{i}'"); g.wait_for_timeout(400); g.evaluate('scrollTo(0,0)')
        y=g.evaluate("Math.ceil(document.querySelector('.qt').nextElementSibling.getBoundingClientRect().bottom+20)")
        f=f'{out}/_{i}.png'; g.screenshot(path=f,full_page=True,clip={'x':0,'y':114,'width':390,'height':y-114}); I.append(Image.open(f).convert('RGB')); os.remove(f)
for k in range(0,n,4):
    J=I[k:k+4]; h=[max(x.height for x in J[r:r+2]) for r in range(0,len(J),2)]; s=Image.new('RGB',(1584,sum(h)+24*(len(h)-1)),'#888')
    for j,x in enumerate(J): s.paste(x,(j%2*804,sum(h[:j//2])+24*(j//2)))
    s.save(f'{out}/check-{k//4+1}.png')
# 説明文の決まり：読点は、ないと読み間違える所と、文の流れが切り替わる所だけ。2行の両方には付けない。各22字以内
L=[l.rstrip('\n').split('|') for l in open('lines.txt',encoding='utf8') if l.strip()]
for t,x,y in L:
    if '、' in x and '、' in y: bad.append(f'説明文の2行とも読点がある {t}')
    if max(len(x),len(y))>22 or (x+y).count('、')>1: bad.append(f'説明文が長いか読点が多い {t}')
if sum('、' in z for r in L[-n:] for z in r[1:])>n*3//8: bad.append('足した本の説明文に読点が多い。8冊で3行までにし、取ると読みにくい文は言葉を変える')
print(N,'冊',T[-n:]); print('\n'.join(bad) or '問題なし')
