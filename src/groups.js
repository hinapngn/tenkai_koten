// 展開。[見出し, 説明, [分類名, {id:名前}]...] 1つ目がネタバレなし、2つ目がネタバレあり
const GS=[["ネタバレなし","話の設定や雰囲気で選びます。",[
["驚き・謎",{who:"誰が味方か敵か分からない",liar:"語り手が信用できない",solve:"鮮やかな謎解き",crime:"犯人側の物語",secret:"隠された秘密",letter:"手紙・手記の物語"}],
["人との関係",{buddy:"変わり者の天才と助手",mentor:"師匠と弟子",sib:"家族・きょうだいの絆",revenge:"復讐"}],
["恋",{miss:"すれ違う恋",rank:"身分や立場を超えた恋",triangle:"三角関係",obs:"執着の愛",devote:"一途な献身"}],
["心の動き",{guilt:"罪悪感に追われる",lonely:"孤独と居場所探し",moral:"善と悪のはざま"}],
["題材",{adv:"胸おどる冒険",war:"戦争と兵士",ghost:"幽霊・怪談",sf:"未来と科学（SF）",animal:"動物が主役",art:"音楽・芸術への情熱"}],
["雰囲気・世界",{eerie:"美しくて怖い",other:"不思議な世界への迷い込み",beast:"人でなくなる・異形",closed:"逃げられない場所",social:"理不尽な社会",fun:"痛快・笑える"}]]],
["ネタバレあり","結末や終盤の出来事で選びます。",[
["驚きと真相",{twist:"最後にどんでん返し",mask:"暴かれる正体",murk:"真相が分からないまま終わる"}],
["人と恋のゆくえ",{trust:"信じ抜く友情",betray:"友情と裏切り",forgive:"許しと和解",hate:"最悪の出会いから恋",sacr:"自己犠牲",death:"死による別れ"}],
["主人公の結末",{happy:"幸せな結末",dim:"不幸の中の希望",doom:"何の救いもない",ruin:"才能や欲で身を滅ぼす",redo:"改心・やり直し"}]]]];
const ids=k=>GS[k][2].flatMap(g=>Object.keys(g[1])),N=Object.assign({},...GS.flatMap(s=>s[2].map(g=>g[1]))),SP=ids(1);
// その作品でだけネタバレになる展開。題名か、物語の最初の3分の1までに分かることなら入れない
const SX={"高野聖":["beast"],"ジーキル博士とハイド氏の怪事件":["beast","sf"],"外科室":["rank","miss","devote"],"注文の多い料理店":["closed"],"桜の森の満開の下":["beast"],"山椒大夫":["devote"],"人間椅子":["liar"],"陰獣":["obs"],"賢者の贈り物":["miss"],"杜子春":["sib"],"奉教人の死":["devote"],"桃太郎":["revenge"],"かえるの王さま":["beast"],"ラ・ベルとラ・ベート":["beast","rank"],"こころ":["miss","triangle","guilt","letter"],"少女地獄":["revenge"],"ロミオとヂュリエット":["miss"],"セメント樽の中の手紙":["devote"],"押絵と旅する男":["obs","sib"],"痴人の愛":["triangle"],"罪と罰":["devote"],"銀河鉄道の夜":["devote"],"人魚の姫":["devote","miss","triangle"],"仇討禁止令":["miss"],"外套":["ghost"],"黄金虫":["solve"],"入れ札":["who","secret","moral","guilt"],"死後の恋":["miss"],"牛をつないだ椿の木":["devote","moral"],"暗号舞踏人の謎":["obs","triangle"],"赤外線男":["who"]};
const sx=(b,k)=>!!SX[b[0]]?.includes(k),sp=(b,k)=>SP.includes(k)||sx(b,k);
