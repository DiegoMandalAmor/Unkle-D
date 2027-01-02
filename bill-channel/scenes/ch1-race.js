// Video 01, chapter 1 "The Race Against Heat": 26 pictures
const Z=require('./lib.js');const {B,K,R,rnd,mix,vary,P,L,rect,wood,planks,floor,stones,ice,glow,tint,vig,lantern,bill,pine}=Z;
const {G,sky,cloud,tuft,tree,bush,ox}=require('./old-west.js').helpers,{wall,window_,table,shelf,cheese,meat,eggs}=require('./kitchen.js').helpers;
const {person}=require('../characters/people.js'),world=require('./world.json').d;
const who=(kind,x,y,k,o,flip=1)=>`<g transform="translate(${x},${y}) scale(${k*flip},${k})"><ellipse cy="392" rx="100" ry="15" fill="#000" opacity=".25"/>${person(kind,o)}</g>`;
const flip=s=>s.replace(/scale\(([\d.]+)\)/,'scale(-$1,$1)');
const A=B.poses;
A.run=['M0 40Q-60 50-92 110',-92,110,'M0 40Q60 70 96 30',96,30,'M0 210Q-50 270-120 290L-150 256M0 210Q60 240 76 300L60 380L92 386'];
A.shrug=['M0 40Q-60 90-110 36',-110,36,'M0 40Q60 90 110 36',110,36];
A.hold=['M0 40Q-50 90 40 116',40,116,'M0 40Q50 74 104 104',104,104];
A.up=['M0 40Q-70 20-100-60',-100,-60,'M0 40Q70 20 100-60',100,-60];
A.point=['M0 40Q-60 74-62 150',-62,150,'M0 40Q70 40 128 8',128,8];
const T=(x,y,s,z,c='#fff',o='')=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" fill="${c}" stroke="${K}" stroke-width="${z*.2}" paint-order="stroke" stroke-linejoin="round" font-weight="900" ${o}>${s}</text>`;
const sign=(x,y,a,b)=>G(x,y,1,wood(-12,60,24,200,'#7a4f31',true)+wood(-190,-90,380,160,'#c08a55',false,7)+`<text y="-18" font-size="64" text-anchor="middle" fill="${K}" font-weight="900">${a}</text><text y="46" font-size="56" text-anchor="middle" fill="#b4352b" font-weight="900">${b}</text>`);
const burst=(a,b,cx=960,cy=540)=>{let o=`<rect width="1920" height="1080" fill="${a}"/>`;for(let i=0;i<18;i++){const t=i*Math.PI/9,u=t+Math.PI/18;o+=`<path d="M${cx} ${cy}L${cx+1700*Math.cos(t)} ${cy+1700*Math.sin(t)}L${cx+1700*Math.cos(u)} ${cy+1700*Math.sin(u)}z" fill="${b}"/>`}return o};
const X=(x,y,r)=>L(`M${x-r} ${y-r}L${x+r} ${y+r}M${x+r} ${y-r}L${x-r} ${y+r}`,64)+L(`M${x-r} ${y-r}L${x+r} ${y+r}M${x+r} ${y-r}L${x-r} ${y+r}`,46,'#e0382e');
const sun=(x,y,r,f='')=>{let o='';for(let i=0;i<16;i++)o+=`<g transform="translate(${x},${y}) rotate(${i*22.5})">${P(`M${-r*.16} ${-r*1.12}L0 ${-r*(i%2?1.42:1.62)}L${r*.16} ${-r*1.12}z`,'#ffb52e',5)}</g>`;return o+`<circle cx="${x}" cy="${y}" r="${r}" fill="#ffd84a" stroke="${K}" stroke-width="7"/><path d="M${x-r*.72} ${y-r*.3}Q${x-r*.5} ${y-r*.8} ${x} ${y-r*.82}" fill="none" stroke="#fff" stroke-width="${r*.09}" stroke-linecap="round" opacity=".7"/>`+(f?G(x-8*r/92,y,r/92,f):'')};
const jug=(x,y,k,m='#fdfdfb',c='#c98f5f')=>G(x,y,k,L('M62-168Q134-180 124-112T66-50',30)+L('M62-168Q134-180 124-112T66-50',17,mix(c,K,.15))+P('M-60 0Q-96-40-90-96Q-84-146-48-172L-56-214H56L48-172Q84-146 90-96Q96-40 60 0z',c,7)+P('M-86-74H86Q90-88 88-104H-88Q-90-88-86-74z','#f1e0bd',5)+`<path d="M-66-40Q-76-110-40-150" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".4"/><ellipse cy="-214" rx="58" ry="17" fill="${m}" stroke="${K}" stroke-width="7"/>`);
const stink=(x,y,k=1)=>G(x,y,k,[[-50,0],[0,-26],[50,0]].map(([a,h])=>L(`M${a} ${h}q-30-30 0-62t0-62`,17)+L(`M${a} ${h}q-30-30 0-62t0-62`,9,'#9cb54a')).join(''));
const germ=(x,y,k,c,f=0)=>{let o='';for(let i=0;i<11;i++){const a=i*Math.PI*2/11+.2;o+=L(`M${Math.cos(a)*52} ${Math.sin(a)*44}L${Math.cos(a)*76} ${Math.sin(a)*66}`,8)+`<circle cx="${Math.cos(a)*78}" cy="${Math.sin(a)*68}" r="8" fill="${c}" stroke="${K}" stroke-width="4"/>`}
 return G(x,y,k,o+`<ellipse rx="58" ry="50" fill="${c}" stroke="${K}" stroke-width="6"/><ellipse cx="-20" cy="-24" rx="18" ry="9" fill="#fff" opacity=".45"/>`+`<circle cx="-18" cy="-4" r="13" fill="#fff" stroke="${K}" stroke-width="4"/><circle cx="20" cy="-4" r="13" fill="#fff" stroke="${K}" stroke-width="4"/><circle cx="-16" cy="-3" r="5.5" fill="${K}"/><circle cx="22" cy="-3" r="5.5" fill="${K}"/>`+(f?L('M-14 22Q2 34 18 22',5):P('M-16 16H20Q16 38 2 38T-16 16z','#8a2f3a',4)))};
