# 絵の部品。400x400。輪郭は黒、面は白、影は斜線(h) 縦線(v) 横線(f)
import re
K='stroke="none" fill="#000"'; H='stroke="none" fill="url(#h)"'; V='stroke="none" fill="url(#v)"'; F='stroke="none" fill="url(#f)"'; W='stroke="none" fill="#fff"'
def wave(y,x0=20,x1=380,s=40,a=12):
    d=f'M{x0} {y}'; x=x0
    while x<x1: d+=f'q{s/4} {-a} {s/2} 0t{s/2} 0'; x+=s
    return f'<path d="{d}" fill="none"/>'
def leaf(x,y,r,l=70): return f'<path d="M0 0C{l*.25} -13 {l*.7} -12 {l} 0C{l*.7} 9 {l*.25} 9 0 0Z" transform="translate({x} {y}) rotate({r})" fill="#000"/>'
A={}
A['hat']=(f'<path d="M20 292H380V350H20Z" {F}/>'+wave(286)+wave(362,40,360)+
 '<ellipse cx="200" cy="222" rx="164" ry="46"/>'+f'<path d="M36 222C40 252 116 268 200 268S360 252 364 222C340 246 270 254 200 254S60 246 36 222Z" {H}/>'
 '<path d="M108 214V118C108 88 292 88 292 118V214C292 240 108 240 108 214Z"/><path d="M108 162C108 188 292 188 292 162V214C292 240 108 240 108 214Z" fill="#000"/>'
 f'<path d="M262 101C284 106 292 112 292 118V170C286 178 276 182 262 184Z" {V}/>'
 '<ellipse cx="200" cy="116" rx="92" ry="22"/><circle cx="334" cy="66" r="26"/>')
legs=''.join(f'<path d="M{200+s*52} {y}L{200+s*102} {y-d}L{200+s*122} {y-d+e}" fill="none" stroke-width="9"/>' for s in(-1,1) for y,d,e in((160,34,-26),(206,6,24),(250,-26,40)))
A['beetle']=('<path d="M52 44C100 34 300 34 348 44C358 90 358 116 348 150C300 142 100 142 52 150C42 116 42 90 52 44Z"/>'
 f'<path d="M60 128C120 118 280 118 340 128L348 150C300 142 100 142 52 150Z" {H}/><path d="M38 214H362V384H38Z"/><path d="M38 214H362V240H38Z" fill="#000"/>'
 f'<path d="M38 300H362V384H38Z" {V}/>'+legs+
 '<path d="M178 92Q160 56 128 58M222 92Q240 56 272 58" fill="none" stroke-width="5"/><ellipse cx="200" cy="112" rx="38" ry="30" fill="#000"/><ellipse cx="200" cy="218" rx="68" ry="96"/>'
 f'<path d="M200 122C244 124 268 168 268 218S244 312 200 314Z" {H}/><path d="M200 122V314M134 192Q200 214 266 192M136 238Q200 260 264 238M152 280Q200 298 248 280" fill="none"/>'
 '<circle cx="184" cy="104" r="7"/><circle cx="216" cy="104" r="7"/><path d="M190 140H210L206 156L216 198L200 216L184 198L194 156Z" fill="#000"/>')
def stick(r,x):
    o=f'<g transform="translate({x} 176) rotate({r})"><path d="M-4 -150H4V176L0 188L-4 176Z" fill="#000"/>'
    for y in(-98,-24,50): o+=f'<circle cx="0" cy="{y}" r="39"/><path d="M12 {y-37}A39 39 0 0 1 12 {y+37}A62 62 0 0 0 12 {y-37}Z" {H}/><path d="M-24 {y-14}Q-18 {y-26} -6 {y-28}" fill="none"/>'
    return o+'</g>'
