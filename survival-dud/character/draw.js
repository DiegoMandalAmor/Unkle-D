// Dud v2: line weights and proportions measured on the reference (head r=172 px, outline 8 px, limbs 12 px, hands r=30 px)
const {chromium}=require('playwright');const fs=require('fs');
const K='#0B0A0A';
const ln=(p,w=12)=>`<path d="${p}" fill="none" stroke="${K}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const sh=(p,f,w=8)=>`<path d="${p}" fill="${f}" stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
const C={hat:'#A9853F',hatS:'#8B6B31',cuff:'#8A6A2F',cuffS:'#6F5425',pom:'#4F6767',pomS:'#3D5252',scarf:'#4F6767',scarfS:'#3D5252',hair:'#4A2F25',hairS:'#37231C',face:'#FAEBD5',faceS:'#DCCBB4',match:'#C9A676',char:'#2B2422'};
function face(m){ // features sit right of centre: 3/4 view
 const e=(x,y)=>`<ellipse cx="${x}" cy="${y}" rx="15" ry="21" fill="${K}"/>`,lid=(x,y,h)=>`<rect x="${x-22}" y="${y-24}" width="44" height="${h}" fill="${C.face}"/>`+ln(`M${x-21} ${y-24+h} L${x+21} ${y-25+h}`,7);
 if(m=='deadpan')return e(8,6)+e(122,2)+lid(8,6,16)+lid(122,2,16)+ln('M-34 -36 L36 -32',7)+ln('M92 -35 L152 -44',7)+ln('M14 88 Q60 82 106 86',6);
 if(m=='doubt')return e(8,8)+e(122,-2)+lid(8,8,19)+ln('M-34 -24 L38 -20',7)+ln('M94 -38 Q122 -56 148 -38',7)+ln('M14 94 Q58 80 108 78',6);
 if(m=='cold')return ln('M-18 -12 L26 6 L-16 22',8)+ln('M146 -16 L106 2 L144 18',8)+ln('M-34 -28 L24 -42',7)+ln('M102 -44 L150 -32',7)+ln('M8 90 l14 -9 14 9 14 -9 14 9 14 -9 14 9 14 -9',6);
 if(m=='alarm')return e(8,4)+e(122,0)+ln('M-28 -34 Q4 -48 34 -36',7)+ln('M98 -38 Q122 -50 146 -36',7)+`<ellipse cx="62" cy="92" rx="17" ry="22" fill="${K}"/>`;
}
const tuft='M-150 -96 C-178 -60 -196 -10 -204 30 L-178 18 C-188 50 -200 84 -218 108 L-178 92 C-180 124 -186 146 -196 168 L-152 136 L-146 176 L-122 142 L-104 168 C-112 120 -136 60 -120 10 L-104 44 C-104 6 -96 -30 -84 -46 L-62 -16 C-56 -44 -40 -62 -14 -74 L-8 -48 C10 -66 34 -78 62 -84 L70 -58 C88 -74 108 -84 132 -90 C156 -60 170 -20 176 22 L196 8 L190 44 L214 34 C206 -20 186 -66 158 -100 Z';
function head(m){return `
 <circle r="172" fill="${C.face}"/><clipPath id="fc"><circle r="172"/></clipPath>
 <g clip-path="url(#fc)"><path d="M-172 20 C-130 130 20 170 150 100 L150 200 L-200 200 Z" fill="${C.faceS}"/><path d="M-150 -60 L-112 60 L-92 30 L-74 -20 L-50 2 L-2 -48 L8 -28 L74 -62 L82 -40 L150 -80 L150 -120 L-160 -120Z" fill="${C.faceS}"/></g>
 <circle r="172" fill="none" stroke="${K}" stroke-width="8"/>
 ${face(m)}
 ${sh(tuft,C.hair,7)}<path d="M-148 -84 C-176 -40 -186 0 -192 22 L-166 10 C-176 50 -184 76 -196 94 L-164 80 L-176 146 L-150 124 C-150 60 -150 -20 -120 -84Z" fill="${C.hairS}"/>
 <path d="M-150 -90 L-120 -60 L60 -84 L134 -84 L160 -96 L150 -130 L-140 -130Z" fill="${C.hair}"/>
 <g transform="translate(2 20) rotate(-6)">
  <g transform="translate(112 -150) rotate(28)"><rect x="-8" y="-118" width="16" height="130" fill="${C.match}" stroke="${K}" stroke-width="6"/><path d="M-6 -116 h12 v18 l-4 -8 -4 12 -4 -8z" fill="${C.char}"/><path d="M-13 -116 Q-15 -142 0 -146 Q15 -142 13 -116 Q0 -108 -13 -116Z" fill="${C.char}" stroke="${K}" stroke-width="6"/></g>
  ${sh('M-176 -96 C-176 -210 -112 -288 -6 -292 C104 -294 168 -216 170 -106 Z',C.hat)}
  <path d="M-172 -98 C-172 -206 -112 -280 -30 -288 C-92 -250 -126 -180 -128 -98Z" fill="${C.hatS}"/>
  ${[[-112,-66],[-62,-38],[-10,-8],[44,22],[98,50]].map(([a,b])=>`<path d="M${a} -128 Q${a*.94} -210 ${b} -282" fill="none" stroke="#6F5425" stroke-width="5" stroke-linecap="round"/>`).join('')}
  ${sh('M-194 -94 Q-188 -152 -178 -156 Q0 -196 174 -162 Q188 -150 190 -104 Q188 -96 180 -98 Q0 -130 -184 -86 Q-194 -86 -194 -94Z',C.cuff)}
  <path d="M-189 -94 Q-184 -148 -175 -151 L-136 -159 L-146 -98 L-184 -91Z" fill="${C.cuffS}"/>
  ${[-148,-112,-74,-36,4,44,84,122,156].map(x=>`<path d="M${x} ${-158-(1-(x/185)**2)*15} L${x-3} ${-106-(1-(x/185)**2)*14}" stroke="#57411C" stroke-width="5" stroke-linecap="round"/>`).join('')}
  ${sh('M-58 -300 l-16 -12 18 -10 -10 -20 22 0 2 -22 20 10 12 -18 14 18 20 -12 4 22 22 0 -8 20 18 12 -18 10 6 20 -22 -2 -8 16 -18 -12 -18 12 -12 -16 -22 4z',C.pom,7)}
  <path d="M-52 -302 l-14 -10 18 -10 -10 -18 22 2 2 -20 12 8 -6 52 6 14 -10 -12z" fill="${C.pomS}"/>
 </g>`}