const GC=['#8fcf5a','#e58ac0','#f0a33a','#7fc4e8','#b594e6'];
// ship: waterline at 0, about 900 wide. sails=false for a docked ship
const ship=(sails=true)=>{let o=L('M380-120L540-190',16)+L('M380-120L540-190',8,'#8f5c36');
 for(const [x,h,w] of [[-230,560,120],[10,660,150],[230,570,125]]){o+=wood(x-9,-h-50,18,h-40,'#8f5c36',true,5);o+=P(`M${x+9} ${-h-50}l70 18-70 18z`,'#d1493f',4);
  for(let i=0;i<3;i++){const b=-130-(h-130)*(i)/3,t=-130-(h-130)*(i+1)/3+22,q=w*(1-i*.19),r=w*(1-(i+1)*.19);o+=sails?P(`M${x-r} ${t}H${x+r}Q${x+q+34} ${(t+b)/2} ${x+q} ${b}Q${x} ${b-34} ${x-q} ${b}Q${x-q+30} ${(t+b)/2} ${x-r} ${t}z`,'#f7efdb',5)+L(`M${x-r+22} ${t+20}Q${x-q+44} ${(t+b)/2} ${x-q+30} ${b-26}`,4,'#c9b48c',.8):P(`M${x-r-8} ${t}Q${x-r/2} ${t+26} ${x} ${t+12}T${x+r+8} ${t}L${x+r} ${t-12}H${x-r}z`,'#f2e8d2',5);o+=wood(x-r-14,t-14,2*r+28,12,'#7a4f31',false,4)}}
 o+=L('M-400-130L-230-600M10-700L240-610M-230-600L10-700M240-610L530-188',3.5,K,.7);
 return o+P('M-430-150L-400-130H340L430-160Q390-10 290 46H-310Q-400 10-430-150z','#6b432c',7)+P('M-421-104H406Q398-76 388-58H-412z','#f1e3c6',5)+[-320,-210,-100,10,120,230,320].map(x=>rect(x-15,-96,30,26,'#33303c',4)).join('')+L('M-380-10H350M-356 18H320',4,'#3f2719')};
const rip=(n,y0,y1,a='#c9ecf5',b='#25648c')=>{let q='';for(let i=0;i<n;i++)q+=L(`M${R(0,1850)} ${R(y0,y1)}q${R(14,26)} -10 ${R(34,50)} 0t${R(34,50)} 0`,5,rnd()<.6?a:b,.75);return q};
const sea=(y,a,b,id)=>`<linearGradient id="${id}" x2="0" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`+P(`M-10 ${y}H1930V1090H-10z`,`url(#${id})`,5);
const snowf=(n,y=1080)=>{let o='';for(let i=0;i<n;i++)o+=`<circle cx="${R(0,1920)}" cy="${R(0,y)}" r="${R(2,6)}" fill="#fff" opacity="${R(.5,.95)}"/>`;return o};
const dust=(x,y,w,n,h=18)=>{let q=P(`M${x} ${y+h*.6}Q${x+w*.2} ${y-h} ${x+w*.5} ${y-h*.7}T${x+w} ${y+h*.6}Q${x+w*.5} ${y+h*1.1} ${x} ${y+h*.6}z`,'#e3bd74',5);for(let i=0;i<n;i++)q+=L(`M${x+R(20,w-26)} ${y+R(-h*.3,h*.6)}l${R(-9,9)} ${R(-6,6)}`,4,i%3?'#b98a3e':'#f8e2a8');return q};
const crack=(x,y)=>'';
const out={};
// 1 Boston, loading the ship
{let o=sky('h1','#86a9cc','#dbe8f2','#f6e6d4')+cloud(300,140,1.2)+cloud(1250,110,1.1);
 for(let i=0;i<15;i++){const x=-20+i*132,h=R(130,230),c=vary(['#b3604c','#a8705a','#c98f6a'][i%3],.1);o+=rect(x,560-h,128,h+60,c,5)+P(`M${x-8} ${560-h}L${x+64} ${500-h}L${x+136} ${560-h}z`,'#f4f8ff',5);for(let r=0;r<Math.floor(h/62);r++)for(let j=0;j<3;j++)o+=rect(x+16+j*36,580-h+r*58,22,32,'#ffe3a0',3)}
 o+=G(560,560,1,rect(-44,-300,88,330,'#f1ebe0',6)+P('M-52-300L0-470 52-300z','#8fa6b8',6)+rect(-18,-250,36,54,'#5a6a80',4)+L('M0-470V-510M-14-496H14',6));
 o+=sea(600,'#7fb0cc','#3a7396','h1w')+rip(36,630,900)+G(1130,800,.98,ship(false));
 o+=planks(-10,870,1940,220,4,'#a8764a')+P('M-10 866Q400 846 900 862T1930 858V884Q1000 892-10 886z','#f4f8ff',4);for(let i=0;i<5;i++)o+=wood(60+i*440,850,44,110,'#6d452b',true)+P(`M${54+i*440} 854q28-26 56 0z`,'#f4f8ff',4);
 o+=L('M1160 240V610',7)+L('M1100 690L1160 610 1220 690',6)+ice(1080,690,160,104,40);
 o+=ice(90,870,190,120,46)+ice(290,870,190,120,46)+ice(180,742,190,120,46)+who('sailor',640,590,.96,{face:'calm',pose:'point'})+who('sailor',1560,596,.96,{face:'stern',pose:'up'});
 o+=sign(300,360,'BOSTON','1833');out.c1_harbor=o+snowf(60)+vig(.3)}
