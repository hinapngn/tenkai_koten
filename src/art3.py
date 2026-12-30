from art import A,H,V,F,W,wave,leaf
from art2 import B,N,Z,sin,cos,pi
def photo(x,y,r,body): return f'<g transform="translate({x} {y}) rotate({r})"><path d="M-74 -100H74V100H-74Z"/><path d="M-60 -86H60V68H-60Z" {F}/>{body}<path d="M-60 -86H60V68H-60Z" {N}/></g>'
# 顔のない三枚の写真
A['photos']=(photo(116,142,-13,f'<path d="M-40 68C-40 30 -18 22 0 22S40 30 40 68Z" {B}/><path d="M-26 -14C-26 -54 26 -54 26 -14C26 16 12 26 0 26S-26 16 -26 -14Z"/><path d="M-28 -14C-34 -62 34 -62 28 -14C20 -34 -10 -26 -28 -14Z" {B}/>')
 +photo(292,150,12,f'<path d="M-46 68C-44 30 -20 24 0 24S44 30 46 68Z"/><path d="M-10 26L0 68L10 26Z" {B}/><path d="M-26 -14C-26 -54 26 -54 26 -14C26 18 12 28 0 28S-26 18 -26 -14Z"/><path d="M-30 -20C-30 -66 34 -62 28 -18C18 -40 6 -40 -4 -36C-14 -30 -22 -30 -30 -20Z" {B}/>')
 +photo(204,264,-3,f'<path d="M-50 68C-46 32 -20 26 0 26S46 32 50 68Z" {B}/><path d="M-27 -14C-27 -56 27 -56 27 -14C27 20 12 30 0 30S-27 20 -27 -14Z"/><path d="M4 -46C22 -46 27 -30 27 -14C27 20 12 30 0 30C14 10 14 -24 4 -46Z" {H}/><path d="M-31 -8C-40 -70 40 -70 31 -8L22 -30L10 -18L2 -34L-10 -18L-18 -32Z" {B}/>'))
# 看護帽と笑う仮面
A['nurse']=('<path d="M96 154C96 292 150 352 200 358C250 352 304 292 304 154Z"/>'+f'<path d="M262 154H304C304 292 250 352 200 358C246 316 266 250 262 154Z" {H}/>'
 '<path d="M126 206Q150 180 176 206Q150 220 126 206ZM224 206Q250 180 274 206Q250 220 224 206Z" fill="#000"/><path d="M148 262Q200 326 252 262Q200 282 148 262Z" fill="#000"/><path d="M122 178Q148 160 172 174M228 174Q252 160 278 178M200 206L190 242H204" fill="none"/><path d="M118 238h26M256 238h26" stroke-width="3"/>'
 '<path d="M64 150C56 90 90 40 200 34S344 90 336 150C290 120 110 120 64 150Z"/>'+f'<path d="M270 44C326 62 342 104 336 150Q312 134 280 128Q292 84 270 44Z" {V}/><path d="M64 150C62 134 62 122 66 110C130 82 270 82 334 110C338 122 338 134 336 150C290 120 110 120 64 150Z" {B}/>'
 f'<path d="M304 186C350 200 330 250 364 268M96 186C50 200 70 250 36 268" {N} stroke-width="7"/>')
# 叫ぶ口
A['mouth']=(''.join(f'<path d="M{200+cos(t)*150:.0f} {206+sin(t)*128:.0f}L{200+cos(t-.05)*(196 if i%2 else 230):.0f} {206+sin(t-.05)*(172 if i%2 else 200):.0f}L{200+cos(t+.1)*150:.0f} {206+sin(t+.1)*128:.0f}Z" {B}/>' for i in range(20) for t in[i*pi/10+.1])
 +'<path d="M64 200C96 130 150 96 176 108Q200 122 224 108C250 96 304 130 336 200C308 290 256 316 200 316S92 290 64 200Z"/>'+f'<path d="M64 200C92 290 144 316 200 316S308 290 336 200C300 262 256 282 200 282S100 262 64 200Z" {H}/>'
 '<path d="M92 200C130 160 164 146 200 152C236 146 270 160 308 200C286 256 244 278 200 278S114 256 92 200Z" fill="#000"/>'
 '<path d="M128 172Q162 148 200 154Q238 148 272 172L262 194Q200 180 138 194Z"/><path d="M164 156V186M188 153V183M212 153V183M236 156V186" stroke-width="3"/><path d="M134 246C150 216 180 212 200 224C220 212 250 216 266 246C246 270 222 276 200 276S154 270 134 246Z"/><path d="M200 228V256" stroke-width="3"/>')
