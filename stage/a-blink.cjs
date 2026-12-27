// A blink · The Pond
// Each word is a front arrow. 1122 goes from (1,1) to (2,2).
// Join successive words by a single step on the reverse.
const orders=[
  "1100 1021 1122 3221 2011 0112 1102 0110 2031 2130 3122 2112",
  "1122 3221 1100 1021 2011 0112 1102 0110 2031 2130 3122 2112"
]
function trace(line){
 const steps=[]
 for(const word of line.split(' ')){
    const [a,b,c,d]=[...word].map(Number)
    if(steps.length)steps.push([...steps.at(-1).slice(2),a,b])
    steps.push([a,b,c,d])
 }
 return steps
}
function isTop([a,b,c,d]){return (a-c)*(b-d)<0}
function measure(p,t){
 const past=p.slice(0,t)
 const front=past.filter((_,i)=>i%2===0),back=past.filter((_,i)=>i%2===1)
 const finished=front.filter(isTop)
 const summary=a=>a.map(s=>s.join('')).sort().join(' ')
 return {front,back,finished,state:summary(front)+' | '+summary(back)}
}
const mittens=orders.map(trace)
if(typeof module!=='undefined'&&require.main===module){
 const assert=require('node:assert/strict')
 function check(p){
   assert.equal(p.length,23)
   const cells=new Map(),seen=new Set()
   for(let i=0;i<p.length;i++){
      const [a,b,c,d]=p[i],dx=Math.abs(a-c),dy=Math.abs(b-d)
      if(i)assert.deepEqual([a,b],p[i-1].slice(-2))
      for(let x of [a,c])assert(x>=0&&x<=3)
      for(let y of [b,d])assert(y>=0&&y<=2)
      if(i%2){
         assert.equal(dx+dy,1)
         const key=[a+c,b+d].join()
         assert(!seen.has(key))
         seen.add(key)
      }else{
         assert.equal(dx,1);assert.equal(dy,1)
         const key=[Math.min(a,c),Math.min(b,d)].join()
         const k=isTop(p[i])?1:0
         assert.equal(cells.get(key)||0,k)
         cells.set(key,k+1)
      }
   }
   assert.equal(cells.size,6)
   assert([...cells.values()].every(v=>v===2))
   assert.equal(seen.size,11)
 }
 for(const m of mittens)check(m)
 for(let t=0;t<=23;t++){
   const [x,y]=mittens.map(m=>measure(m,t))
   assert.deepEqual(x.finished,y.finished)
   assert.equal(x.state===y.state,t===0||t>=7)
   if(t>=7)assert.deepEqual(mittens[0][t-1].slice(2),mittens[1][t-1].slice(2))
 }
 console.log('First seven',...mittens.map(m=>measure(m,7).state))
 console.log('Finished at',mittens[0].flatMap((s,i)=>isTop(s)?[i+1]:[]))
 console.log('No back span repeated. Checked every step and both arrow lists.')
}