// 2 the hold
{let o=planks(-10,-10,1940,1100,12,'#7a5034');for(let i=0;i<7;i++){const x=i*310-40;o+=P(`M${x} -10H${x+56}Q${x+30} 540 ${x+56} 1090H${x}Q${x-26} 540 ${x} -10z`,'#5c3a26',6)}o+=wood(-10,-10,1940,90,'#8a5a38',false,7);
 o+=rect(760,-10,400,60,'#cfe6f8',6)+`<path d="M770 50H1150L1500 1080H420z" fill="#dff0ff" opacity=".22"/>`;
 for(let r=0;r<5;r++){const n=9-(r>2?(r-2)*2:0),x0=40+(r>2?(r-2)*200:0)+(r%2)*26;for(let i=0;i<n;i++)o+=ice(x0+i*200,900-r*142,194,122,46);o+=dust(x0-10,900-r*142-12,n*200+40,56,16)}
 o+=dust(-20,1040,1960,120,50)+who('sailor',1690,650,.98,{face:'wow',pose:'up'});
 o+=tint('#8a93b8',.32)+glow('hd',960,60,1000,'#dff1ff',.4)+T(960,560,'180 TONS',210,'#ffd23f');out.c1_hold=o+vig(.5)}
// 3 the route, two states
{const Xx=l=>(l+100)*8.5+20,Y=l=>(66-l)*8.5+70;const pts=[[-71,42],[-45,26],[-29,2],[-24,-20],[-4,-36],[20,-40],[48,-32],[70,-12],[84,8],[88,21]].map(([a,b])=>[Xx(a),Y(b)]);
 let base=`<rect width="1920" height="1080" fill="#b9dbe2"/>`;for(let i=0;i<70;i++)base+=L(`M${R(0,1880)} ${R(0,1060)}q12-8 24 0t24 0`,4,'#8fbfcb',.7);
 base+=`<path d="${world}" transform="translate(8,12)" fill="#1d1a22" opacity=".2"/><path d="${world}" fill="#f0dca8" stroke="${K}" stroke-width="5" stroke-linejoin="round"/>`;
 base+=`<path d="M0 ${Y(0)}H1920" stroke="#d1493f" stroke-width="5" stroke-dasharray="6 18" stroke-linecap="round" opacity=".8"/>`;
 const curve=n=>{let d=`M${pts[0]}`;for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[i],c=pts[i+1],e=pts[Math.min(pts.length-1,i+2)];d+=`C${b[0]+(c[0]-a[0])/6} ${b[1]+(c[1]-a[1])/6} ${c[0]-(e[0]-b[0])/6} ${c[1]-(e[1]-b[1])/6} ${c[0]} ${c[1]}`}return d};
 const dot=([x,y],c)=>`<circle cx="${x}" cy="${y}" r="20" fill="${c}" stroke="${K}" stroke-width="7"/>`;
 const mk=(n,t)=>base+`<path d="${curve(n)}" fill="none" stroke="${K}" stroke-width="20" stroke-linecap="round" stroke-dasharray="26 32"/><path d="${curve(n)}" fill="none" stroke="#d1493f" stroke-width="11" stroke-linecap="round" stroke-dasharray="26 32"/>`+dot(pts[0],'#ffd23f')+dot(pts[9],'#ffd23f')+G(pts[n][0]-(n==9?70:0),pts[n][1]+(n==9?90:10),.24,ship())+T(pts[0][0]-72,pts[0][1]-34,'BOSTON',62)+T(pts[9][0]+40,pts[9][1]-50,'INDIA',72)+t;
 out.c1_map1=mk(3,'')+vig(.3);out.c1_map2=mk(8,T(1050,560,'4 MONTHS',92,'#ffd23f'))+vig(.3)}
// 4 the hottest waters
{let o=sky('h4','#f0803a','#ffb54a','#ffe39a')+`<circle cx="1480" cy="330" r="420" fill="#fff0b0" opacity=".35"/>`+sun(1480,330,220,B.face.stern)+cloud(300,200,1,'#ffd9a0',.7)+sea(640,'#3fb0b8','#1d6f8c','h4w')+rip(50,670,1060,'#d8f7ee','#175c78');
 o+=G(720,820,1.06,ship());o+=P('M240 870Q300 838 380 862T560 860T740 866T920 858T1100 866T1230 860Q1200 930 960 920T480 924T240 870z','#2f95a4',0)+L('M240 866q40-22 84 0t84 0t84 0t84 0t84 0t84 0t84 0t84 0t84 0t84 0t84 0',8,'#eafff8');
 for(const [x,y] of [[1150,660],[1400,690],[1660,665],[120,690]])o+=L(`M${x} ${y}q-26-30 0-60t0-60`,11,'#fff',.75);
 for(let i=0;i<9;i++)o+=L(`M${1480-(150-i*12)+R(-20,20)} ${665+i*40}h${300-i*26}`,11,'#ffe79a',.6);out.c1_hot=o+vig(.25)}