# 満開の桜の森
def bl(x,y,r):
    n=9; d=''.join(f'{"M" if i==0 else ""}{"" if i else f"{x+cos(0)*r:.0f} {y+sin(0)*r:.0f}"}' for i in range(1))
    for i in range(n):
        a=(i+1)*2*pi/n; d+=f'A{r*.4:.0f} {r*.4:.0f} 0 0 1 {x+cos(a)*r:.0f} {y+sin(a)*r:.0f}'
    return f'<path d="{d}Z"/>'
def pt(x,y,r): return f'<path d="M0 0C-9 -6 -9 -17 -3 -20L0 -16L3 -20C9 -17 9 -6 0 0Z" transform="translate({x} {y}) rotate({r})" stroke-width="2.5"/>'
A['sakura']=('<path d="M0 322Q120 292 220 312T400 304V400H0Z" fill="#000"/><path d="M190 312C176 332 236 346 208 366C190 380 160 386 150 400H262C260 384 276 366 260 344C250 328 214 326 212 312Z"/>'
 '<path d="M40 330L52 190H72L86 330ZM318 326L330 200H350L364 326Z" fill="#000"/><path d="M112 324C140 290 132 240 128 190L160 214L186 170L178 240C178 280 186 300 204 322Z" fill="#000"/>'
 +bl(56,176,62)+bl(344,182,60)+bl(120,120,78)+bl(286,116,76)+bl(204,78,80)+bl(196,162,56)+f'<path d="M150 116A54 54 0 0 0 250 122A84 84 0 0 1 150 116ZM70 158A60 60 0 0 0 158 178A92 92 0 0 1 70 158ZM252 170A62 62 0 0 0 336 156A92 92 0 0 1 252 170Z" {H}/>'
 +''.join(f'<path d="M{x} {y}h.1M{x+14} {y+9}h.1M{x+3} {y+17}h.1" stroke-width="6"/>' for x,y in((110,76),(196,34),(280,70),(46,146),(340,150),(236,60),(160,56),(320,104)))
 +''.join(pt(*a) for a in((96,276,30),(236,266,-40),(286,290,70),(20,280,110),(262,232,10),(140,360,60),(310,360,-30),(60,364,-80),(382,280,40))))
# 岩を打つ槌とのみ
A['chisel']=('<path d="M0 400V250L52 214L96 232L140 196L206 222L250 260L238 310L282 344L276 400Z" fill="#fff"/>'+f'<path d="M140 196L206 222L250 260L238 310L282 344L276 400H170L190 330L150 280L168 236Z" {H}/>'
 '<path d="M96 232L84 290L120 330L104 400M0 306L40 290L84 290M206 222L168 236L140 196" fill="none"/>'
 '<g transform="translate(240 246) rotate(-46)"><path d="M-6 0L22 -12H142V12H22Z"/>'+f'<path d="M22 2H142V12H22L-6 0Z" {H}/><path d="M142 -17H160V17H142Z" {B}/></g>'
 '<g transform="translate(258 96) rotate(14)"><path d="M-10 -14H-176V8H-10Z"/>'+f'<path d="M-176 -2H-10V8H-176Z" {H}/><path d="M-14 -56H54V52H-14Z" {B}/><path d="M-14 -56H54V-40H-14ZM-14 36H54V52H-14Z"/><path d="M0 -28V24" {Z} stroke-width="3"/></g>'
 f'<path d="M206 200L188 160M190 214L150 180M226 190L222 150" stroke-width="6"/><path d="M296 260l18 14l-8 12l-18 -8ZM312 306l22 6l-4 16l-20 -4Z"/>')