A['dango']=('<ellipse cx="200" cy="322" rx="168" ry="40"/>'+f'<path d="M32 322C32 344 108 362 200 362S368 344 368 322C368 356 300 376 200 376S32 356 32 322Z" fill="#000"/><ellipse cx="200" cy="318" rx="138" ry="26" {F}/>'+stick(-14,146)+stick(16,256))
rays=''.join(f'<path d="M200 214L{200+260*c:.0f} {214-260*s:.0f}L{200+260*c2:.0f} {214-260*s2:.0f}Z" {W}/>' for c,s,c2,s2 in [(__import__("math").cos(t),__import__("math").sin(t),__import__("math").cos(t+.13),__import__("math").sin(t+.13)) for t in [i*3.1416/9+.11 for i in range(9)]])
A['sun']=(rays+'<path d="M88 214A112 112 0 0 1 312 214Z"/>'+f'<path d="M88 214A112 112 0 0 1 94 176H306A112 112 0 0 1 312 214Z" {F}/>'
 '<path d="M0 226Q90 176 200 214T400 206V400H0Z" fill="#000"/><path d="M206 218C190 236 260 250 232 276C196 306 92 318 74 400H262C250 340 300 304 268 266C248 244 214 238 216 218Z"/>'
 f'<path d="M216 218C214 238 248 244 268 266C300 304 250 340 262 400H222C214 340 266 300 246 270C232 248 200 238 206 218Z" {H}/>'
 +''.join(f'<path d="M{x} {y}l10 -26l10 26Z" {W}/>' for x,y in((36,268),(62,280),(330,262),(306,300),(350,310),(24,320))))
A['tiger']=('<circle cx="292" cy="92" r="62"/>'+f'<path d="M292 30A62 62 0 0 1 292 154A92 92 0 0 0 292 30Z" {H}/>'
 '<path d="M104 176C84 150 84 118 104 108C128 100 146 116 152 134Q200 118 248 134C254 116 272 100 296 108C316 118 316 150 296 176C318 236 280 316 200 326C120 316 82 236 104 176Z"/>'
 '<path d="M106 126Q122 118 136 136L112 154ZM294 126Q278 118 264 136L288 154Z" fill="#000"/>'
 '<g fill="#000" stroke="none"><path d="M192 126H208L203 176H197Z"/><path d="M164 130L178 128L186 168ZM236 130L222 128L214 168Z"/><path d="M96 200L142 214L98 220ZM304 200L258 214L302 220ZM98 238L138 242L108 258ZM302 238L262 242L292 258ZM118 280L150 268L134 296ZM282 280L250 268L266 296Z"/></g>'
 '<path d="M134 204Q156 184 180 212Q154 224 134 204ZM266 204Q244 184 220 212Q246 224 266 204Z"/><circle cx="160" cy="205" r="8" fill="#000"/><circle cx="240" cy="205" r="8" fill="#000"/>'
 '<path d="M182 244H218L200 264Z" fill="#000"/><path d="M200 264V278M200 278Q180 296 164 280M200 278Q220 296 236 280" fill="none"/><path d="M150 264L92 256M150 272L96 282M250 264L308 256M250 272L304 282" fill="none" stroke-width="2.5"/>'
 +''.join(f'<path d="M{x} 400Q{x+6} {400-h*.6:.0f} {x+t} {400-h}Q{x+22} {400-h*.5:.0f} {x+24} 400Z" fill="{c}"/>' for x,h,t,c in [(i*23-14,70+(i*47)%74,(-16 if i%2 else 34),'#000' if i%3 else '#fff') for i in range(19)]))
def claw(s):
    return f'<g transform="translate(200 0) scale({s} 1)"><path d="M88 214Q140 206 138 160" fill="none" stroke-width="16"/><path d="M138 168C92 150 92 84 142 52C132 84 140 98 152 108C156 88 168 74 186 68C202 116 184 160 138 168Z"/><path d="M152 108C156 88 168 74 186 68C202 116 184 160 138 168C160 150 166 128 152 108Z" {H}/></g>'
A['crab']=(''.join(f'<g transform="translate(200 0) scale({s} 1)"><path d="M92 {y}L{x} {y-18+d}L{x+22} {y+52+d}" fill="none" stroke-width="10"/></g>' for s in(-1,1) for y,x,d in((248,150,0),(268,138,20),(284,116,40)))+claw(1)+claw(-1)+
 '<path d="M164 196V158M236 196V158" stroke-width="7"/><circle cx="164" cy="150" r="13"/><circle cx="236" cy="150" r="13"/><circle cx="167" cy="150" r="5" fill="#000"/><circle cx="233" cy="150" r="5" fill="#000"/>'
 '<path d="M88 244C88 200 148 184 200 184S312 200 312 244C312 292 256 314 200 314S88 292 88 244Z"/>'+f'<path d="M88 244C96 276 150 290 200 290S304 276 312 244C312 292 256 314 200 314S88 292 88 244Z" {H}/>'
 '<path d="M172 240Q186 252 200 240T228 240" fill="none"/><path d="M130 224h.1M150 212h.1M270 224h.1M250 212h.1M200 206h.1" stroke-width="9"/>'+wave(362)+wave(384,40,360))
