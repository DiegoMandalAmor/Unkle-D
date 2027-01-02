const {chromium}=require('playwright');
const K='#151515',Y='#E2A72E',Yd='#B97F1C',T='#1F7A7A',Td='#155858',C='#FBF1DF',Cd='#E8D6B8',V='#8A3B2E',Vd='#692A21';
const ln=(p,w=9)=>`<path d="${p}" fill="none" stroke="${K}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const fl=(p,f,w=7)=>`<path d="${p}" fill="${f}" stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
// head centred 0,0 r=100
function head(m='deadpan',look=0){
 const ex=look*14; let f='';
 const eye=(x,lid)=>`<ellipse cx="${x+ex}" cy="8" rx="10" ry="13" fill="${K}"/>`+(lid?`<path d="M${x+ex-17} -8 h34 v${lid} h-34z" fill="${C}"/>`+ln(`M${x+ex-16} ${lid-8} h32`,6):'');
 if(m=='deadpan')f=eye(-34,13)+eye(34,13)+ln(`M${-22+ex} 50 H${24+ex}`,6)+ln(`M${-52+ex} -19 H${-20+ex}`,7)+ln(`M${20+ex} -19 H${52+ex}`,7);
 if(m=='doubt')f=eye(-34,15)+eye(34,0)+ln(`M${-22+ex} 54 Q${2+ex} 44 ${28+ex} 48`,6)+ln(`M${-52+ex} -14 L${-18+ex} -12`,7)+ln(`M${14+ex} -24 Q${32+ex} -36 ${48+ex} -22`,7);
 if(m=='cold')f=ln(`M${-50+ex} 2 L${-26+ex} 10 L${-50+ex} 18`,7)+ln(`M${50+ex} 2 L${26+ex} 10 L${50+ex} 18`,7)+ln(`M${-28+ex} 52 l9 -7 9 7 9 -7 9 7 9 -7 9 7`,6)+ln(`M${-54+ex} -14 L${-24+ex} -24`,7)+ln(`M${54+ex} -14 L${24+ex} -24`,7);
 if(m=='alarm')f=`<circle cx="${-34+ex}" cy="6" r="19" fill="#fff" stroke="${K}" stroke-width="5"/><circle cx="${34+ex}" cy="6" r="19" fill="#fff" stroke="${K}" stroke-width="5"/><circle cx="${-34+ex}" cy="6" r="6" fill="${K}"/><circle cx="${34+ex}" cy="6" r="6" fill="${K}"/><ellipse cx="${ex}" cy="56" rx="12" ry="15" fill="${K}"/>`+ln(`M${-54+ex} -24 L${-24+ex} -33`,7)+ln(`M${54+ex} -24 L${24+ex} -33`,7);
 const red=m=='cold'?'#E58B6B':'#EDB08F';
 return `<circle r="100" fill="${C}" stroke="${K}" stroke-width="8"/><path d="M62 -70 A96 96 0 0 1 -40 88 A110 110 0 0 0 62 -70Z" fill="${Cd}" opacity=".7"/>
 <ellipse cx="${ex}" cy="30" rx="12" ry="9" fill="${red}"/>${f}
 ${fl('M-98 -44 C-98 -140 -52 -172 6 -170 C62 -168 98 -130 98 -44Z',Y,8)}
 <path d="M60 -150 C92 -128 96 -84 94 -50 L66 -50 C72 -90 72 -122 60 -150Z" fill="${Yd}" opacity=".55"/>
 ${[-60,-30,0,30,60].map(x=>ln(`M${x} -84 Q${x*.85} -130 ${x*.5} -160`,3.5)).join('')}
 <g transform="translate(66 -96) rotate(22)"><rect x="-6" y="-78" width="12" height="96" fill="#DDBE8E" stroke="${K}" stroke-width="5"/><path d="M-6 -78 h12 v30 l-4 -7 -4 9 -4 -6z" fill="#3A3330"/><circle cx="0" cy="-84" r="12" fill="#3A3330" stroke="${K}" stroke-width="5"/><path d="M2 -106 q-14 -14 0 -28 q12 -12 0 -26" fill="none" stroke="#A7A3A0" stroke-width="6" stroke-linecap="round"/></g>
 ${fl('M-108 -72 Q0 -98 108 -72 L106 -28 Q0 -54 -106 -28Z',Y,8)}
 ${[-84,-62,-40,-18,4,26,48,70,90].map(x=>ln(`M${x} ${-78-(1-(x/108)**2)*9} L${x} ${-42-(1-(x/108)**2)*9}`,3.5)).join('')}
 <g transform="translate(4 -188)">${fl('M-34 4 l-6 -14 14 -4 2 -16 14 6 10 -14 10 13 15 -4 0 16 14 5 -8 13 6 13 -15 3 -6 14 -13 -7 -12 8 -8 -12 -15 0z',T,7)}</g>`;
}
function scarf(t=1){return fl('M-66 84 Q0 122 66 84 Q84 104 70 124 Q0 160 -70 124 Q-84 104 -66 84Z',T,8)+ln('M-50 110 Q0 134 50 110',3.5)+(t?fl('M34 128 L78 120 L96 214 L50 222Z',T,8)+ln('M44 168 L86 160',4)+ln('M50 190 L90 182',4)+[54,66,78,90].map(x=>ln(`M${x} ${232-x*.16} l3 15`,5)).join(''):'');}
function body(arms,legs){const h=(x,y)=>`<circle cx="${x}" cy="${y}" r="17" fill="${K}"/>`;
 return legs.map(l=>ln(l.d,10)+`<ellipse cx="${l.x}" cy="${l.y}" rx="24" ry="10" fill="${K}"/>`).join('')+
 arms.filter(a=>a.back).map(a=>ln(a.d,10)+h(a.x,a.y)).join('')+
 fl('M-44 118 Q-62 210 -52 300 Q0 318 52 300 Q62 210 44 118Z',V,8)+`<path d="M30 130 Q48 210 38 302 L52 298 Q62 210 44 118Z" fill="${Vd}" opacity=".8"/>`+ln('M-55 184 Q0 198 55 184',5)+ln('M-57 242 Q0 258 57 242',5)+ln('M0 140 V306',5)+
 arms.filter(a=>!a.back).map(a=>ln(a.d,10)+h(a.x,a.y)).join('');}