# 薬瓶とさじ
A['medicine']=(f'<path d="M24 336H376L348 376H52Z" {F}/><path d="M118 60H198V104H118Z" fill="#000"/><path d="M110 98H206V122H196V146C234 158 246 178 246 204V350H70V204C70 178 82 158 120 146V122H110Z"/>'
 f'<path d="M212 154C238 166 246 182 246 204V350H214Z" {V}/><path d="M70 224H246V350H70Z" {B}/><path d="M92 212H224V318H92Z"/><path d="M110 236H206M110 256H206M110 276H172M110 296H190" {N} stroke-width="3"/><path d="M88 190V204" stroke="#000"/>'
 '<g transform="translate(316 262) rotate(9)"><ellipse cx="0" cy="58" rx="34" ry="46"/>'+f'<path d="M14 18Q34 30 34 58T4 104Q26 62 14 18Z" {H}/><path d="M-6 14C-4 -60 -8 -120 -12 -170Q0 -190 12 -170C8 -120 4 -60 6 14Z"/><path d="M2 14C4 -60 4 -120 4 -178Q10 -178 12 -170C8 -120 4 -60 6 14Z" {B}/></g>')
# 手紙をのぞく虫めがね
A['lens']=('<g transform="rotate(-10 180 190)"><path d="M54 48H296V340H54Z"/>'+''.join(f'<path d="M80 {y}H{x}" stroke-width="4"/>' for y,x in((84,268),(112,268),(140,240),(168,268),(196,268),(224,210),(252,268),(280,268),(308,180)))+f'<path d="M262 48H296V340H262Z" {V}/></g>'
 '<path d="M284 276L372 364" stroke-width="38"/><path d="M296 288L368 360" stroke="#fff" stroke-width="5"/><circle cx="216" cy="206" r="104" fill="#000"/><circle cx="216" cy="206" r="86"/>'
 f'<path d="M292 166A86 86 0 0 1 168 278A104 104 0 0 0 292 166Z" {H}/>'
 '<path d="M150 208Q216 130 282 208Q216 270 150 208Z"/><circle cx="216" cy="204" r="31" fill="#000"/><circle cx="226" cy="194" r="8"/><path d="M168 178L154 160M194 160L186 140M238 160L246 140M264 178L278 160" stroke-width="5"/>')
# 天主堂
A['church']=(f'<path d="M20 348H380L352 384H48Z" {F}/><path d="M68 350V214L200 150L332 214V350Z"/>'+f'<path d="M236 168L332 214V350H236Z" {V}/>'
 '<path d="M150 350V128H250V350Z"/>'+f'<path d="M222 128H250V350H222Z" {V}/><path d="M138 134L200 66L262 134Z" {B}/><path d="M56 222L150 176V190L56 236ZM344 222L250 176V190L344 236Z" {B}/>'
 '<path d="M200 70V14M182 32H218" stroke-width="8"/><circle cx="200" cy="172" r="26" fill="#000"/>'+f'<path d="M200 150V194M178 172H222M184 156L216 188M216 156L184 188" {Z} stroke-width="3"/>'
 '<path d="M172 350V270C172 226 228 226 228 270V350Z" fill="#000"/>'+f'<path d="M200 244V350" {Z} stroke-width="3"/>'
 +''.join(f'<path d="M{x} 316V274C{x} 250 {x+28} 250 {x+28} 274V316Z" {B}/><path d="M{x+14} 260V312M{x+4} 286H{x+24}" {Z} stroke-width="2.5"/>' for x in(94,278)))
# 双眼鏡
A['binoc']=(f'<path d="M20 330H380L352 372H48Z" {F}/>'+''.join(f'<g transform="translate({x} 0) scale({s} 1)"><path d="M-34 96H34L40 190L62 320H-62L-40 190Z" fill="#000"/><path d="M-40 66H40V98H-40Z"/><path d="M10 66H40V98H10Z" {H}/><path d="M-42 178H42V204H-42Z"/><path d="M12 178H42V204H12Z" {H}/><path d="M-26 112V166M-34 220L-46 296" {Z}/><ellipse cx="0" cy="320" rx="66" ry="25"/><ellipse cx="0" cy="321" rx="47" ry="15" fill="#000"/><path d="M-32 318Q-18 310 0 310" stroke="#fff" fill="none" stroke-width="3"/></g>' for x,s in((124,1),(276,-1)))
 +'<path d="M160 126H240V146H160ZM164 232H236V252H164Z"/><path d="M188 90H212V270H188Z"/>'+f'<path d="M202 90H212V270H202Z" {V}/><path d="M182 160H218V206H182Z" {B}/><path d="M188 170H212M188 182H212M188 194H212" {Z} stroke-width="3"/><path d="M84 84C20 60 30 10 110 22S300 40 316 84" {N} stroke-width="6"/>')
