(()=>{
const wait=ms=>new Promise(r=>setTimeout(r,ms)), next=()=>new Promise(requestAnimationFrame),info=(...v)=>send(JSON.stringify(v));
addEventListener('load',async()=>{
 while(!ready)await next()
 await document.fonts.ready;await wait(460)
 ready=false;clearTimeout(restTimer);cancelAnimationFrame(raf);revision++;thumb=false;
 const dimensions=[480,960];info('start',innerWidth,innerHeight,devicePixelRatio);
 for(const width of dimensions){
  dpr=width/1000;
  let cells=studies.map(s=>({c:buffer(1000,600,dpr).getContext('2d'),cache:new Map()}));
  function draw(i,p,t){
   c=cells[i].c;cache=cells[i].cache;idx=i;raw=pos=p;goal=p>.5?1:0;resetBodies(p);paint(studies[i],p,t)
  }
  for(let i=0;i<6;i++){draw(i,0,0);draw(i,1,0);draw(i,.49,1)}
  for(let run=0;run<2;run++){
   for(let pass of (run?[1,0]:[0,1])){
    const totals=[];
    for(let k=0;k<24;k++){
     const order=[0,1,2,3,4,5];const p=(.06+.88*(k%12)/11);
     const first=performance.now();
     if(pass===0){for(let i of order)draw(i,p,k*.039)}
     else draw(k%6,p,k*.039);
     totals.push(performance.now()-first);
     if((k%4)===3)await next();
    }
    info(width,run,pass===0?'six':'one',totals)
   }
  }
 }
 info('end');send('finish')
})
})()
