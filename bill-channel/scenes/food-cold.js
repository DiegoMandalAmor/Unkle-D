const Z=require('./lib.js');const {B,K,R,mix,vary,P,L,rect,wood,planks,floor,stones,ice,glow,tint,vig,lantern,bill,pine,svg}=Z;
B.poses.saw=['M0 40Q-40 70 20 104',20,104,'M0 40Q52 54 66 84',66,84];B.poses.lift=['M0 40Q-60 74-62 150',-62,150,'M0 40Q60 40 88-30',88,-30];
const out={};
// 1 frozen lake, cutting ice
{let o=`<linearGradient id="a" x2="0" y2="1"><stop stop-color="#7f9cc4"/><stop offset=".55" stop-color="#f4d3bb"/></linearGradient><rect width="1920" height="1080" fill="url(#a)"/><circle cx="1420" cy="330" r="58" fill="#fff3d2"/>`;
 for(const [x,y,k] of [[240,150,1.2],[900,110,.9],[1600,170,1.1]])o+=`<g transform="translate(${x},${y}) scale(${k})" fill="#fff" opacity=".55"><ellipse rx="130" ry="22"/><ellipse cx="-30" cy="-18" rx="60" ry="26"/><ellipse cx="40" cy="-14" rx="70" ry="24"/></g>`;
 o+=P('M-10 430L180 250 320 350 520 190 760 390 960 260 1170 400 1390 230 1620 380 1800 270 1930 380V560H-10z','#8d9cc2',4);
 for(const [x,y,w] of [[520,190,90],[180,250,70],[960,260,64],[1390,230,84],[1800,270,66]])o+=P(`M${x} ${y}l${-w} ${w*.78}l${w*.5} ${-w*.1}l${w*.34} ${w*.36}l${w*.4} ${-w*.42}l${w*.62} ${w*.22}z`,'#f5f8ff',3);
 for(let i=0;i<22;i++)o+=pine(i*92-10+R(-14,14),520+R(-8,8),R(.5,.66),mix('#4b6f72','#8d9cc2',.4),true);
 for(const [x,k] of [[60,1.15],[230,.85],[1710,.95],[1865,1.2]])o+=pine(x,590,k,'#3e6a5c');
 o+=P('M-10 540Q300 500 620 545T1300 535T1930 530V640H-10z','#f4f8ff',4);
 o+=`<linearGradient id="l" x2="0" y2="1"><stop stop-color="#cfe2f2"/><stop offset="1" stop-color="#a5c6e0"/></linearGradient>`+P('M-10 620Q400 580 960 606T1930 600V1090H-10z','url(#l)',4);
 for(let i=0;i<26;i++){const x=R(0,1900),y=R(640,1060);o+=L(`M${x} ${y}h${R(40,190)}`,R(3,7),'#fff',.6)}
 for(let i=0;i<9;i++){let x=R(60,1800),y=R(690,1040),d=`M${x} ${y}`;for(let k=0;k<4;k++)d+=`l${R(14,44)} ${R(-16,16)}`;o+=L(d,2.5,'#6f9cbd',.7)}
 // open water channel
 o+=P('M820 760L1560 742 1700 900 760 926z','#2d5f86',5)+P('M820 760L1560 742 1566 762 812 782z','#dff1fb',4);
 for(const [x,y,w] of [[900,830,120],[1180,810,90],[1400,860,140],[1050,880,110]])o+=L(`M${x} ${y}q${w/4} -9 ${w/2} 0t${w/2} 0`,4,'#7fb4d4',.9);
 o+=ice(1080,800,190,64,40)+ice(1360,784,150,58,36);
 // sled
 o+=`<g transform="translate(150,0)">${ice(60,770,150,92,40)+ice(216,770,150,92,40)+ice(140,672,150,92,40)}${wood(20,866,420,26,'#9a6640')}${P('M10 940Q-40 936-36 896Q-24 916 20 916H440V940z','#7c4f33')}${wood(70,890,22,30,'#8a5a38',true)}${wood(360,890,22,30,'#8a5a38',true)}</g>`;
 o+=P('M-10 980Q260 930 620 990T1300 1010T1930 960V1090H-10z','#f6f9ff',4)+L('M120 1030q90 -24 190 -6M1400 1040q120 -26 260 -14',5,'#c3d3ea');
 // saw behind hands
 o+=`<g transform="translate(700,612) scale(.98)"><g transform="translate(44,94) rotate(-16)">${P('M-10 20L12 20 30 250-4 236z','#c8d2dc',4)}${Array.from({length:9},(_,i)=>L(`M${12+i*2} ${40+i*23}l12 8l-9 8`,3.5)).join('')}${wood(-42,0,86,20,'#a06a3d')}</g></g>`;
 o+=bill(700,612,.98,{face:'cold',pose:'saw'});
 for(let i=0;i<70;i++)o+=`<circle cx="${R(0,1920)}" cy="${R(0,1080)}" r="${R(2,6)}" fill="#fff" opacity="${R(.5,.95)}"/>`;
 out.lake=o+vig(.28)}
