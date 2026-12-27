'use strict'
// The button box · Reed, The Pond
// node the-button-box.cjs
const assert=require('node:assert/strict')
// The colour counts on the five windows and the children's route.
const stations=[0,3,14,19,35], times=[[24,28,34,56],[3,31,59],[10,14,42,48],[15,19,43,47],[3,31,59]]
const lamps='R0 R4 R26 R32 R36 B2 B6 B24 B28 B34 B38 B56 R54 R42'.split(' ')
const alphabet='ABCDEFGHIJKLMNOPQR'
function at(p,t) {
  const r=lamps.indexOf('R'+((p+60-t)%60)), b=lamps.indexOf('B'+((p+t)%60))
  if(Math.min(r,b)<0)throw Error('Unknown lamp')
  return {p,t,r,b,home:t<30||t===59}
}
const old=times.flatMap((row,j)=>row.map(t=>at(stations[j],t)))
const am=[at(46,10),at(46,20),at(14,20)]
const routes=[am.concat(at(28,34),at(28,56)),am.concat(at(2,36),at(19,37),at(35,53))]
function bits(n,k=4){return Array.from({length:k},(_,i)=>1&(n>>(k-i-1)))}
function count(z,{r,b}){return z[r]+z[b]}
function slip(z){return old.map(e=>count(z,e))}
function tips(book){return +(book[8]-book[1]!==book[12]-book[15])}
function fresh(z,t){return routes[t].map(e=>count(z,e))}
function coat(z,t){
  const [s,m,l,x,y,q]=fresh(z,t)
  return 8*z[4]+(t?4*((s+x)%2)+2*(m%2)+(y+q)%2:4*(s%2)+2*((m+y)%2)+(l+x+y)%2)
}
function wheel(z,t){
  const [s,m,l,x,y,q]=fresh(z,t)
  return ((t?3*(s+m)+4*x-y+q:2*s-m+2*(l-x)+4*y)+15)%15
}
function faults(a,b){
  let home=-1,away=-1
  for(let i=0;i<old.length;i++)if(a[i]!==b[i]){
    const e=old[i]
    if(e.home){
      if(home>=0&&home!==e.p)return null
      home=e.p
    }else{
      if(away>=0&&away!==e.p)return null
      away=e.p
    }
  }
  return [home,away]
}
function solve(book){
  const t=tips(book), out=new Map()
  for(let i=0;i<4096;i++){
    const z=bits(i,12).concat(0,0), s=slip(z)
    if(faults(s,book)){
      const code=coat(z,t)
      if(out.has(code)) throw Error('Ambiguous coat')
      out.set(code,z)
    }
  }
  return out
}
function family(t){
  const worlds=[]
  for(let i=0;i<16;i++){
    const [c,a,b,d]=bits(i), q=1-c
    const z=[c,c,a,c,c,q,q,d,t?d:q,q,q,b,0,0]
    worlds[coat(z,t)]=z
  }
  return worlds
}
function shared(u,v,t){
  const b=old.map(e=>count(e.p===14?v:u,e))
  if(t&&!tips(b))b[1]=(b[1]+1)%3
  if(t!==tips(b)||!faults(b,slip(u))||!faults(b,slip(v)))throw Error('Wrong book')
  return b
}
function boundaries(t){
 const rows=[0,0,0,0],left=[]
 for(let i=1;i<=4095;i++){
   let z=bits(i,12).concat(0,0)
   if(coat(z,t)!==0)continue
   rows[0]++
   const d=slip(z),h=new Set(),a=new Set()
   d.forEach((n,j)=>{if(n===1)(old[j].home?h:a).add(old[j].p)})
   if(t?h.has(3):[1,8,12,15].some(j=>d[j]===1))continue
   rows[1]++
   if(h.size>2)continue
   rows[2]++
   if(a.size>2)continue
   rows[3]++
   left.push(lamps.filter((_,i)=>z[i]).join(' '))
 }
 return {rows,left}
}
// Run offline with Node. Generate all compatible pairs (book, setting).
// Each pair gets a number smaller than 3^18 * 4096, exactly representable.
function integer(digits){return digits.reduce((acc,n)=>acc*3+n,0)}
function edits(book,home){
  const result=[0]
  for(const p of stations){
    const which=old.flatMap((e,i)=>e.home===home&&e.p===p?[i]:[])
    const more=[]
    function visit(i,delta){
      if(i===which.length){if(delta!==0)more.push(delta);return}
      const k=which[i]
      for(let n=0;n<3;n++)visit(i+1,delta+(n-book[k])*3**(17-k))
    }
    visit(0,0)
    result.push(...more)
  }
  return result
}
function enumerate(onPage){
 const records=new Float64Array(4096*41*29), worlds=[]
 let size=0
 for(let i=0;i<4096;i++){
   const z=bits(i,12).concat(0,0), truePage=slip(z), n=integer(truePage)
   const home=edits(truePage,true), away=edits(truePage,false)
   assert(home.length===41 && away.length===29)
   for(const x of home)for(const y of away)records[size++]=(n+x+y)*4096+i
   const c=[coat(z,0),coat(z,1)], d=[wheel(z,0),wheel(z,1)]
   for(const a of [0,1])for(const b of [0,1]){
     const other=z.slice(0,12).concat(a,b)
     for(const t of [0,1]){
       assert.equal(coat(other,t),c[t])
       assert.equal(wheel(other,t),d[t])
     }
   }
   worlds.push({z,n,c,d})
 }
 assert.equal(size,records.length)
 records.sort()
 const stats=[[],[]],six=[]
 for(let i=0,j;i<size;i=j){
   const id=Math.floor(records[i]/4096)
   const digit=k=>Math.floor(id/3**(17-k))%3
   const t=+(digit(8)-digit(1)!==digit(12)-digit(15))
   const group=[]
   for(j=i;j<size&&Math.floor(records[j]/4096)===id;j++){
     const w=worlds[records[j]%4096]
     for(const u of group){
       assert.notEqual(u.c[t],w.c[t])
       if(u.n!==w.n)assert.notEqual(u.d[t],w.d[t])
     }
     group.push(w)
   }
   const k=group.length-1
   stats[t][k]=(stats[t][k]||0)+1
   if(k===5)six.push(id.toString(3).padStart(18,'0'))
   if(onPage)onPage(t,group,id)
 }
 console.log('Books with 1, 2, ... settings, level then tipped',stats)
 console.log('Six settings',six)
 return {stats,six}
}

for(const t of [0,1]){
  const f=family(t)
  assert.equal(new Set(f.map(z=>coat(z,t))).size,16)
  assert.equal(new Set(f.map(z=>integer(slip(z)))).size,15)
  for(let u=0;u<16;u++)for(let v=0;v<u;v++)shared(f[u],f[v],t)
  console.log(t?'Tips':'Level','120 pairs checked. Flip test',boundaries(t))
}
const {stats,six}=enumerate()
assert.deepEqual(stats,[[1213374,315879,41476,12412,24],[1668768,501980,8508,37938,160,2]])
assert.deepEqual(six,['111111111110022111','111111111112200111'])
console.log('Every book passed both checks.')