// 5 arrival in Calcutta
{let o=sky('h5','#f2a45a','#ffd08a','#fff0c8')+sun(300,230,90)+cloud(1400,130,1.1,'#fff1d8',.8);
 const dome=(x,w,h,c)=>rect(x,620-h,w,h,c,5)+P(`M${x+w*.1} ${620-h}Q${x-w*.04} ${620-h-w*.5} ${x+w/2} ${620-h-w*.72}Q${x+w*1.04} ${620-h-w*.5} ${x+w*.9} ${620-h}z`,mix(c,'#ffffff',.3),5)+L(`M${x+w/2} ${620-h-w*.72}v-34`,6)+[.2,.5,.8].map(t=>P(`M${x+w*t-15} 620V${620-h*.5}q15-30 30 0V620z`,'#7a4a3a',4)).join('');
 o+=dome(900,210,170,'#e9c9a0')+dome(1130,150,110,'#dba87c')+dome(1300,240,200,'#f0d8b4')+dome(1560,160,130,'#dba87c')+dome(1740,200,170,'#e9c9a0')+sea(620,'#6cc0b8','#2f8a94','h5w')+rip(36,650,860,'#e2fbf0','#22737e')+G(560,820,.94,ship(false));
 const palm=(x,y,k)=>G(x,y,k,P('M-20 0Q10-180-6-380H18Q40-180 24 0z','#9a6a44',6)+[-150,-110,-70,-30,10,190].map(a=>`<g transform="translate(6,-380) rotate(${a})">${P('M0 0Q90-60 190 20Q90-10 0 14z','#4f9a4c',5)}</g>`).join(''));
 o+=palm(1830,880,1.15)+palm(80,880,1)+planks(-10,860,1940,230,4,'#b98556');
 o+=who('sailor',720,590,1,{face:'happy',pose:'present'})+L('M860 870h300',9,'#9fd6ee')+ice(880,750,260,180,66)+`<ellipse cx="1020" cy="944" rx="200" ry="18" fill="#a9dcf0" stroke="${K}" stroke-width="4"/>`+ice(880,752,260,180,66);
 for(const x of [930,1030,1130])o+=L(`M${x} 690q-20-24 0-48t0-48`,9,'#fff',.85);
 o+=who('merchant',1350,586,1.04,{face:'wow',pose:'up'},-1)+who('merchant2',1610,596,1,{face:'wow',pose:'shrug'},-1);out.c1_india=o+vig(.25)}
// 6-7 no fridge, no electricity
const mfr=(x,y,k)=>G(x,y,k,rect(-170,-640,340,640,'#dfe7ec',8,26)+L('M-166-420H166',7)+rect(118,-580,20,120,'#9aa7b2',5,8)+rect(118,-380,20,180,'#9aa7b2',5,8)+`<path d="M-140-600V-440M-140-390V-60" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/>`+rect(-130,0,50,22,K,4)+rect(80,0,50,22,K,4));
out.c1_nofridge=burst('#f2b84a','#f7ca6c')+`<ellipse cx="960" cy="930" rx="300" ry="34" fill="#000" opacity=".2"/>`+mfr(960,910,1.15)+X(960,540,290)+vig(.25);
out.c1_nopower=burst('#4f8fb8','#63a2ca')+G(960,540,1.6,P('M-60 110Q-64 60-110 10A150 150 0 1 1 110 10Q64 60 60 110z','#ffe98a',7)+L('M-30 106L-44-20-14 10 0-26 14 10 44-20 30 106',6,'#e0872b')+rect(-62,110,124,30,'#9aa7b2',6)+rect(-56,140,112,28,'#7f8c98',6)+P('M-40 168H40L20 200H-20z',K,4)+L('M-90-60Q-76-106-36-120',12,'#fff',.8))+X(960,520,290)+vig(.25);
// 8 wood, sawdust, idea
{const W=G(330,640,1,wood(-210,40,420,74,'#a8723f',false,7)+wood(-180,-40,420,74,'#c08a55',false,7)+wood(-220,-120,420,74,'#9c6838',false,7)),D=dust(740,690,440,90,150),I=G(1590,560,1.15,P('M-44 86Q-48 48-84 8A112 112 0 1 1 84 8Q48 48 44 86z','#ffe14a',7)+rect(-46,86,92,24,'#9aa7b2',6)+rect(-40,110,80,22,'#7f8c98',6)+[-150,-110,-70,-30,-190,10].map(a=>`<g transform="translate(0,-60) rotate(${a})">${L('M156 0H206',16)+L('M156 0H206',8,'#ffe14a')}</g>`).join('')+L('M-22 84L-32-10-10 12 0-14 10 12 32-10 22 84',5,'#e0872b'));
 const pan=(i,c)=>rect(40+i*625,130,590,820,c,8,30),mk=n=>`<rect width="1920" height="1080" fill="#fbf0da"/>`+pan(0,'#f0cfa0')+(n>1?pan(1,'#cfe2d2'):'')+(n>2?pan(2,'#c9dcf2'):'')+W+T(335,890,'WOOD',92)+(n>1?D+T(960,890,'SAWDUST',92):'')+(n>2?I+T(1585,890,'A GOOD IDEA',74,'#ffd23f'):'')+vig(.18);
 out.c1_just1=mk(1);out.c1_just2=mk(2);out.c1_just3=mk(3)}
// 9 how did they do it
out.c1_how=burst('#6f9fc4','#82b0d3',1250,560)+`<ellipse cx="1290" cy="944" rx="380" ry="40" fill="#bfe6f5" stroke="${K}" stroke-width="5"/>`+ice(1030,560,440,350,120)+L('M1080 910v22M1240 910v30M1420 910v18',12,'#cfeaf6')+bill(560,500,1.34,{face:'confused',pose:'think'})+T(1290,410,'?',260,'#ffd23f')+T(960,300,'?',150)+T(1640,320,'?',170)+vig(.25);
// 10 the family at the table
{let o=wall()+window_(200,150,400,320)+shelf();o+=who('mother',1310,470,1.1,{face:'worry',pose:'hips'})+bill(620,480,1.16,{face:'worry',pose:'hips'})+who('kid',970,640,.82,{face:'worry',pose:'stand'})+table(790);
 o+=jug(330,798,.95)+cheese(620,796,.9)+eggs(960,796,.85)+meat(1290,796,.95)+G(1600,796,.9,P('M-90 0Q-120-60-70-96Q0-130 70-96Q120-60 90 0z','#d99a4e')+L('M-40-98l16 40M0-106l12 42M40-98l8 40',6,'#8a5a2b'));
 out.c1_family=o+tint('#ffd9a0',.25)+glow('fm',400,300,1000,'#ffe2a0',.35)+vig(.3)}