// 2 ice house
{let o=planks(-10,-10,1940,780,15,'#9a6a43',true);
 o+=`<g>${[250,1610].map(x=>wood(x,-10,56,790,'#7a4f31',true)).join('')}${wood(-10,120,1940,50,'#7a4f31')}${[0,420,860,1300,1740].map(x=>wood(x,-10,70,130,'#6d452b',true)).join('')}</g>`+floor(760,'#8a5c3b');
 // open door with snow outside
 o+=rect(1330,250,230,520,'#cfe2f4')+P('M1330 620Q1440 590 1560 626V770H1330z','#f7faff',4)+pine(1400,622,.62,'#4a7366')+pine(1510,630,.8,'#3e6a5c')+wood(1306,230,278,28,'#6d452b')+wood(1306,250,26,522,'#6d452b',true)+wood(1558,250,26,522,'#6d452b',true);
 o+=`<path d="M1340 772H1556L1760 1080H1180z" fill="#dff0ff" opacity=".35"/>`;
 // ice stack with straw
 const straw=(x,y,w,n)=>{let q=P(`M${x} ${y}Q${x+w*.25} ${y-26} ${x+w*.5} ${y-16}T${x+w} ${y}Q${x+w*.9} ${y+16} ${x+w*.5} ${y+12}T${x} ${y}z`,'#e0b650',4);for(let i=0;i<n;i++){const a=x+R(8,w-8);q+=L(`M${a} ${y+R(-14,8)}l${R(-22,22)} ${R(-16,14)}`,3,i%3?'#b98a2e':'#f6dc8c')}return q};
 for(let r=0;r<4;r++){const n=5-(r>2?2:r>1?1:0),x0=70+r*12+(r>1?40:0);for(let i=0;i<n;i++)o+=ice(x0+i*154,842-r*112,150,92,44);o+=straw(x0+14,832-r*112,n*154+8,46)}
 o+=straw(20,960,900,90);
 o+=lantern(960,176,1.25)+L('M960 128V132',6);
 out.icehouse=o+tint('#8f86b5',.42)+glow('g2',960,250,760,'#ffb65c',.62)+glow('g3',1445,500,420,'#cfe6ff',.3)+vig(.55)+`<g style="filter:brightness(.95) sepia(.12)">${bill(1140,560,1.02,{face:'happy',pose:'present'}).replace('scale(1.02)','scale(-1.02,1.02)')}</g>`}
