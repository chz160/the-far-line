// 60 players + 40 npcs in one zone, per-client view of nearest within radius, delta mask, binary vs JSON
const N=100,P=60,W=96,R=24,T=5000;let s=1;const rnd=()=>((s=Math.imul(s^s>>>15,2246822519)+0x9e3779b9|0)>>>0)/2**32;
for(const [name,size,moveP] of [['spread',96,.5],['crowd (all in view)',20,.5],['crowd, all moving',20,1]]){
const e=Array.from({length:N},(_,i)=>({id:i,x:rnd()*size|0,y:rnd()*size|0,hp:100,act:0,d:0}));
const known=Array.from({length:P},()=>new Set());const buf=new ArrayBuffer(8192),v=new DataView(buf);
let bin=0,js=0,max=0,vis=0,full=0;const times=[];
for(let t=0;t<T;t++){const t0=performance.now();
 for(const a of e){a.d=0;if(rnd()<moveP){const dx=(rnd()*3|0)-1,dy=(rnd()*3|0)-1;a.x=Math.min(size-1,Math.max(0,a.x+dx));a.y=Math.min(size-1,Math.max(0,a.y+dy));a.d|=1}
  if(rnd()<.1){a.hp=rnd()*100|0;a.d|=2}if(rnd()<.1){a.act=rnd()*50|0;a.d|=4}}
 let jobs=[];
 for(let p=0;p<P;p++){const me=e[p],k=known[p];let o=6;v.setUint32(0,t);v.setUint16(4,0);
  for(const a of e){const near=Math.abs(a.x-me.x)<=R&&Math.abs(a.y-me.y)<=R;
   if(!near){if(k.delete(a.id)){v.setUint16(o,a.id);v.setUint8(o+2,128);o+=3}continue}
   vis++;let m=a.d;if(!k.has(a.id)){k.add(a.id);m=15;}
   if(!m)continue;v.setUint16(o,a.id);v.setUint8(o+2,m);o+=3;
   if(m&1){v.setUint8(o,a.x);v.setUint8(o+1,a.y);o+=2}if(m&2)v.setUint8(o++,a.hp);if(m&4)v.setUint8(o++,a.act);if(m&8){o+=24}}
  const out=buf.slice(0,o);bin+=out.byteLength;if(out.byteLength>max)max=out.byteLength;jobs.push(out)}
 times.push(performance.now()-t0);
 if(t<200)for(let p=0;p<P;p++){const me=e[p];js+=JSON.stringify(e.filter(a=>Math.abs(a.x-me.x)<=R&&Math.abs(a.y-me.y)<=R)).length}
}
times.sort((a,b)=>a-b);const per=bin/T/P;
console.log(name,'| visible',(vis/T/P).toFixed(1),'| bytes/msg',per.toFixed(0),'max',max,'| B/s@0.6s',(per/.6).toFixed(0),'MB/h',(per/.6*3600/1e6).toFixed(2),'| json full bytes',(js/200/P).toFixed(0),'| ms p50',times[T/2].toFixed(3),'p99',times[T*.99|0].toFixed(3))}
