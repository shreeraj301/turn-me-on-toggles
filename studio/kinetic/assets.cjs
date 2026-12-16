const {save,root,png,colors,logo,svg,switchO,onPair}=require('./draw.cjs')
const fs=require('node:fs');
const icon=(bg,ink,scale=.68)=>svg('0 0 512 512','Turn Me On', '<rect width="512" height="512" fill="'+bg+'"/><g fill="'+ink+'" transform="translate(256 256) scale('+scale+') translate(-1846 -204)">'+onPair('symbol')+'</g>');
let app=icon(colors.paper,colors.red),appNight=icon(colors.ink,colors.coral),safe=icon(colors.paper,colors.red,.585);
save('03-Icons/app.svg',app);save('03-Icons/app-night.svg',appNight);save('03-Icons/app-maskable.svg',safe);
for(let n of [180,192,512,1024]){
 png('03-Icons/app-'+n+'.png',app,n);png('03-Icons/app-night-'+n+'.png',appNight,n)
}
png('03-Icons/app-maskable-512.png',safe,512);
let ico=[];
for(let n of [16,32,48,64]){
 let f='03-Icons/favicon-'+n+'.png'
 png(f,logo('micro','primary'),n)
 ico.push([n,fs.readFileSync(root+f)])
}
let raw=Buffer.alloc(6+16*ico.length);raw.writeUInt16LE(1,2);raw.writeUInt16LE(ico.length,4);
let pos=raw.length;
ico.forEach(([n,img],i)=>{let j=6+16*i; raw[j]=raw[j+1]=n;raw.writeUInt16LE(1,j+4);raw.writeUInt16LE(32,j+6);raw.writeUInt32LE(img.length,j+8);raw.writeUInt32LE(pos,j+12);pos+=img.length})
save('03-Icons/favicon.ico',Buffer.concat([raw,...ico.map(([_,x])=>x)]));
save('03-Icons/favicon.svg',logo('micro','primary').replace('</title>','</title><style>@media(prefers-color-scheme:dark){#On{fill:'+colors.coral+'}}</style>'));
const icons={
 'previous':'<path d="M20 12H4m7-7-7 7 7 7"/>',
 'next':'<path d="M4 12H20m-7-7 7 7-7 7"/>',
 'fullscreen':'<path d="M3 9V4Q3 3 4 3H9M15 3H20Q21 3 21 4V9M21 15V20Q21 21 20 21H15M9 21H4Q3 21 3 20V15"/>',
 'restore':'<path d="M3 9H8Q9 9 9 8V3M15 3V8Q15 9 16 9H21M21 15H16Q15 15 15 16V21M9 21V16Q9 15 8 15H3"/>'
}
for(let [k,v] of Object.entries(icons))save('03-Icons/controls/'+k+'.svg',svg('0 0 24 24',k,'<g fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">'+v+'</g>'))
for(let dir of ['dm-sans','dm-mono']){
 let base=root+'04-Type/'+dir+'/';
 for(let name of fs.readdirSync(base))save('04-Type/'+dir+'/'+name,fs.readFileSync(base+name))
}
for(let [v,bg] of [['primary',colors.paper],['reverse',colors.ink]]){
 let banner=svg('0 0 1200 630','Turn Me On','<rect width="1200" height="630" fill="'+bg+'"/>'+logo('wordmark',v).replace('<svg ','<svg x="137" y="242" width="926" height="146" '));
 save('05-Sharing/social-'+v+'.svg',banner);png('05-Sharing/social-'+v+'.png',banner,1200)
}
save('05-Sharing/enamel-sign.png',fs.readFileSync('signage.png'));
save('05-Sharing/paper-book.png',fs.readFileSync('../art/A-photo.png'));
// The early lettering study is a private reference. The SVG masters are definitive.
save('06-Reference/art-notes.txt',fs.readFileSync('art-notes.txt'));
save('06-Reference/tokens.json',JSON.stringify({brand:'Turn Me On',direction:'Kinetic Serif',colors,headerWidths:{desktop:160},layoutStatus:{desktop:'locked',phone:'pending'},iconText:'On',motion:{travelMs:220,curve:[.2,.75,.25,1],reducedMs:0},clearSpace:'one slider diameter',type:{text:'DM Sans',measurements:'DM Mono'}},null,2))
save('06-Reference/brand.css',':root{\n'+Object.entries(colors).map(([key,val])=>'  --tmo-'+key+': '+val+';').join('\n')+'\n  --tmo-ink-on-light:var(--tmo-ink);\n  --tmo-ink-on-dark:var(--tmo-pearl);\n  --tmo-time:220ms;\n  --tmo-easing:cubic-bezier(.2,.75,.25,1);\n}\n@media(prefers-reduced-motion:reduce){:root{--tmo-time:0ms}}\n')