const scarf=()=>sh('M-58 152 Q4 186 74 146 Q92 158 88 184 Q10 232 -66 190 Q-74 166 -58 152Z',C.scarf,7)+`<path d="M-54 158 Q-30 170 -14 172 L-18 208 Q-44 204 -62 188 Q-68 170 -54 158Z" fill="${C.scarfS}"/>`+ln('M-30 180 Q16 198 62 172',4)+sh('M-22 204 L18 206 L8 300 L-40 292Z',C.scarf,7)+`<path d="M-19 208 L-8 208 L-24 292 L-36 290Z" fill="${C.scarfS}"/>`+[-34,-20,-6,6].map(x=>ln(`M${x} ${298+x*.1} l-3 16`,5)).join('');
const H=(x,y)=>`<circle cx="${x}" cy="${y}" r="30" fill="${K}"/>`,F=(x,y)=>`<ellipse cx="${x}" cy="${y}" rx="36" ry="15" fill="${K}"/>`;
// neck 0,176 ; hip 0,520 ; feet ~ 860
const P={
 stand:['deadpan','M4 190 V520','M4 200 L-92 380 L-120 560','M4 200 L104 376 L126 556',[-122,574],[128,572],'M4 520 L-62 856','M4 520 L70 856',[-76,864],[86,864]],
 point:['doubt','M4 190 V520','M4 200 L-120 360 L-26 486','M4 200 L150 330 L264 176',[-14,500],[276,158],'M4 520 L-62 856','M4 520 L70 856',[-76,864],[86,864]],
 cold:['cold','M4 190 Q-8 360 4 520','M4 206 L-112 356 L66 400','M4 206 L120 350 L-58 332',[82,402],[-74,330],'M4 520 L46 690 L-26 856','M4 520 L-30 690 L50 856',[-36,864],[66,864]],
 walk:['deadpan','M14 190 Q6 360 -6 520','M12 206 L-96 352 L-164 470','M12 206 L110 360 L220 410',[-172,486],[236,416],'M-6 520 L-70 690 L-190 830','M-6 520 L86 680 L96 856',[-196,842],[114,864]],
};
const fig=(n,x,y,s)=>{const[a,t,l1,l2,h1,h2,g1,g2,f1,f2]=P[n];return `<g transform="translate(${x} ${y}) scale(${s})">${ln(g1)+ln(g2)+F(...f1)+F(...f2)+ln(t)+ln(l1)+ln(l2)}${n=='cold'?'':''}${scarf()}${H(...h1)+H(...h2)}${head(a)}</g>`};
const bust=(m,x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${ln('M4 190 L-90 360')+ln('M4 190 L104 356')+ln('M4 190 V370')+scarf()+head(m)}</g>`;
const tex=`<filter id="t" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="4" seed="4"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .28  0 0 0 0 .2  .5 .3 0 0 -.33"/></filter>`;
const svg=(b,bg='#FEF7EE')=>`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1920" height="1080"><defs>${tex}</defs>${bg?`<rect width="1920" height="1080" fill="${bg}"/>`:''}${b}${bg?'<rect width="1920" height="1080" filter="url(#t)" opacity=".28"/>':''}</svg>`;
const out={dud_reference:svg(fig('stand',960,345,.8)),
 dud_poses:svg(fig('stand',270,330,.8)+fig('point',720,330,.8)+fig('cold',1210,330,.8)+fig('walk',1650,330,.8)),
 dud_faces:svg(['deadpan','doubt','cold','alarm'].map((m,i)=>bust(m,255+i*470,560,1.02)).join(''))};
module.exports={fig,bust,svg};
if(require.main===module)(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const[n,s]of Object.entries(out)){fs.writeFileSync(n+'.svg',s);await p.setContent(`<body style="margin:0">${s}`);await p.screenshot({path:n+'.png'})}
if(process.argv[2]){ // private match test: Dud over a background frame
 const im=f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64');
 await p.setContent(`<body style="margin:0;background:url(${im(process.argv[2])})">${svg(fig('point',1010,390,.95),'')}`);await p.screenshot({path:process.argv[3]})}
await b.close()})();
