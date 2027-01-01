// Bill, the channel's main character, drawn in code (SVG).
// bill({face, pose, bag}) returns an SVG group: neck at 0,0, feet at y=388, hat top at about y=-225.
// Run "node bill.js" to rebuild the PNGs in poses/ (needs playwright).
const K='#1d1a22',SK='#fff3dc';
const ink=`stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"`;
const face={
 calm:`<ellipse cx="-20" cy="6" rx="8" ry="12" fill="${K}"/><ellipse cx="38" cy="6" rx="8" ry="12" fill="${K}"/><path d="M-34-16L-8-16M26-16L52-16" ${ink} stroke-width="6"/><path d="M-8 46Q12 54 32 44" ${ink} fill="none" stroke-width="6"/>`,
 worry:`<ellipse cx="-20" cy="8" rx="8" ry="12" fill="${K}"/><ellipse cx="38" cy="8" rx="8" ry="12" fill="${K}"/><path d="M-36-10L-10-20M28-20L54-10" ${ink} stroke-width="6"/><path d="M-10 52Q2 40 12 50T34 48" ${ink} fill="none" stroke-width="6"/><path d="M70 14q-13 20 0 27q13-7 0-27z" fill="#8fd0f5" ${ink} stroke-width="4"/>`,
 wow:`<circle cx="-20" cy="2" r="17" fill="#fff" ${ink} stroke-width="5"/><circle cx="38" cy="2" r="17" fill="#fff" ${ink} stroke-width="5"/><circle cx="-18" cy="2" r="6" fill="${K}"/><circle cx="40" cy="2" r="6" fill="${K}"/><ellipse cx="10" cy="52" rx="13" ry="17" fill="${K}"/><path d="M-34-24Q-20-32-8-25M26-25Q40-32 54-24" ${ink} fill="none" stroke-width="6"/>`,
 happy:`<path d="M-34 8Q-20-12-6 8M24 8Q38-12 52 8" ${ink} fill="none"/><path d="M-20 32H42Q36 66 11 66T-20 32z" fill="#b8434a" ${ink} stroke-width="6"/>`,
 stern:`<ellipse cx="-20" cy="8" rx="8" ry="11" fill="${K}"/><ellipse cx="38" cy="8" rx="8" ry="11" fill="${K}"/><path d="M-36-20L-8-8M26-8L54-20" ${ink}/><path d="M-6 48H30" ${ink} stroke-width="6"/>`};
