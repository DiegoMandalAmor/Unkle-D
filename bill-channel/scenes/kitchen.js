const Z=require('./lib.js');const {B,K,R,rnd,mix,vary,P,L,rect,wood,planks,floor,ice,glow,tint,vig,bill}=Z;
const {G,sky,cloud,tuft,tree,bush}=require('./old-west.js').helpers;
const out={};
const milk=(x,y,k,c='#fdfdfb')=>G(x,y,k,P('M-44 0V-120Q-44-150-22-166V-206H22V-166Q44-150 44-120V0z','#dcebf0')+P('M-38-6V-116Q-36-136-20-150H20Q36-136 38-116V-6z',c,0)+P('M-44 0V-120Q-44-150-22-166V-206H22V-166Q44-150 44-120V0z','none')+rect(-27,-224,54,24,'#c8483c')+L('M-28-112V-24',7,'#fff',.8));
const cheese=(x,y,k)=>G(x,y,k,P('M-90 0V-54L70-96Q96-70 96-54V0z','#f2c64e')+P('M-90-54L70-96Q96-76 96-54z','#ffe08a')+[[-50,-24,11],[6,-30,14],[56,-18,9],[-14,-10,7]].map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}" fill="#d9a22c" stroke="${K}" stroke-width="3.5"/>`).join(''));
const meat=(x,y,k)=>G(x,y,k,P('M-96-6Q-120-76-50-92T80-76Q116-40 92-4Q0 10-96-6z','#cf6a63')+P('M-60-30Q-76-66-28-72T50-60Q70-36 50-22Q0-14-60-30z','#eda79d',4)+`<ellipse cx="-4" cy="-46" rx="19" ry="13" fill="#fff8ea" stroke="${K}" stroke-width="4"/>`);
const eggs=(x,y,k)=>G(x,y,k,[-60,-20,20,60].map((a,i)=>`<ellipse cx="${a}" cy="-32" rx="23" ry="30" fill="${i%2?'#fff4e2':'#e2b78c'}" stroke="${K}" stroke-width="5"/>`).join('')+P('M-96-34H96L76 0H-76z','#b98a4a')+L('M-84-20H84M-60-32L-50-2M-20-32L-16-2M20-32L16-2M60-32L50-2',3,'#7a5630'));
const wall=()=>{let o='';for(let i=0;i<16;i++)o+=wood(i*124-20,-10,124,800,vary('#d8c29a',.07),true,4);return o+wood(-10,560,1940,26,'#a9774a')+floor(780,'#9a6a44')};
const window_=(x,y,w,h)=>{let o=rect(x-20,y-20,w+40,h+40,'#8f5c36',6)+`<svg x="${x}" y="${y}" width="${w}" height="${h}" viewBox="0 0 400 320" preserveAspectRatio="xMidYMid slice"><rect width="400" height="320" fill="#9ed6f2"/><circle cx="300" cy="76" r="60" fill="#fff3b8" opacity=".5"/><circle cx="300" cy="76" r="38" fill="#ffe27a" stroke="${K}" stroke-width="4"/>${cloud(110,90,.5)}${P('M-10 230Q120 160 240 214T410 190V330H-10z','#8fbf62',4)}${tree(80,262,.5,'#4f8f4a')}</svg>`;return o+rect(x,y,w,h,'none',5)+wood(x+w/2-7,y,14,h,'#8f5c36',true)+wood(x,y+h/2-7,w,14,'#8f5c36')+wood(x-34,y+h+18,w+68,24,'#a9774a')+P(`M${x-34} ${y-44}H${x+w+34}V${y-6}Q${x+w/2} ${y+22} ${x-34} ${y-6}z`,'#4f8296')+P(`M${x-34} ${y-24}Q${x+66} ${y+h*.4} ${x+4} ${y+h*.9}L${x-30} ${y+h*.94}z`,'#5f96aa')+P(`M${x+w+34} ${y-24}Q${x+w-66} ${y+h*.4} ${x+w-4} ${y+h*.9}L${x+w+30} ${y+h*.94}z`,'#5f96aa')};
const table=(y)=>wood(150,y+40,54,420,'#8f5c36',true,6)+wood(1716,y+40,54,420,'#8f5c36',true,6)+wood(110,y+36,1700,52,'#a06a40',false,6)+wood(70,y,1780,44,'#c08a55',false,6);
const shelf=()=>wood(1330,300,420,24,'#a9774a')+[1370,1470,1570].map((x,i)=>rect(x,232,64,68,['#c8d6dc','#e0b84a','#8fae72'][i],5,10)+rect(x+6,216,52,20,'#a9774a',4)).join('')+P('M1664 300V252H1726V300zM1726 262q24 8 0 28','#c8483c')+[1390,1480,1580].map((x,i)=>L(`M${x} 324v26`,5)+`<circle cx="${x}" cy="${390}" r="${40-i*4}" fill="#77808c" stroke="${K}" stroke-width="5"/>`+L(`M${x-14} 374q8-10 20-10`,5,'#fff',.4)).join('');
// 1 the question
out.kitchen=wall()+window_(200,150,400,320)+shelf()+bill(960,520,1.25,{face:'confused',pose:'hips'})+table(800)+milk(330,806,1.05)+cheese(560,806,1.05)+meat(1390,806,1.05)+eggs(1640,806,1)+glow('k1',480,260,900,'#ffe2a0',.35)+vig(.28);
// 2 milk goes bad
{const fly=(x,y,k,a)=>`<g transform="translate(${x},${y}) scale(${k}) rotate(${a})"><ellipse cx="-9" cy="-13" rx="9" ry="17" transform="rotate(-32 -9 -13)" fill="#e6f1f5" stroke="${K}" stroke-width="3.5"/><ellipse cx="9" cy="-13" rx="9" ry="17" transform="rotate(32 9 -13)" fill="#e6f1f5" stroke="${K}" stroke-width="3.5"/><ellipse rx="11" ry="15" fill="#33303c" stroke="${K}" stroke-width="3"/><circle cx="-5" cy="11" r="5" fill="#c8483c"/><circle cx="5" cy="11" r="5" fill="#c8483c"/></g>`;
 let o=wall()+G(-60,-60,1.3,window_(120,110,400,320))+bill(1420,500,1.75,{face:'scared',pose:'stand'})+`<g transform="translate(0,-40)">${wood(-20,850,1960,300,'#c08a55',false,6)}${wood(-20,850,1960,40,'#d09a63',false,6)}</g>`;
 o+=P('M560 900Q470 880 430 912T330 930Q300 968 420 972T700 968Q820 960 770 920T560 900z','#cfd78c',5)+milk(640,930,2.5,'#d5dc92');
 for(const [x,y,r] of [[590,700,20],[650,640,26],[690,740,18],[610,800,24],[680,830,16]])o+=`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r*.75}" fill="#a9b765" stroke="${K}" stroke-width="4"/>`;
 for(const [x,h] of [[560,0],[640,-26],[720,0]])o+=L(`M${x} ${340+h}q-34-34 0-70t0-70`,17)+L(`M${x} ${340+h}q-34-34 0-70t0-70`,9,'#9cb54a');
 o+=fly(440,520,1.7,-24)+fly(850,430,1.9,30)+fly(880,720,1.5,-12)+fly(470,300,1.3,16)+L('M470 560q40 60 10 90M830 480q-60 20-60 70M860 750q-40 30-70 10',4,K,.5).replace('/>',' stroke-dasharray="3 14"/>');
 out.spoiled=o+tint('#ffcf8a',.3)+glow('k2',340,200,1100,'#ffb24d',.45)+vig(.35)}