// 11 long before the fridge
{let o='';for(let i=0;i<9;i++)for(let j=0;j<16;j++)o+=rect(j*124-20,i*92-10,124,92,vary('#dbeae6',.04),3,2);o+=rect(-10,780,1940,310,'#b8a58e',6);for(let i=0;i<9;i++)o+=L(`M${960+(i-4)*230} 780L${960+(i-4)*480} 1090`,4,'#8a765e');
 o+=rect(-10,560,760,230,'#5f8f96',6)+rect(-10,530,780,40,'#f1ebe0',6)+[60,300,540].map(x=>rect(x,600,200,170,'#6fa2a9',5,8)+rect(x+84,620,34,12,'#e0b84a',4)).join('')+rect(-10,80,700,220,'#5f8f96',6)+[20,246,470].map(x=>rect(x,100,200,180,'#6fa2a9',5,8)).join('');
 o+=`<ellipse cx="1330" cy="960" rx="280" ry="26" fill="#000" opacity=".25"/>`+mfr(1330,940,1.28)+bill(820,540,1.14,{face:'confused',pose:'point'});for(const a of [0,1,2])o+=L(`M1610 ${440+a*60}q22 -14 44 0t44 0`,9,'#5f8f96',.8);out.c1_fridge=o+vig(.28)}
// 12 this is Bill
{let o=sky('h12','#4fa3e0','#bfe6f5','#eaf6d8')+cloud(300,190,1.4)+cloud(1560,150,1.3)+P('M-10 620Q400 480 900 590T1930 560V1090H-10z','#a5cf7c',5);for(let i=0;i<7;i++)o+=tree(80+i*300,690+R(-10,10),.6,vary('#5f9f52',.1));o+=P('M-10 820Q600 740 1200 800T1930 780V1090H-10z','#8fc766',6);for(let i=0;i<50;i++)o+=tuft(R(0,1920),R(850,1075),'#5f9440',1.2);
 o+=bill(960,600,1.95,{face:'happy',pose:'wave'})+`<g transform="translate(385,480) rotate(-6)">${wood(-260,-120,520,220,'#c08a55',false,8)}<text y="42" font-size="170" text-anchor="middle" font-weight="900" fill="#fff6df" stroke="${K}" stroke-width="26" paint-order="stroke" stroke-linejoin="round">BILL</text></g>`;out.c1_bill=o+vig(.2)}
// 13 July on the farm
{const house=G(470,800,1,planks(-250,-250,500,250,7,'#b98556')+P('M-300-240L-210-420H210L300-240z','#7a4a3a',7)+stones(120,-500,80,130,34,'#9a9290')+rect(120,-500,80,130,'none',6)+rect(-50,-180,100,180,'#7a4f31',6)+rect(-200,-180,100,90,'#ffe3a0',6)+L('M-150-180V-90M-200-135H-100',5)+rect(100,-180,100,90,'#ffe3a0',6)+L('M150-180V-90M100-135H200',5));
 let o=sky('h13','#3f9be0','#a9dcf2','#fff0c0')+`<circle cx="1480" cy="280" r="330" fill="#fff3b8" opacity=".4"/>`+sun(1480,280,170,B.face.happy)+P('M-10 640Q400 540 900 620T1930 590V1090H-10z','#c9c26a',5);for(let i=0;i<8;i++)o+=tree(800+i*160,680+R(-8,8),.42,'#7fa04a');o+=P('M-10 780Q700 720 1200 770T1930 760V1090H-10z','#d8b65c',6)+house;
 for(let i=0;i<80;i++)o+=tuft(R(0,1920),R(830,1075),rnd()<.5?'#a8863a':'#f0d98a',R(.9,1.4));for(const x of [900,1260,1700])o+=L(`M${x} 800q-22-26 0-52t0-52`,10,'#fff',.7);o+=bill(1060,620,1.05,{face:'worry',pose:'hips'});
 o+=G(340,210,1,rect(-210,-120,420,230,'#fdf6e6',7,10)+rect(-210,-120,420,70,'#d1493f',7,10)+`<text y="-64" font-size="54" font-weight="900" text-anchor="middle" fill="#fff">JULY</text><text y="70" font-size="112" font-weight="900" text-anchor="middle" fill="${K}">1850s</text>`);out.c1_july=o+vig(.2)}
// 14 a problem
out.c1_problem=sky('h14','#ffb54a','#ffd98a','#ffe9b8')+burst('#f4a93f','#f9bd5d',700,520)+bill(960,820,3.3,{face:'worry',pose:'stand'})+[[1390,360],[1440,620]].map(([x,y])=>G(x,y,1.5,P('M0-40Q-30 6 0 26Q30 6 0-40z','#8fd0f5',5))).join('')+vig(.3);
// 15 fresh milk
{let o=sky('h15','#8cc8ea','#ffe6c0','#fff3d0')+`<circle cx="360" cy="420" r="90" fill="#ffe27a"/><circle cx="360" cy="420" r="190" fill="#ffe9a0" opacity=".4"/>`+cloud(1300,170,1.2)+P('M-10 560Q500 460 1000 550T1930 520V1090H-10z','#a5cf7c',5)+P('M-10 720Q600 660 1200 710T1930 700V1090H-10z','#8fc766',6);
 for(let i=0;i<11;i++)o+=wood(i*196-20,640,26,150,'#8a6648',true);for(const y of [664,716])o+=wood(-10,y,1940,20,'#9c7654');for(let i=0;i<60;i++)o+=tuft(R(0,1920),R(810,1075),'#5f9440',1.1);
 o+=`<ellipse cx="480" cy="950" rx="300" ry="24" fill="#000" opacity=".2"/>`+G(480,950,1.75,ox('#9a5a3a'))+G(470,820,1,P('M-40 0Q-46 46-20 50T30 44T44 0z','#f0b3a6',5));
 o+=bill(1290,520,1.28,{face:'happy',pose:'hold'})+jug(1400,800,.94);for(const [x,y,s] of [[1560,520,26],[1620,640,18],[1230,300,0]])if(s)o+=P(`M${x} ${y-s*1.6}L${x+s*.4} ${y-s*.4} ${x+s*1.6} ${y} ${x+s*.4} ${y+s*.4} ${x} ${y+s*1.6} ${x-s*.4} ${y+s*.4} ${x-s*1.6} ${y} ${x-s*.4} ${y-s*.4}z`,'#fff6b8',4);out.c1_fresh=o+vig(.2)}