const H=`<circle r="92" fill="${SK}" ${ink}/>`;
const back=`<g transform="translate(3,-13)"><path d="M-89.1 -51.1L-93.6 -50.9L-98.2 -50.3L-102.8 -49.4L-107.2 -48.1L-111.6 -46.6L-115.8 -44.7L-119.9 -42.5L-123.7 -40.0L-127.4 -37.2L-130.8 -34.2L-133.9 -30.9L-136.8 -27.5L-139.5 -23.8L-141.9 -20.0L-144.0 -16.0L-145.8 -12.0L-147.4 -7.8L-148.7 -3.6L-149.8 0.7L-150.7 5.1L-151.3 9.5L-151.7 13.9L-151.9 18.3L-151.9 22.7L-151.7 27.2L-151.3 31.6L-150.7 36.1L-149.9 40.5L-149.0 44.9L-147.9 49.3L-146.6 53.6L-145.2 57.9L-142.2 61.8L-139.1 65.5L-135.8 69.1L-132.3 72.5L-128.6 75.7L-124.5 78.7L-120.0 81.3L-112.0 82.0L-112.0 82.0L-107.5 75.5L-106.3 70.7L-105.3 66.3L-104.5 62.1L-103.7 58.0L-102.8 54.1L-102.0 50.3L-101.0 46.6L-101.4 43.4L-101.7 40.2L-102.0 37.1L-102.2 34.1L-102.3 31.1L-102.3 28.2L-102.3 25.4L-102.2 22.7L-102.1 20.1L-101.9 17.6L-101.6 15.2L-101.3 12.9L-101.0 10.7L-100.6 8.7L-100.2 6.7L-99.8 4.9L-99.3 3.1L-98.8 1.5L-98.3 -0.0L-97.8 -1.5L-97.2 -2.9L-96.6 -4.3L-95.9 -5.6L-95.2 -6.9L-94.3 -8.2L-93.3 -9.5L-92.2 -10.8L-90.8 -12.1L-89.3 -13.3L-87.5 -14.6L-85.5 -15.7L-82.9 -16.9z" fill="#a98562"/><path d="M-134.5 -30.3L-136.8 -27.5L-139.0 -24.5L-140.9 -21.5L-142.7 -18.4L-144.4 -15.2L-145.8 -12.0L-147.1 -8.6L-148.2 -5.3L-100.5 7.9L-100.1 6.3L-99.8 4.9L-99.4 3.5L-99.0 2.1L-98.6 0.9L-98.2 -0.3L-97.8 -1.5L-97.3 -2.7z" fill="#3a2a24"/><path d="M-151.9 19.2L-151.9 22.5L-151.8 25.8L-151.5 29.2L-151.2 32.5L-150.7 35.8L-150.2 39.2L-149.5 42.5L-148.8 45.8L-101.9 37.8L-102.1 35.5L-102.2 33.2L-102.3 31.0L-102.3 28.8L-102.3 26.7L-102.3 24.6L-102.2 22.6L-102.1 20.6z" fill="#3a2a24"/><path d="M-139.1 65.5L-136.6 68.2L-134.1 70.8L-131.4 73.3L-128.6 75.7L-125.6 78.0L-122.3 80.1L-118.6 81.8L-112.0 82.0L-112.0 82.0L-108.0 76.8L-106.8 73.1L-106.0 69.6L-105.3 66.3L-104.7 63.1L-104.1 60.1L-103.5 57.0L-102.8 54.1z" fill="#3a2a24"/><path d="M-89.1 -51.1L-93.6 -50.9L-98.2 -50.3L-102.8 -49.4L-107.2 -48.1L-111.6 -46.6L-115.8 -44.7L-119.9 -42.5L-123.7 -40.0L-127.4 -37.2L-130.8 -34.2L-133.9 -30.9L-136.8 -27.5L-139.5 -23.8L-141.9 -20.0L-144.0 -16.0L-145.8 -12.0L-147.4 -7.8L-148.7 -3.6L-149.8 0.7L-150.7 5.1L-151.3 9.5L-151.7 13.9L-151.9 18.3L-151.9 22.7L-151.7 27.2L-151.3 31.6L-150.7 36.1L-149.9 40.5L-149.0 44.9L-147.9 49.3L-146.6 53.6L-145.2 57.9L-142.2 61.8L-139.1 65.5L-135.8 69.1L-132.3 72.5L-128.6 75.7L-124.5 78.7L-120.0 81.3L-112.0 82.0L-112.0 82.0L-107.5 75.5L-106.3 70.7L-105.3 66.3L-104.5 62.1L-103.7 58.0L-102.8 54.1L-102.0 50.3L-101.0 46.6L-101.4 43.4L-101.7 40.2L-102.0 37.1L-102.2 34.1L-102.3 31.1L-102.3 28.2L-102.3 25.4L-102.2 22.7L-102.1 20.1L-101.9 17.6L-101.6 15.2L-101.3 12.9L-101.0 10.7L-100.6 8.7L-100.2 6.7L-99.8 4.9L-99.3 3.1L-98.8 1.5L-98.3 -0.0L-97.8 -1.5L-97.2 -2.9L-96.6 -4.3L-95.9 -5.6L-95.2 -6.9L-94.3 -8.2L-93.3 -9.5L-92.2 -10.8L-90.8 -12.1L-89.3 -13.3L-87.5 -14.6L-85.5 -15.7L-82.9 -16.9z" fill="none" ${ink}/></g><path d="M-88-30Q-98 6-84 26L-66 14-70-30z" fill="#4a3022" ${ink} stroke-width="6"/>`;
const hat=`<path d="M78-30L92-30Q96-6 86 10L76-4z" fill="#4a3022" ${ink} stroke-width="5"/><path d="M-88-26Q-92-84 0-90Q92-84 88-26L78-4Q74-24 66-36Q58-30 50-28Q46-40 36-50Q24-36 6-31Q8-42 0-52Q-16-34-38-29Q-36-40-42-48Q-54-28-68-20Q-68-30-72-36Q-78-20-80-2z" fill="#4a3022" ${ink} stroke-width="6"/><g transform="translate(0,-19) translate(0,-50) scale(.9,.7) translate(0,50)"><path d="M-98-50Q-108-142-20-144Q-4-156 12-144Q104-140 98-50z" fill="#8a6446" ${ink}/><path d="M-64-112l8 18M-34-128l6 18M4-130l0 18M40-126l-6 18M70-108l-8 18M-50-88l4 10M22-98l-2 12" ${ink} stroke-width="4" opacity=".5"/><path d="M-106 -49Q-91 -67 -76 -60Q-61 -77 -46 -68Q-31 -84 -16 -73Q-1 -86 14 -73Q29 -84 44 -69Q59 -78 74 -60Q89 -68 104 -50Q124 -30 106 -15Q91 -7 76 -25Q61 -16 46 -33Q31 -22 16 -37Q1 -24 -14 -38Q-29 -22 -44 -33Q-59 -16 -74 -25Q-89 -7 -104 -15Q-124 -30 -106 -48z" fill="#c39a6f" ${ink}/><path d="M-76-38l8 12M-40-50l4 13M0-56l0 13M40-50l-4 13M76-38l-8 12" ${ink} stroke-width="4" opacity=".4"/></g>`;
const bagArt=`<path d="M-30 14L46 190" stroke="#8a5a33" stroke-width="13"/><path d="M26 176h52v46h-52z" fill="#b07a45" ${ink}/><path d="M26 192h52" ${ink} stroke-width="5"/>`;
const neckerchief=`<path d="M-46 2L46 2 4 62z" fill="#d1493f" ${ink}/><circle cx="-14" cy="17" r="4" fill="#fff"/><circle cx="12" cy="17" r="4" fill="#fff"/><circle cx="2" cy="36" r="4" fill="#fff"/>`;
// each pose: [left arm path, hand x, hand y, right arm path, hand x, hand y]
const poses={
 stand:['M0 40Q-60 74-62 150',-62,150,'M0 40Q60 74 62 150',62,150],
 present:['M0 40Q-70 60-44 140',-44,140,'M0 40Q60 74 100 36',100,36],
 wave:['M0 40Q-60 74-62 150',-62,150,'M0 40Q70 30 96-40',96,-40],
 think:['M0 40Q-62 90-10 112',-10,112,'M0 40Q56 84 34 60Q40 20 44 6',44,8]};