// 3 root cellar
{let o=stones(-10,90,1940,700,66,'#9a8f86')+floor(770,'#7d5638');
 o+=planks(-10,-10,1940,106,4,'#6b4630');for(let i=0;i<6;i++)o+=wood(40+i*350,-10,84,150,'#7a5034',true);o+=wood(-10,92,1940,52,'#875a3a');
 // stairs + hatch
 o+=rect(820,180,300,600,'#2b2230');for(let i=0;i<8;i++)o+=wood(838+i*9,742-i*58,264-i*18,30,mix('#a87549','#4a3350',i*.07))+rect(838+i*9,772-i*58,264-i*18,26,mix('#4d3326','#2b2230',i*.08),3);
 o+=P('M900 180h140l-16 92h-108z','#bcd6ee',4)+wood(796,160,26,620,'#6d452b',true)+wood(1118,160,26,620,'#6d452b',true)+wood(796,152,348,30,'#6d452b');
 // shelves with jars
 const jar=(x,y,c,t)=>P(`M${x} ${y}V${y-62}Q${x} ${y-76} ${x+10} ${y-78}H${x+44}Q${x+54} ${y-76} ${x+54} ${y-62}V${y}z`,c,4)+rect(x+6,y-92,42,16,t,4)+rect(x+8,y-48,38,24,'#fff3d8',3)+L(`M${x+9} ${y-58}v40`,5,'#fff',.45);
 const C=['#c8483c','#e29a35','#6d9a4b','#8a3f63','#e0b84a'];
 for(let r=0;r<3;r++){const y=350+r*160;for(let i=0;i<7;i++)o+=jar(1262+i*82,y,C[(i+r*2)%5],r%2?'#c9ccd4':'#d8b36a');o+=wood(1230,y,620,26,'#97653f')}
 for(const x of [1224,1836])o+=wood(x,220,26,600,'#7a5034',true);
 // hanging herbs, garlic
 for(const x of [240,420,600]){o+=L(`M${x} 140v60`,5,'#c9a46a');for(let i=-3;i<4;i++)o+=`<g transform="rotate(${i*9} ${x} 196)">${P(`M${x} 196q-17 50 0 ${110-Math.abs(i)*8}q17 -50 0 ${-110+Math.abs(i)*8}z`,i%2?'#6f8f4e':'#86a85d',3)}</g>`}
 // crates
 const crate=(x,y,w,f)=>wood(x,y-20,w,24,'#70472c')+f+wood(x,y,w,44,'#a8723f')+wood(x,y+46,w,44,'#9c6838')+wood(x,y+92,w,44,'#a8723f')+wood(x-6,y-12,24,154,'#855631',true)+wood(x+w-18,y-12,24,154,'#855631',true);
 let pot='';for(let i=0;i<22;i++){const x=90+(i%11)*25+R(-6,6),y=640-(i<11?24:0)+R(-5,5);pot+=`<g transform="rotate(${R(-25,25)} ${x} ${y})"><ellipse cx="${x}" cy="${y}" rx="26" ry="19" fill="${vary('#c99a5b',.15)}" stroke="${K}" stroke-width="4"/><circle cx="${x-7}" cy="${y-3}" r="2" fill="${K}" opacity=".5"/><circle cx="${x+8}" cy="${y+4}" r="2" fill="${K}" opacity=".5"/></g>`}
 let car='';for(let i=0;i<9;i++){const x=440+i*32;car+=P(`M${x+10} 612q-18 -34 -26 -38M${x+10} 612q0 -38 2 -48M${x+10} 612q18 -30 28 -36`,'none',0)+L(`M${x+10} 616q-16 -34 -24 -38M${x+10} 616q0 -38 2 -50M${x+10} 616q16 -30 26 -36`,7,'#5f9a4c')+P(`M${x-6} 616q16 -14 32 0l-12 70h-8z`,vary('#ef8a33',.1),4)}
 o+=crate(70,660,300,pot)+crate(430,660,310,car);
 // barrel
 o+=`<g transform="translate(1700,0)">${P('M-78 730Q-106 840-78 950H78Q106 840 78 730z','#a06a3d')}${[-46,-16,16,46].map(x=>L(`M${x} 734Q${x*1.35} 840 ${x} 946`,3,K,.6)).join('')}${P('M-92 774Q0 794 92 774V800Q0 820-92 800z','#6d7482',4)}${P('M-92 884Q0 904 92 884V910Q0 930-92 910z','#6d7482',4)}<ellipse cy="730" rx="78" ry="20" fill="#c38b56" stroke="${K}" stroke-width="5"/>${[[-34,718],[2,712],[36,720],[-12,728],[20,730]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="21" fill="${vary('#c8402f',.1)}" stroke="${K}" stroke-width="4"/>`+L(`M${x-9} ${y-9}q4 -6 10 -6`,4,'#fff',.6)).join('')}</g>`;
 out.cellar=o+tint('#6b5f93',.58)+glow('g4',1182,620,700,'#ffad4d',.78)+glow('g5',970,230,260,'#bfe0ff',.28)+vig(.6)+`<g style="filter:brightness(.93) sepia(.16)">${bill(1090,580,1.04,{face:'calm',pose:'lift'})}</g>`+lantern(1182,574,.95)+glow('g6',1182,630,190,'#ffc768',.45)}
// 4 icebox diagram
{let o=`<rect width="1920" height="1080" fill="#fbf3e2"/>`;for(let i=0;i<260;i++)o+=`<circle cx="${R(0,1920)}" cy="${R(0,1080)}" r="${R(1,2.6)}" fill="#d9c7a3" opacity=".5"/>`;
 o+='<g transform="translate(170,-28) scale(.84)">'+`<ellipse cx="820" cy="1004" rx="430" ry="26" fill="#000" opacity=".16"/>`;
 o+=wood(470,150,700,800,'#b0773f',true,7);for(let i=0;i<7;i++)o+=wood(470+i*100,150,100,800,vary('#b0773f',.08),true,0);o+=rect(470,150,700,800,'none',8)+wood(440,118,760,44,'#8f5c30')+wood(500,944,60,56,'#8f5c30',true)+wood(1080,944,60,56,'#8f5c30',true);
 const ins=(x,y,w,h)=>{let q=rect(x,y,w,h,'#e5c56c',4);for(let i=0;i<w*h/900;i++){const a=x+R(8,w-14),b=y+R(6,h-8);q+=L(`M${a} ${b}l${R(-9,9)} ${R(-6,6)}`,3,i%2?'#b58e35':'#f7e3a1')}return q};
 o+=ins(510,190,620,720)+rect(556,236,528,210,'#dceef8')+rect(556,476,528,390,'#eef6fb')+wood(556,446,528,30,'#8d98a6')+[610,690,770,850,930,1010].map(x=>rect(x,450,26,22,'#3b4252',3)).join('');
 o+=ice(650,300,290,140,50)+L('M700 440v6M820 440v6',6,'#6fb0d6');
 o+=wood(556,664,528,18,'#8d98a6');
 // food
 o+=P('M610 664V560Q610 548 622 540V520H662V540Q674 548 674 560V664z','#fff')+rect(618,506,48,16,'#c8483c',4)+L('M618 590h48',4,'#bcd',1);
 o+=P('M730 664Q720 590 800 588T872 664z','#f2c64e')+[[766,626],[806,612],[832,644]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="9" fill="#d9a22c" stroke="${K}" stroke-width="3"/>`).join('');
 o+=P('M930 664Q900 612 950 590T1046 610T1040 664z','#d98078')+P('M960 640q-14 -24 16 -30t44 10t-10 26z','#f3b7ac',4)+`<circle cx="990" cy="628" r="9" fill="#fff" stroke="${K}" stroke-width="3"/>`;
 for(let i=0;i<5;i++)o+=`<ellipse cx="${630+i*44}" cy="842" rx="21" ry="25" fill="${i%2?'#fff4e2':'#e8c6a0'}" stroke="${K}" stroke-width="4"/>`;
 o+=P('M890 866Q880 790 930 780T1030 790T1036 866z','#7fae55')+L('M960 790v70M930 800q10 30 4 60M996 796q-8 30 4 62',4,'#4f7d35');
 const ar=(d,hx,hy,a)=>L(d,20,K)+L(d,12,'#4f9fd6')+`<g transform="translate(${hx},${hy}) rotate(${a})">${P('M-24 -4L0 30 24 -4z','#4f9fd6',4)}</g>`;
 o+=ar('M586 490V600',586,604,0)+ar('M1056 490V536',1056,540,0)+ar('M586 700V776',586,780,0)+ar('M1056 700V730',1056,734,0);
 const lab=(x,y,t,d,c='#1d1a22')=>L(d,5)+`<circle cx="${d.split('L').pop().split(' ')[0]}" cy="${d.split('L').pop().split(' ')[1]}" r="10" fill="${K}"/><text x="${x}" y="${y}" font-size="52" fill="${c}">${t}</text>`;
 o+=lab(1290,290,'ICE ON TOP','M1276 272L980 350')+lab(1290,560,'COLD AIR SINKS','M1276 542L1074 520','#2f7fb8')+lab(70,390,'SAWDUST','M356 372L530 380')+`<text x="70" y="446" font-size="38" fill="#7b6a55">keeps heat out</text>`;
 o+=`<g transform="translate(1520,1010) scale(1.5)">${L('M0 0V200',11)}${`<path d="M0 40Q-70 50-118 -10" fill="none" stroke="${K}" stroke-width="11" stroke-linecap="round"/><circle cx="-118" cy="-10" r="15" fill="${K}"/>`}<path d="M-46 2L46 2 4 62z" fill="#d1493f" stroke="${K}" stroke-width="7" stroke-linejoin="round"/><g transform="translate(0,-84)">${B.head('happy')}</g></g>`;
 out.icebox=o+'</g>'}
module.exports=out;