A['bottle']=('<circle cx="322" cy="70" r="34"/>'+'<g transform="rotate(24 200 210)"><path d="M172 34H228V76H172Z"/>'+f'<path d="M172 34H228V76H172Z" {V}/>'
 '<path d="M166 70H234V94H226V142C262 156 274 180 274 214V338C274 352 266 358 254 358H146C134 358 126 352 126 338V214C126 180 138 156 174 142V94H166Z"/>'
 f'<path d="M246 160C268 174 274 190 274 214V338C274 352 266 358 254 358H234C246 354 250 346 250 334V214C250 192 248 176 246 160Z" {H}/>'
 '<path d="M160 204H222V326H160Z"/><path d="M172 224H210M172 242H210M172 260H210M172 278H198" fill="none" stroke-width="3"/><path d="M152 200H230V214H152ZM152 318H230V332H152Z" fill="#000"/></g>'
 '<path d="M0 300Q34 272 68 300T136 300T204 300T272 300T340 300T408 300V400H0Z" fill="#000"/><g stroke="#fff" fill="none"><path d="M20 336q14 -12 28 0t28 0M150 348q14 -12 28 0t28 0M280 334q14 -12 28 0t28 0M70 376q14 -12 28 0t28 0M230 380q14 -12 28 0t28 0"/></g>')
A['cat']=(f'<path d="M14 330H386V386H14Z" {F}/>'
 '<path d="M250 340C340 356 372 300 344 250C334 230 312 238 320 256C334 288 312 312 262 300Z" fill="#000"/>'
 '<path d="M120 344C104 270 122 206 150 176C128 146 126 96 128 50L168 84Q200 74 232 84L272 50C274 96 272 146 250 176C286 210 302 274 286 344Z" fill="#000"/>'
 '<path d="M148 128Q166 106 186 132Q164 148 148 128ZM252 128Q234 106 214 132Q236 148 252 128Z"/><path d="M167 114V140M233 114V140" stroke-width="7"/>'
 '<g stroke="#fff" fill="none" stroke-width="3"><path d="M194 152H206L200 160ZM200 160V168M200 168Q190 176 182 170M200 168Q210 176 218 170"/><path d="M176 344V270M224 344V270M200 344V292"/><path d="M150 196Q200 222 250 196" stroke-width="5"/></g>'
 '<g fill="none" stroke-width="3"><path d="M128 154L74 142M128 162L72 168M272 154L326 142M272 162L328 168"/></g><circle cx="200" cy="222" r="11"/>')
def bam(x,w,off):
    o=f'<path d="M{x} -4H{x+w}V404H{x}Z"/><path d="M{x+w*.62:.0f} 0H{x+w}V400H{x+w*.62:.0f}Z" {V}/>'
    for y in range(off,400,104): o+=f'<path d="M{x-4} {y}H{x+w+4}V{y+9}H{x-4}Z" fill="#000"/>'
    return o
A['bamboo']=(bam(38,34,60)+bam(122,46,20)+bam(330,32,84)+bam(222,40,50)+
 '<path d="M168 118Q196 96 214 88M262 252Q296 236 318 214M122 226Q104 210 92 190" fill="none" stroke-width="5"/>'
 +''.join(leaf(*a) for a in((214,88,-40),(208,92,6),(200,98,44),(318,214,-70),(314,218,-14),(304,226,40),(92,190,-150),(94,194,-100),(100,204,160)))+f'<path d="M0 372H400V400H0Z" fill="#000"/>')
A['barrel']=(f'<path d="M30 350H370L340 382H60Z" {F}/>'
 '<g transform="rotate(12 210 90)"><path d="M150 26H262V150H150Z"/><path d="M168 50H244M168 70H244M168 90H226" fill="none" stroke-width="3"/><path d="M262 26V54L236 26Z" fill="#000"/></g>'
 '<path d="M104 126C70 200 70 290 104 362H296C330 290 330 200 296 126Z"/>'+f'<path d="M244 126C268 200 268 290 244 362H296C330 290 330 200 296 126Z" {V}/>'
 '<path d="M144 126C126 200 126 290 144 362M182 126C176 200 176 290 182 362M220 126C228 200 228 290 220 362M258 126C278 200 278 290 258 362" fill="none" stroke-width="3"/>'
 '<path d="M92 158Q200 178 308 158L314 184Q200 204 86 184ZM84 296Q200 316 316 296L308 322Q200 342 92 322Z" fill="#000"/>'
 '<path d="M104 126Q200 108 296 126Q200 148 104 126Z" fill="#000"/><path d="M160 116H244V132Q202 138 160 132Z" stroke="none"/>')