const head=(f='calm')=>back+H+face[f].replaceAll('stroke-width="6"/><path d="M-8','stroke-width="9"/><path d="M-8')+hat;
const limb=d=>`<path d="${d}" fill="none" stroke="${K}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>`;
const hand=(x,y)=>`<circle cx="${x}" cy="${y}" r="15" fill="${K}"/>`;
function bill({face:f='calm',pose='stand',bag=false}={}){
 const p=poses[pose];
 return `<g>${limb('M0 0V210M0 210Q-26 290-42 384L-66 388M0 210Q26 290 42 384L66 388')}${limb(p[0])}${limb(p[3])}${hand(p[1],p[2])}${hand(p[4],p[5])}${bag?bagArt:''}${neckerchief}<g transform="translate(0,-84)">${head(f)}</g></g>`;
}
module.exports={bill,head,poses,faces:Object.keys(face)};
if(require.main===module)(async()=>{
 const b=await require('playwright').chromium.launch(),pg=await b.newPage({viewport:{width:360,height:660},deviceScaleFactor:2});
 const faceName={wow:'surprised',worry:'worried',stern:'serious'};
 for(const pose in poses)for(const f in face){
  await pg.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="360" height="660" viewBox="-180 -245 360 660">${bill({face:f,pose})}</svg>`);
  await pg.screenshot({path:`${__dirname}/poses/${pose}-${faceName[f]||f}.png`,omitBackground:true});
 }
 await b.close();
})();
