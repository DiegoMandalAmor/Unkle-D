// Other people in Bill's world, same stick-figure build. person(kind,{face,pose}); neck at 0,0, feet y=388.
const B=require('./bill/bill.js');const K='#1d1a22';
const P=(d,f,w=7)=>`<path d="${d}" fill="${f}" ${w?`stroke="${K}" stroke-width="${w}"`:''} stroke-linejoin="round" stroke-linecap="round"/>`;
const hair={
 none:'',
 sailor:P('M-88-28Q-92-84 0-90Q92-84 88-28Q60-54 0-54T-88-28z','#8a5a33',6)+P('M-84-52Q-96-118 0-124Q96-118 84-52Q0-76-84-52z','#f5f3ec')+P('M-90-44Q0-78 90-44L88-66Q0-98-88-66z','#2f5d86',6),
 turban:P('M-94-30Q-120-110-40-138Q20-160 70-128Q122-92 94-30Q0-74-94-30z','#e0903a')+`<path d="M-90-44Q-20-130 74-122M-60-50Q10-120 98-90M-20-60Q40-100 100-62" fill="none" stroke="${K}" stroke-width="5" opacity=".55"/>`+`<circle cx="0" cy="-74" r="11" fill="#d1493f" stroke="${K}" stroke-width="5"/>`,
 turban2:P('M-94-30Q-120-110-40-138Q20-160 70-128Q122-92 94-30Q0-74-94-30z','#f4efe2')+`<path d="M-90-44Q-20-130 74-122M-60-50Q10-120 98-90M-20-60Q40-100 100-62" fill="none" stroke="${K}" stroke-width="5" opacity=".4"/>`,
 mother:P('M-90 10Q-112-92 0-98Q112-92 90 10Q84-40 30-60Q-30-50-60-22Q-80-10-90 10z','#a5602f')+`<circle cx="0" cy="-112" r="34" fill="#a5602f" stroke="${K}" stroke-width="7"/>`,
 grandma:P('M-90 0Q-108-92 0-96Q108-92 90 0Q76-46 20-58Q-40-54-90 0z','#d9d6da')+`<circle cx="0" cy="-112" r="36" fill="#d9d6da" stroke="${K}" stroke-width="7"/>`+`<g fill="none" stroke="${K}" stroke-width="5"><circle cx="-20" cy="6" r="25"/><circle cx="38" cy="6" r="25"/><path d="M5 6h8M-45 2L-84-8M63 2L86-6"/></g>`,
 kid:P('M-88-20Q-104-88-40-96Q-30-122-10-98Q20-128 26-98Q98-92 88-20Q70-44 50-46L36-30 16-54-6-32-26-54-44-30-62-46Q-80-36-88-20z','#4a3022',6)};
const dress=(c,a)=>P('M-22 4Q0 16 22 4L40 130Q92 250 104 356Q0 384-104 356Q-92 250-40 130z',c)+P('M-34 136H34Q62 240 66 330Q0 344-66 330Q-62 240-34 136z',a,5);
const tunic=(c,a)=>P('M-24 2H24L52 250Q0 268-52 250z',c)+P('M-39 130H39L42 158H-42z',a,5);
const scarf=c=>P('M-44 2L44 2 2 54z',c);
const kinds={sailor:['#fff3dc','sailor',scarf('#2f5d86')],merchant:['#c98d5c','turban',tunic('#f4efe2','#c8483c')],merchant2:['#a9703f','turban2',tunic('#4f8f86','#e0b84a')],
 mother:['#fff3dc','mother',dress('#5f86a6','#f5efe0')],grandma:['#fff3dc','grandma',dress('#7c5a86','#f1e6d2')+P('M-54 6Q0 26 54 6L70 84Q0 110-70 84z','#b98aa0',6)],kid:['#fff3dc','kid',scarf('#5f9a4c')]};
function person(kind,{face='calm',pose='stand'}={}){const [skin,h,cl]=kinds[kind],p=B.poses[pose];
 return `<g>${B.limb('M0 0V210'+(p[6]||'M0 210Q-26 290-42 384L-66 388M0 210Q26 290 42 384L66 388'))}${cl}${B.limb(p[0])}${B.limb(p[3])}${B.hand(p[1],p[2])}${B.hand(p[4],p[5])}<g transform="translate(0,-84)"><circle r="92" fill="${skin}" stroke="${K}" stroke-width="7"/>${B.face[face]}${hair[h]}</g></g>`}
module.exports={person};