# かかとの高い靴
A['heel']=(f'<path d="M14 332H386L360 368H40Z" {F}/>'
 '<path d="M296 134C330 150 336 196 322 232L308 340H288L282 246C250 250 222 284 186 312C154 336 96 344 40 336C32 316 44 300 66 292C120 276 160 246 190 206C220 224 268 204 296 134Z" fill="#000"/>'
 f'<path d="M296 134C292 206 236 246 190 206C184 214 176 222 170 228C214 270 286 238 306 146Z"/><path d="M250 214Q288 190 296 134L306 146Q296 200 262 230Z" {H}/><path d="M60 312C110 306 150 290 184 258" {Z}/><path d="M314 176Q318 200 312 226" {Z}/>'
 '<g transform="translate(118 276) rotate(-24)"><path d="M0 0L-34 -20V20ZM0 0L34 -20V20Z"/><circle r="9"/></g>'
 '<g fill="#000"><ellipse cx="96" cy="128" rx="17" ry="12" transform="rotate(-20 96 128)"/><path d="M111 124V54L150 42V60L111 72" stroke-linejoin="round"/><ellipse cx="202" cy="92" rx="15" ry="11" transform="rotate(-20 202 92)"/><path d="M215 88V26" fill="none" stroke-width="5"/></g>')
# 潮くみの桶と天秤棒
def pail(x): return f'<path d="M{x} 92L{x-50} 206M{x} 92L{x+50} 206" stroke-width="5"/><path d="M{x-58} 206H{x+58}L{x+46} 318H{x-46}Z"/><path d="M{x+20} 206H{x+58}L{x+46} 318H{x+16}Z" {V}/><path d="M{x-56} 226H{x+56}L{x+54} 242H{x-54}ZM{x-49} 288H{x+49}L{x+48} 302H{x-48}Z" {B}/><ellipse cx="{x}" cy="206" rx="58" ry="15"/><ellipse cx="{x}" cy="208" rx="46" ry="9" fill="#000"/><path d="M{x-26} 207Q{x-13} 202 {x} 207T{x+26} 207" {Z} stroke-width="3"/>'
A['pails']=(f'<path d="M20 336H380V372H20Z" {F}/>'+wave(334)+wave(378,40,360)+pail(98)+pail(302)+'<path d="M34 82Q200 48 366 82L364 100Q200 68 36 100Z"/>'+f'<path d="M36 92Q200 60 365 92L364 100Q200 68 36 100Z" {H}/><path d="M88 74H108V104H88ZM292 74H312V104H292Z" {B}/>'
 '<circle cx="200" cy="176" r="34"/>')
# 木曜日の日めくり
A['calendar']=('<path d="M84 62H336V366H84Z" fill="#000"/><path d="M68 44H320V348H68Z"/><path d="M68 44H320V104H68Z" fill="#000"/>'
 +''.join(f'<circle cx="{x}" cy="74" r="10"/><path d="M{x} 74V24" stroke-width="7"/>' for x in(122,194,266))
 +f'<path d="M290 104H320V290L290 320Z" {V}/>'
 '<g fill="none" stroke-linecap="butt"><path d="M112 178H276" stroke-width="17"/><path d="M194 126V312" stroke-width="19"/><path d="M190 180C174 226 148 256 108 280M198 180C214 226 240 256 280 280" stroke-width="16"/></g>'
 '<path d="M320 286L258 348H320Z" fill="#000"/><path d="M258 348C264 326 262 306 256 292C276 298 300 296 320 286Z"/>'
 '<path d="M96 326h.1M116 326h.1M136 326h.1M156 326h.1M176 326h.1M216 326h.1M236 326h.1" stroke-width="9"/><path d="M196 326h.1" stroke-width="16"/>')