// 16 old boot
const boot=(x,y,k)=>G(x,y,k,P('M-80-240Q-40-256 10-240L16-120Q70-96 120-70Q150-46 140 0H-84Q-70-120-80-240z','#7a5638',7)+P('M-90 0H146V24H-90z','#3f2a20',6)+L('M-20-200L14-190M-18-160L16-150M-12-122L26-112',7,'#e8cfa0')+P('M100-50Q120-66 140-40L134-14Q112-20 100-50z','#33232a',5)+rect(-66,-90,46,44,'#a98a5a',5)+L('M-72-96l10 10M-16-96l-10 10M-72-40l10-10M-16-40l-10-10',4));
{let o=wall()+window_(200,150,400,320)+rect(200,150,400,320,'#22305a',5)+`<circle cx="470" cy="240" r="38" fill="#fbf3cf"/>`+L('M400 150V470M200 310H600',12,'#8f5c36')+tint('#7f86c4',.55)+`<g style="filter:brightness(.88)">${flip(bill(1480,500,1.3,{face:'scared',pose:'shrug'}))}</g>`+table(820).replace(/^/,'<g style="filter:brightness(.72)">')+'</g>';
 o+=jug(520,830,1.5,'#d5dc92')+stink(520,480,1.2)+boot(960,810,1.3)+stink(930,460,1.1)+glow('bt',740,600,700,'#ffc878',.4);out.c1_boot=o+T(740,1010,'=',0)+T(745,690,'=',170)+vig(.45)}
// 17 here's why: the magnifying glass
{let o=`<rect width="1920" height="1080" fill="#e9c592"/>`+planks(-10,-10,1940,1100,8,'#cf9a62')+jug(560,1010,3.2);
 o+=`<g transform="translate(1060,470)">${`<g transform="rotate(45)">${wood(330,-42,520,84,'#8a5a38',false,10)}</g>`}<circle r="345" fill="#fdfbf2" stroke="${K}" stroke-width="58"/><circle r="345" fill="none" stroke="#c9a24a" stroke-width="40"/>`+germ(-120,-90,1.5,GC[0])+germ(130,-130,1.1,GC[1])+germ(90,110,1.6,GC[2])+germ(-140,150,1.1,GC[3])+L('M-270-130Q-210-240-100-280',18,'#fff',.9)+'</g>';out.c1_why=o+vig(.3)}
// 18 playground
{let o=sky('h18','#ffcf8a','#ffe3b0','#fff0cf')+sun(1660,190,100,B.face.happy)+cloud(420,150,1.2,'#fff',.9)+P('M-10 700Q500 640 1000 690T1930 670V1090H-10z','#f7f1e2',6)+P('M-10 860Q700 800 1930 850V1090H-10z','#fffdf6',5);
 o+=L('M250 860L340 420M480 860L390 420M850 860L760 420M1080 860L990 420M330 424H1000',30)+L('M250 860L340 420M480 860L390 420M850 860L760 420M1080 860L990 420M330 424H1000',17,'#d1493f');
 const sw=(x,a,c)=>{const q=a*Math.PI/180,S=u=>[x+u*Math.cos(q)-272*Math.sin(q),424+u*Math.sin(q)+272*Math.cos(q)],[p,w]=[S(-52),S(52)];return L(`M${x-46} 424L${p}M${x+46} 424L${w}`,6)+`<g transform="translate(${x},424) rotate(${a})">${wood(-66,264,132,20,'#a8723f')}${germ(0,206,.95,c)}</g>`};o+=sw(530,22,GC[0])+sw(810,-26,GC[1]);
 o+=L('M1270 870V480M1370 870V480M1270 560H1370M1270 640H1370M1270 720H1370M1270 800H1370',26)+L('M1270 870V480M1370 870V480M1270 560H1370M1270 640H1370M1270 720H1370M1270 800H1370',14,'#e0b84a')+P('M1350 480H1440Q1560 800 1800 850V890Q1500 870 1370 520z','#4f8fc8',7)+germ(1320,410,1,GC[2])+germ(1580,700,1,GC[4]);
 o+=germ(170,930,1.15,GC[3])+germ(680,960,1,GC[4])+germ(1110,950,1.1,GC[0])+germ(1760,980,1.05,GC[1]);out.c1_play=o+vig(.2)}
// 19 the danger zone
{let o=burst('#f5e6c8','#f9eed8',620,560);const Y=v=>930-(v-20)*5.2;
 o+=rect(520,120,200,860,'#fff',9,100)+`<circle cx="620" cy="930" r="128" fill="#fff" stroke="${K}" stroke-width="9"/>`+`<rect x="588" y="${Y(140)}" width="64" height="${Y(40)-Y(140)}" fill="#f0752e"/><rect x="588" y="${Y(40)}" width="64" height="120" fill="#5fb0e0"/><circle cx="620" cy="930" r="96" fill="#5fb0e0"/>`+rect(588,160,64,Y(20)-170,'none',0);
 for(const v of [40,60,80,100,120,140])o+=L(`M660 ${Y(v)}h40`,8);o+=L(`M740 ${Y(140)}H850M740 ${Y(40)}H850`,8);
 o+=T(1030,Y(140)+34,'140°F',96)+T(1000,Y(40)+34,'40°F',96)+P(`M780 ${Y(140)+20}Q830 ${Y(140)+20} 830 ${Y(90)-30}Q830 ${Y(90)} 866 ${Y(90)}Q830 ${Y(90)} 830 ${Y(90)+30}Q830 ${Y(40)-20} 780 ${Y(40)-20}`,'none',9);
 o+=germ(1030,Y(90)-30,1,GC[0])+germ(1210,Y(90)+40,1.15,GC[1])+germ(1390,Y(90)-50,1.05,GC[2])+germ(1570,Y(90)+30,1.2,GC[4])+germ(1740,Y(90)-40,.95,GC[3]);out.c1_zone=o+vig(.2)}