A['boat']=('<circle cx="284" cy="92" r="52"/>'+f'<path d="M0 262H400V400H0Z" fill="#000"/>'
 '<g stroke="#fff" fill="none"><path d="M236 296H340M250 316H322M264 336H308M20 300H90M40 344H130M60 372H200M300 372H380M230 356H280"/></g>'
 '<path d="M26 214C70 246 130 256 200 256S340 244 382 200L356 276C320 296 90 300 58 276Z"/>'+f'<path d="M58 276L44 238C90 262 140 270 200 270S320 262 370 234L356 276C320 296 90 300 58 276Z" {H}/>'
 '<path d="M118 252V146Q172 108 226 146V256Z"/><path d="M104 152Q172 90 240 152L232 162Q172 116 112 162Z" fill="#000"/>'+f'<path d="M190 128Q212 134 226 146V256H190Z" {V}/>'
 '<path d="M306 232V150" stroke-width="6"/><path d="M286 160H326V196H286Z"/><path d="M286 160H326M286 196H326M286 172H326M286 184H326" fill="none" stroke-width="3"/><path d="M62 90L96 330" stroke-width="7"/>')
A['shamisen']=('<g transform="rotate(32 200 200)"><path d="M190 -10H210V230H190Z" fill="#000"/><path d="M184 -34H216L212 6H188Z" fill="#000"/><path d="M160 -22H240M162 -4H238" stroke-width="9"/>'
 '<path d="M136 224Q200 206 264 224Q280 290 264 352Q200 370 136 352Q120 290 136 224Z"/>'+f'<path d="M236 216L264 224Q280 290 264 352L236 360Q250 290 236 216Z" {V}/>'
 '<path d="M176 218H224V250Q200 262 176 250Z" fill="#000"/><path d="M174 318H226V328H174Z" fill="#000"/>'
 '<g fill="none" stroke-width="2"><path d="M194 250V346M200 254V346M206 250V346"/><path d="M194 0V250M200 0V254M206 0V250" stroke="#fff" stroke-width="1.5"/></g></g>'
 '<path d="M276 236L372 262L338 356Z"/>'+f'<path d="M350 324L338 356L276 236L300 243Z" {H}/><path d="M276 236L252 218L262 206L292 240Z" fill="#000"/>')
A['candle']=('<path d="M200 10C262 50 300 110 262 170H138C100 110 138 50 200 10Z" stroke="none"/>'
 '<path d="M200 38C228 76 240 104 226 130C218 146 182 146 174 130C160 104 172 76 200 38Z"/><path d="M200 86C212 104 214 118 208 128C204 134 196 134 192 128C186 118 188 104 200 86Z" fill="#000"/><path d="M200 128V158" stroke-width="5"/>'
 '<path d="M164 166C164 152 236 152 236 166V312H164Z"/>'+f'<path d="M212 158Q236 160 236 166V312H212Z" {V}/><path d="M164 166C176 176 176 214 184 214S190 178 200 176S212 196 220 196S228 172 236 166" fill="none"/>'
 '<path d="M308 292C356 262 384 312 340 334L300 338" fill="none" stroke-width="12"/><path d="M144 296H256V320H144Z" fill="#000"/><ellipse cx="200" cy="334" rx="140" ry="30"/>'+f'<path d="M60 334C60 352 122 364 200 364S340 352 340 334C340 372 278 384 200 384S60 372 60 334Z" fill="#000"/><ellipse cx="200" cy="332" rx="108" ry="18" {F}/><path d="M144 306H256V328Q200 340 144 328Z" fill="#000"/>')
A['keyhole']=('<path d="M92 24H244V376H92Z"/>'+f'<path d="M206 24H244V376H206Z" {V}/>'+''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#000"/>' for x in(112,190) for y in(46,354))+
 '<path d="M151 128A34 34 0 0 1 168 191L184 268H118L134 191A34 34 0 0 1 151 128Z" fill="#000"/><path d="M151 146A12 12 0 0 1 157 170L160 190H142L145 170A12 12 0 0 1 151 146Z"/>'
 '<g transform="translate(312 96) rotate(9)"><circle cx="0" cy="0" r="46"/><circle cx="0" cy="0" r="22"/><path d="M-11 44H11V232H-11Z"/>'+f'<path d="M1 46H11V230H1Z" {V}/><path d="M11 170H46V190H34V202H46V226H11Z" fill="#000"/><path d="M-17 50H17V64H-17Z" fill="#000"/></g>')
