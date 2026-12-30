# リンク用の画像 public/og.png を作る。playwright、Pillow、Zen Antique（@fontsource/zen-antique）が必要
import re,os
from playwright.sync_api import sync_playwright
from PIL import Image
s=open('index.html',encoding='utf8').read(); d=re.search(r'<svg width="0".*?</svg>',s,re.S)[0]
F='file://'+os.path.abspath('../node_modules/@fontsource/zen-antique')+'/'
n=[('tailfin','#9ad4dc'),('pumpkin','#f5b921'),('specs','#b9a3dc'),('brokenchair','#86aee0'),('rose','#efa0a8'),('cello','#8cc4a0')]
h=f'''<!doctype html><link rel=stylesheet href="{F}index.css"><style>body{{margin:0;width:1200px;height:630px;display:flex;background:#fff;font-family:"Zen Antique"}}.g{{display:grid;grid-template-columns:repeat(3,300px);grid-template-rows:315px 315px;width:900px}}.g div{{display:grid;place-items:center}}h1{{writing-mode:vertical-rl;font-weight:400;font-size:68px;line-height:1.3;margin:0;width:300px;display:grid;place-items:center;letter-spacing:.03em}}</style>{d}<div class=g>'''+''.join(f'<div style="background:{c}"><svg viewBox="0 0 400 400" width="300" height="300"><use href="#a-{k}"/></svg></div>' for k,c in n)+'</div><h1>展開でえらぶ古典</h1>'
open('og.html','w',encoding='utf8').write(h)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1200,'height':630}); g.goto('file://'+os.path.abspath('og.html')); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500); g.screenshot(path='og-full.png'); print(g.evaluate("document.fonts.check('68px \"Zen Antique\"','展開')"))
Image.open('og-full.png').convert('RGB').quantize(24,dither=0).save('../public/og.png',optimize=True)