// 20 doubling, three states
{const mk=n=>{let o=burst('#cfe6e0','#dcefe9',960,520);const s=[[300,[[0,0]]],[840,[[-85,0],[85,0]]],[1480,[[-100,-100],[100,-100],[-100,100],[100,100]]]];
 s.slice(0,n).forEach(([x,g],i)=>{const r=[170,240,290][i];o+=`<circle cx="${x}" cy="480" r="${r}" fill="#fffdf6" stroke="${K}" stroke-width="9"/>`+g.map(([a,b])=>germ(x+a,480+b,1.05,GC[0])).join('')+T(x,900,['NOW','20 MIN','40 MIN'][i],96,i?'#ffd23f':'#fff')});
 for(let i=1;i<n;i++){const x=[0,535,1135][i];o+=P(`M${x-44} 455H${x}V425L${x+48} 480 ${x} 535V505H${x-44}z`,'#d1493f',7)}return o+vig(.2)};out.c1_dbl1=mk(1);out.c1_dbl2=mk(2);out.c1_dbl3=mk(3)}
// 21 the town in the milk
{let o=planks(-10,-10,1940,1100,9,'#a8764a',true)+tint('#8a7ab0',.3);o+=L('M1520 330Q1860 300 1820 600T1500 850',120)+L('M1520 330Q1860 300 1820 600T1500 850',88,'#b97f52')+P('M330 1100Q170 760 260 420Q300 200 400 60H1520Q1620 200 1660 420Q1750 760 1590 1100z','#c98f5f',10)+P('M400 1100Q270 760 340 440Q380 260 450 150H1470Q1540 260 1580 440Q1650 760 1520 1100z','#fbfaf2',8)+L('M440 190q60-26 130 0t130 0t130 0t130 0t130 0t130 0t130 0t110 0',9,'#d7d3bf');
 const h=(x,y,w,t,c,r)=>rect(x,y-t,w,t,c,6)+P(`M${x-16} ${y-t}L${x+w/2} ${y-t-70} ${x+w+16} ${y-t}z`,r,6)+rect(x+w*.38,y-64,w*.24,64,'#7a4f31',5)+rect(x+w*.12,y-t+18,w*.24,34,'#ffe14a',4)+rect(x+w*.64,y-t+18,w*.24,34,'#ffe14a',4);
 o+=h(480,620,150,140,'#e58a7a','#8a3f4a')+h(660,620,130,190,'#7fc4c8','#3f6a72')+h(1110,620,160,150,'#f0c26a','#a8632f')+h(1300,620,140,200,'#a9c47a','#5f7a3a')+h(840,620,220,210,'#f4efe2','#4f5f8f')+`<text x="950" y="506" font-size="44" font-weight="900" text-anchor="middle" fill="${K}">SCHOOL</text>`;
 o+=P('M370 620H1555Q1600 700 1590 800H345Q350 700 370 620z','#e6dfc8',6)+L('M400 712H1560',8,'#fff').replace('/>',' stroke-dasharray="50 40"/>');
 o+=germ(500,740,1,GC[0])+germ(740,700,.8,GC[1])+germ(980,760,1.05,GC[2])+germ(1230,700,.8,GC[3])+germ(1450,750,1,GC[4])+germ(620,920,1.15,GC[3])+germ(880,960,.9,GC[0])+germ(1130,930,1.2,GC[1])+germ(1400,950,1,GC[2])+germ(620,330,.7,GC[4])+germ(1290,310,.75,GC[0]);
 o+=sign(960,262,'MILK TOWN','GROWING FAST').replace('font-size="64"','font-size="54"').replace('font-size="56"','font-size="42"').replace(/<rect x="-12"[^]*?(?=<rect x="-190")/,'');out.c1_town=o+vig(.3)}
// 22 Bill has no idea
out.c1_noidea=wall()+window_(1330,140,400,320)+bill(900,490,1.5,{face:'calm',pose:'shrug'}).replace('<g transform="translate(0,-84)">','<g transform="translate(0,-84) rotate(-7)">')+table(840)+jug(1330,850,1.15)+germ(1290,580,.42,GC[0])+germ(1352,586,.38,GC[1])+germ(1320,530,.34,GC[2])+T(560,360,'?',170,'#ffd23f')+T(1180,250,'?',120)+glow('ni',1500,260,900,'#ffe2a0',.35)+vig(.3);
// 23 grandmother's lesson
{let o='';for(let i=0;i<9;i++)o+=wood(-10,i*90-10,1940,90,vary('#b98556',.08),false,5);o+=floor(780,'#9a6a44')+window_(1380,160,360,290)+stones(60,120,360,670,54,'#9a9290')+rect(60,120,360,670,'none',6)+P('M140 790V600Q140 520 240 520T340 600V790z','#231a22',6)+P('M240 786C170 782 176 720 212 690C214 716 230 714 236 690C240 660 250 650 262 640C262 680 300 690 300 730C300 770 280 786 240 786z','#ff8a2b',5)+wood(36,470,410,38,'#7a4f31');
 o+=who('grandma',830,520,1.22,{face:'happy',pose:'point'})+G(1290,730,.68,`<ellipse cy="392" rx="100" ry="15" fill="#000" opacity=".25"/>`+B.bill({face:'wow',pose:'stand'}),-1)+wood(1000,820,190,30,'#8f5c36',false,6)+wood(1020,850,26,140,'#8f5c36',true)+wood(1144,850,26,140,'#8f5c36',true)+jug(1095,820,.7);
 out.c1_grandma=o+`<rect width="1920" height="1080" fill="#e8b878" opacity=".38" style="mix-blend-mode:multiply"/>`+glow('gm',240,700,800,'#ffb65c',.5)+`<radialGradient id="mem" cx=".5" cy=".5" r=".62"><stop offset=".72" stop-color="#fff7e6" stop-opacity="0"/><stop offset="1" stop-color="#fff7e6" stop-opacity=".95"/></radialGradient><rect width="1920" height="1080" fill="url(#mem)"/>`}
