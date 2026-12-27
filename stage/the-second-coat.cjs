'use strict'
// The second coat · The Pond. Run offline with node the-second-coat.cjs
const assert=require('node:assert/strict')
const names=['Hare','Owl','Fox','Moon','Star','Guest']
const plays=[[0,1,4],[0,2,3],[0,2,4],[1,2,3],[1,2,4],[3,4],[5,1,3]]
const rows=[[1,2,1,1,3],[1,1,2,3,3]]
function read(bill,index,row){return bill.map(x=>row[x===5?index:x])}
function clear(v){return new Set(v).size===v.length}
function valid(index,letters){
  return plays.map(b=>letters.map(r=>clear(read(b,index,r))))
}
for(const index of [0,2]){
  assert(plays.every(b=>clear(read(b,index,[0,1,2,3,4]))))
  let count=0
  const choices=Array.from({length:243},(_,i)=>Array.from(i.toString(3).padStart(5,'0'),Number))
  for(const a of choices)for(const b of choices)
    if(valid(index,[a,b]).every(v=>v.some(Boolean)))count++
  console.log('Guest under',names[index],count,'out of',243*243)
  assert.equal(count,index===0?0:432)
}
for(let i=0;i<5;i++)for(let j=0;j<i;j++)assert(plays.some(p=>p.includes(i)&&p.includes(j)))
assert.deepEqual(valid(0,rows).map(v=>v.some(Boolean)),[true,true,true,true,true,true,false])
assert(valid(2,rows).every(v=>v.some(Boolean)))
assert(valid(0,[[1,2,3,4,4],[1,2,3,4,1]]).every(v=>v.some(Boolean)))

// Back at the station from The button box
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
const lining='25731b6f2a732f6ddcff5b840e58ec913f82fb915fd62b9e0ae0408e'
const replies=['0112223333444555','0140251245134023']
function newCoat(z){
  const [S,T,U,X,Y,Z]=fresh(z,1)
  const b=S-z[4], d=Z-Y+b
  const r=['00','01','10','11','12','21','22'].indexOf(String(T)+X)
  assert(r>=0)
  return parseInt(lining[7*(4*z[4]+2*b+d)+r],16)
}
function works(rows,g){
  return rows.some(r=>clear(g.map(i=>r[i])))
}
const either=['1304503426156235','2605623406152143']
const level=['5134200054213010','4435502333455124']
const pages=new Set()
const {stats}=enumerate((t,g,id)=>{
  const coat=g.map(w=>w.c[t])
  if(g.length>1)assert(works(either,coat))
  if(!t){if(g.length>1)assert(works(level,coat))}
  else{
    pages.add(coat.reduce((m,x)=>m|(1<<x),0))
    if(g.length>1)assert(works(replies,g.map(w=>newCoat(w.z))))
  }
})
assert.equal(pages.size,450)
assert.equal(stats[1][5],2)
for(let i=0;i<4096;i++){
  const z=bits(i,12)
  for(let j=0;j<4;j++)assert.equal(newCoat(z.concat(bits(j,2))),newCoat(z.concat(0,0)))
}
console.log('Seven replies on the first coat and six on the second verified for all settings and pages.')

// Can two six-reply tables on the first coat cover every tipped page?
// Assign both tables one column at a time. A collision on a page is permanent.
// Per row, number the replies by first appearance. This just removes renamings.
function possible(masks){
  const all=Array.from(masks)
  const bills=all.filter(x=>!all.some(y=>x!==y&&(x&y)===x))
  const weight=x=>bills.filter(m=>m&(1<<x)).reduce((s,m)=>s+m.toString(2).replaceAll('0','').length**3,0)
  const order=Array.from({length:16},(_,i)=>i).sort((x,y)=>weight(y)-weight(x))
  const edge=order.map(i=>order.map(j=>bills.reduce((b,m,k)=>
    (m&(1<<i))&&(m&(1<<j))?b|(1n<<BigInt(k)):b,0n)))
  const A=[],B=[]
  let steps=0
  function visit(d,a,b,left,right){
    steps++
    if(d===16)return true
    const u=Array(6).fill(left),v=Array(6).fill(right)
    for(let j=0;j<d;j++){
      u[A[j]]|=edge[d][j]
      v[B[j]]|=edge[d][j]
    }
    for(let i=0;i<Math.min(a+1,6);i++)for(let j=0;j<Math.min(b+1,6);j++){
      if((u[i]&v[j])!==0n)continue
      A[d]=i; B[d]=j
      if(visit(d+1,Math.max(a,i+1),Math.max(b,j+1),u[i],v[j]))return true
    }
    return false
  }
  const ok=visit(0,0,0,0n,0n)
  console.log('Tipped lists',all.length,'maximal',bills.length,'search nodes',steps,'six on first coat?',ok)
  return ok
}
assert.equal(possible(pages),false)