// 3 sawing close-up
{let o=`<linearGradient id="i3" x2=".3" y2="1"><stop stop-color="#e6f5fc"/><stop offset="1" stop-color="#9ccae4"/></linearGradient><rect width="1920" height="1080" fill="url(#i3)"/>`;
 for(let i=0;i<30;i++)o+=L(`M${R(0,1800)} ${R(0,1080)}h${R(60,260)}`,R(4,11),'#fff',.55);
 for(let i=0;i<14;i++){let d=`M${R(1000,1850)} ${R(40,1000)}`;for(let k=0;k<5;k++)d+=`l${R(20,60)} ${R(-30,30)}`;o+=L(d,3.5,'#5f97bd',.7)}
 o+=P('M-10 250L700 380 560 1090H-10z','#245578',7)+P('M-10 250L700 380 692 420-10 292z','#eefaff',5);
 for(const [x,y,w] of [[60,420,180],[300,520,200],[90,690,220],[330,820,180],[60,960,240]])o+=L(`M${x} ${y}q${w/4}-16 ${w/2} 0t${w/2} 0`,7,'#6fb0d6',.9);
 o+=ice(90,560,360,210,90);
 // scored lines and the fresh cut
 o+=L('M700 380L1930 300M640 700L1930 640M592 940L1930 920',9,'#3f7fa8')+L('M1640 320L1720 1090',9,'#3f7fa8')+L('M1150 350L1196 690',20)+L('M1150 350L1196 690',11,'#173f5c');
 const t=[];for(let i=0;i<13;i++)t.push(`L${-54} ${-20+i*54}L${-90} ${8+i*54}`);
 o+=`<g transform="translate(1180,40) rotate(5)">${P('M-54-60H64L40 650H-54'+t.reverse().map(s=>s).join('')+'z','#c3ced9',8)}${P('M10-56H46L30 640H10z','#e8eff4',0)}${P('M-54-60H64L40 650H-54'+''+'z','none',0)}</g>`;
 o+=P('M1040 640Q1100 604 1168 640T1300 640Q1330 690 1250 702T1060 704Q1010 690 1040 640z','#f7fcff',5)+L('M1170 660v26',8,'#173f5c');
 for(const [x,y,r] of [[1010,560,16],[960,640,11],[1040,500,9],[1320,560,15],[1380,620,10],[1300,480,9],[930,580,8],[1420,540,12]])o+=`<g transform="translate(${x},${y}) rotate(${x%90})">${rect(-r,-r,r*2,r*2,'#fff',4)}</g>`;
 o+=L('M1930-40Q1620 130 1290 60',52)+L('M1930 190Q1600 250 1130 92',52)+wood(1030,18,330,64,'#a06a3d',false,8)+`<circle cx="1290" cy="54" r="62" fill="${K}"/><circle cx="1116" cy="58" r="62" fill="${K}"/>`+L('M1268 22q16-10 34-4M1094 26q16-10 34-4',6,'#5a5668');
 out.sawing=o+vig(.3)}