const L0=[{d:'M-24 306 L-32 470',x:-40,y:474},{d:'M24 306 L32 470',x:40,y:474}];
const P={
 stand:['deadpan',0,[{d:'M-50 156 L-88 236 L-82 316',x:-82,y:322},{d:'M50 156 L88 236 L82 316',x:82,y:322}],L0],
 point:['doubt',1,[{d:'M-50 156 L-98 222 L-48 262',x:-46,y:262},{d:'M50 156 L118 172 L186 120',x:190,y:116}],L0],
 cold:['cold',0,[{d:'M-50 160 L-90 226 L22 218',x:28,y:216},{d:'M50 160 L90 240 L-22 250',x:-28,y:252}],[{d:'M-24 306 L-4 392 L-26 470',x:-34,y:474},{d:'M24 306 L4 392 L26 470',x:34,y:474}]],
 walk:['deadpan',1,[{d:'M-46 156 L-96 214 L-120 282',x:-122,y:288,back:1},{d:'M46 156 L92 222 L150 236',x:156,y:236}],[{d:'M-20 306 L-50 390 L-104 462',x:-102,y:470},{d:'M20 306 L66 384 L74 470',x:84,y:474}]],
};
const fig=(n,x,y,s)=>{const[a,l,b,c]=P[n];return`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="482" rx="120" ry="14" fill="#000" opacity=".12"/>${body(b,c)}${scarf()}${head(a,l)}</g>`};
const face=(m,l,x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${scarf(0)}${head(m,l)}</g>`;
const svg=(b)=>`<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><rect width="1920" height="1080" fill="#FEF7EE"/>${b}</svg>`;
const sheet=svg(fig('stand',250,330,1.02)+fig('point',640,330,1.02)+fig('cold',1090,330,1.02)+fig('walk',1560,330,1.02)+`<g>${face('deadpan',0,390,1000-25,.0001)}</g>`);
const faces=svg([['deadpan',0],['doubt',1],['cold',0],['alarm',0]].map(([m,l],i)=>face(m,l,270+i*460,600,1.75)).join(''));
const one=svg(fig('stand',960,390,1.32));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const[n,s]of Object.entries({'dud_reference':one,'dud_poses':sheet,'dud_faces':faces})){require('fs').writeFileSync(n+'.svg',s);await p.setContent(`<body style="margin:0">${s}`);await p.screenshot({path:n+'.png'});}
await b.close()})();