A['island']=(f'<circle cx="92" cy="86" r="46"/><path d="M20 98H176V114H20Z" fill="#000"/><path d="M60 70H150" />'
 '<path d="M150 214V130H190V96H232V130H290V214Z"/>'+f'<path d="M232 130H290V214H232Z" {V}/><path d="M142 134L170 100L198 134ZM184 100L211 60L238 100ZM226 134L260 98L298 134Z" fill="#000"/>'
 +''.join(f'<path d="M{x} {y}h14v22h-14Z" fill="{c}"/>' for x,y,c in((160,150,"#000"),(204,112,"#fff"),(182,180,"#000"),(206,150,"#000"),(246,150,"#000"),(268,180,"#000")))+
 '<path d="M62 318C80 262 110 226 146 212H296C326 232 340 280 352 318Z"/>'+f'<path d="M210 212H296C326 232 340 280 352 318H240C256 280 236 244 210 212Z" {H}/><path d="M146 212L128 262L150 318M176 212L188 266L172 318" fill="none"/>'
 '<path d="M0 316Q25 294 50 316T100 316T150 316T200 316T250 316T300 316T350 316T400 316V400H0Z" fill="#000"/><g stroke="#fff" fill="none"><path d="M30 350q12 -10 24 0t24 0M170 344q12 -10 24 0t24 0M300 356q12 -10 24 0t24 0M100 380q12 -10 24 0t24 0M240 384q12 -10 24 0t24 0"/></g>')
A['target']=('<path d="M110 268L76 384M226 268L260 384" stroke-width="12"/><circle cx="168" cy="186" r="134"/>'+f'<path d="M168 52A134 134 0 0 1 168 320A170 170 0 0 0 168 52Z" {H}/>'
 '<circle cx="168" cy="186" r="102" fill="#000"/><circle cx="168" cy="186" r="70"/><circle cx="168" cy="186" r="36" fill="#000"/><circle cx="168" cy="186" r="11"/>'
 '<path d="M172 182L340 66" stroke="#fff" stroke-width="13"/><path d="M172 182L340 66" stroke-width="6"/><path d="M316 82L326 44L366 18L360 52Z"/><path d="M316 82L352 94L388 66L360 52Z" fill="#000"/>')
for k,f in(('chair','chair'),('necklace','necklace'),('coin','coin'),('leaf','leaf')):
    s=open(f'../art/{f}.svg').read(); s=re.sub(r'^<svg[^>]*>|</svg>\s*$','',s.strip()); s=re.sub(r'<pattern.*?</pattern>','',s,flags=re.S).replace('<defs>\n\n</defs>','')
    if k=='leaf': s=re.sub(r'id="(\w)"',r'id="lf-\1"',s); s=re.sub(r'href="#(\w)"',r'href="#lf-\1"',s)
    A[k]='@'+s
def sym(k):
    s=A[k]
    if s[0]=='@': return f'<symbol id="a-{k}" viewBox="0 0 400 400">{s[1:].strip()}</symbol>'
    return f'<symbol id="a-{k}" viewBox="0 0 400 400"><g stroke="#000" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" fill="#fff">{s}</g></symbol>'
DEFS='<defs><pattern id="h" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><path d="M0 1H5" stroke="#000" stroke-width="1.6"/></pattern><pattern id="v" width="4.5" height="4.5" patternUnits="userSpaceOnUse"><path d="M1 0V4.5" stroke="#000" stroke-width="1.4"/></pattern><pattern id="f" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 2H6" stroke="#000" stroke-width="1.5"/></pattern></defs>'
if __name__=='__main__':
    C=dict(hat='9ad4dc',beetle='c9cdd2',dango='8cc4a0',sun='f08a4b',tiger='b9a3dc',crab='f08a4b',bottle='86aee0',cat='efa0a8',bamboo='8cc4a0',barrel='f5b921',boat='9ad4dc',shamisen='efa0a8',candle='b9a3dc',keyhole='c9cdd2',island='86aee0',target='f5b921')
    o='<!doctype html><body style="margin:0;width:1200px;display:grid;grid-template-columns:repeat(4,300px)"><svg width="0" height="0" style="position:absolute">'+DEFS+''.join(map(sym,A))+'</svg>'
    for k,c in C.items(): o+=f'<svg viewBox="0 0 400 400" style="background:#{c};width:300px;height:300px;display:block"><use href="#a-{k}"/></svg>'
    open('sheet.html','w').write(o)