// 4 summer at the ice house
{let o=sky('s9','#4fa3e0','#bfe6f5','#eaf6d8')+`<circle cx="1560" cy="190" r="150" fill="#fff3b8" opacity=".4"/><circle cx="1560" cy="190" r="86" fill="#ffe27a" stroke="${K}" stroke-width="5"/>`+cloud(330,160,1.2)+cloud(1080,120,.9)+P('M-10 560Q300 440 700 540T1400 500T1930 540V700H-10z','#a5cf7c',4);
 for(let i=0;i<8;i++)o+=tree(820+i*150,600+R(-8,8),R(.36,.5),vary('#5f9f52',.1));
 o+=P('M-10 420Q260 250 560 300T900 560Q1000 660 1930 640V1090H-10z','#7fb85a',6);
 o+=`<g transform="translate(470,0)">${planks(-230,430,460,400,13,'#a8764a',true)}${rect(-90,530,180,300,'#1d2636',6)}${ice(-76,724,110,84,26)}${ice(-60,638,100,74,26)}${P('M-90 530L-196 560V850L-90 830z','#8a5a38',6)}${L('M-184 620L-96 596M-184 790L-96 772',9)}${P('M-290 446L0 250 290 446 250 470 0 302-250 470z','#6b4a3a',6)}${P('M-226 452L0 304 226 452z','#b98655',5)}${rect(-122,366,244,54,'#f1e0bd',5,6)}<text y="406" font-size="36" text-anchor="middle" fill="${K}">ICE HOUSE</text></g>`;
 o+=P('M-10 860Q400 800 900 850T1930 820V1090H-10z','#8fc766',6);for(let i=0;i<60;i++)o+=tuft(R(0,1920),R(900,1075),rnd()<.5?'#5f9440':'#c4e39a',R(.8,1.3));
 for(let i=0;i<22;i++){const x=R(20,1900),y=R(890,1060),c=['#fff','#ffd24d','#f08fb0'][i%3];o+=G(x,y,1,[0,72,144,216,288].map(a=>`<ellipse cx="0" cy="-9" rx="6" ry="9" transform="rotate(${a})" fill="${c}" stroke="${K}" stroke-width="2.5"/>`).join('')+`<circle r="5" fill="#e59a2b" stroke="${K}" stroke-width="2"/>`)}
 o+=`<ellipse cx="1400" cy="952" rx="190" ry="26" fill="#9fd6ee" stroke="${K}" stroke-width="4"/>`+ice(1270,770,230,176,66)+L('M1300 946v10M1420 946v14',8,'#9fd6ee')+bill(1080,560,1.1,{face:'wow',pose:'present'})+bush(1810,1050,1.3,'#5f9f52');out.summer=o+vig(.18)}
// 5 the open icebox
{let o=wall()+window_(180,150,400,320);
 o+=`<ellipse cx="1260" cy="984" rx="360" ry="28" fill="#000" opacity=".25"/>`+wood(990,930,50,56,'#7a4a2c',true)+wood(1480,930,50,56,'#7a4a2c',true)+wood(960,190,600,760,'#b0773f',true,7)+wood(930,160,660,46,'#8f5c30',false,6);
 o+=rect(1010,240,500,240,'#dceef8',6)+ice(1100,300,280,160,50)+rect(1010,520,500,380,'#eef6fb',6)+wood(1010,706,500,18,'#8d98a6');
 o+=G(1080,706,.72,milk(0,0,1))+G(1190,706,.62,cheese(0,0,1))+G(1390,706,.82,meat(0,0,1))+G(1120,900,.95,eggs(0,0,1))+G(1360,900,.9,cheese(0,0,1));
 o+=P('M1510 240L1690 200V516L1510 480z','#a06a3b',6)+P('M1534 262L1664 234V480L1534 454z','#c9d3da',4)+P('M1510 520L1690 500V960L1510 900z','#a06a3b',6)+P('M1534 544L1664 528V924L1534 878z','#c9d3da',4)+rect(1672,350,14,40,'#e0b84a',4)+rect(1672,700,14,40,'#e0b84a',4);
 for(const [x,y] of [[1000,560],[1500,600],[1040,250]])o+=L(`M${x-60} ${y+20}q20-20 40 0t40 0`,6,'#8fc8e6',.9);
 o+=bill(720,530,1.2,{face:'happy',pose:'present'});out.fridge=o+glow('k5',1260,500,600,'#bfe6ff',.3)+vig(.28)}
module.exports={...out,helpers:{milk,cheese,meat,eggs,wall,window_,table,shelf}};