// 24 the sampler
{let o='';for(let i=0;i<9;i++)o+=wood(-10,i*124-10,1940,124,vary('#a97446',.08),false,5);o+=`<rect x="384" y="184" width="1190" height="760" fill="#000" opacity=".25"/>`+wood(360,150,1200,56,'#7a4f31',false,7)+wood(360,864,1200,56,'#7a4f31',false,7)+wood(360,150,56,770,'#7a4f31',true,7)+wood(1504,150,56,770,'#7a4f31',true,7)+rect(416,206,1088,658,'#f7eeda',6);
 for(let i=0;i<32;i++)o+=L(`M${437+i*33.2} 236l14 14m0-14l-14 14M${437+i*33.2} 820l14 14m0-14l-14 14`,5,'#b4352b');const fl=(x,y,c)=>G(x,y,2.6,[0,72,144,216,288].map(a=>`<ellipse cy="-10" rx="7" ry="10" transform="rotate(${a})" fill="${c}" stroke="${K}" stroke-width="2"/>`).join('')+`<circle r="6" fill="#ffd24d" stroke="${K}" stroke-width="2"/>`);
 o+=`<g font-weight="900" text-anchor="middle" fill="#2f5d86"><text x="960" y="470" font-size="170">COOL FOOD</text><text x="960" y="660" font-size="190" fill="#b4352b">LASTS</text></g>`+fl(560,610,'#e58ac0')+fl(1360,610,'#e58ac0')+fl(560,750,'#7fb0d8')+fl(1360,750,'#7fb0d8')+L('M640 740Q960 800 1280 740',8,'#5f9a4c');out.c1_sampler=o+glow('sm',960,420,900,'#ffe2a0',.3)+vig(.4)}
// 25 the race
{let o=sky('h25','#ff9a3d','#ffc86a','#ffe9b0')+P('M-10 620Q500 540 1000 600T1930 580V1090H-10z','#dcb95a',5)+P('M-10 790H1930V1090H-10z','#c99a55',6)+L('M-10 860H1930M-10 1000H1930',8,'#f6e3b4',.8).replace('/>',' stroke-dasharray="90 60"/>');
 o+=G(470,440,1,L('M-60 190Q-120 330-200 380M60 190Q110 330 60 470L120 480',26)+L('M200 40Q330 60 380-30',26)+L('M-200 40Q-320 90-330 180',26))+sun(470,440,210,B.face.angry.replace(/<circle r="88.5"[^>]*>/,''))+`<circle cx="850" cy="410" r="26" fill="${K}"/><circle cx="140" cy="620" r="26" fill="${K}"/>`;
 o+=`<g transform="translate(1370,560) rotate(8) scale(1.25)">${B.bill({face:'scared',pose:'run'})}</g><ellipse cx="1350" cy="1036" rx="170" ry="18" fill="#000" opacity=".25"/>`+`<g transform="rotate(14 1500 640)">${jug(1530,720,.8)}</g>`;
 for(const [x,y] of [[1560,440],[1630,500],[1490,420]])o+=G(x,y,.9,P('M0-30Q-22 4 0 20Q22 4 0-30z','#fdfdfb',5));for(const [x,y,w] of [[900,600,190],[860,740,240],[930,880,170]])o+=L(`M${x} ${y}h${w}`,14,'#fff',.85);
 for(const [x,y,r] of [[1120,1010,34],[1060,1030,24],[1170,1036,22]])o+=`<circle cx="${x}" cy="${y}" r="${r}" fill="#f0d9a8" stroke="${K}" stroke-width="5"/>`;out.c1_race=o+vig(.25)}
// 26 the stream in the backyard
{let o=sky('h26','#4fa3e0','#bfe6f5','#eaf6d8')+cloud(420,150,1.2)+cloud(1400,120,1)+P('M-10 560Q400 420 900 530T1930 480V1090H-10z','#a5cf7c',5);for(let i=0;i<9;i++)o+=tree(700+i*150,600+R(-10,10),.55,vary('#5f9f52',.12));o+=P('M-10 660Q700 580 1930 640V1090H-10z','#8fc766',6);
 o+=G(1560,690,.62,planks(-250,-250,500,250,7,'#b98556')+P('M-300-240L-210-420H210L300-240z','#7a4a3a',7)+rect(-50,-180,100,180,'#7a4f31',6)+rect(-200,-180,100,90,'#ffe3a0',6)+rect(100,-180,100,90,'#ffe3a0',6));
 o+=`<linearGradient id="st" x2=".4" y2="1"><stop stop-color="#9fe0f0"/><stop offset="1" stop-color="#3a97c4"/></linearGradient>`+P('M800 660Q960 700 860 760T900 880T560 1090H1420Q1180 960 1120 860T1040 740T880 650z','url(#st)',7)+L('M880 690q60 20 60 50M940 790q-10 40 30 70M900 940q60-20 120 0t120 0M830 1030q60-20 130 0t140 0',8,'#eafaff');
 for(const [x,y,k] of [[820,800,.8],[1150,830,.9],[700,960,1.2],[1290,960,1.2],[1000,900,.6]])o+=G(x,y,k,P('M-70 10Q-76-44-20-52T64-26Q84 0 70 14z','#9a9aa4',6)+L('M-40-26q20-14 46-10',5,'#fff',.6));
 for(let i=0;i<60;i++){const x=R(0,1920);if(x<600||x>1380)o+=tuft(x,R(760,1075),rnd()<.5?'#5f9440':'#c4e39a',1.1)}o+=bill(470,560,1.22,{face:'happy',pose:'point'})+bush(1790,1060,1.5,'#5f9f52');out.c1_stream=o+vig(.2)}
module.exports=out;
