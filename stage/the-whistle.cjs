'use strict'
// The whistle · The Pond. Offline, using node the-whistle.cjs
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
   const c=[coat(z,0),coat(z,1)]
   for(const a of [0,1])for(const b of [0,1]){
     const other=z.slice(0,12).concat(a,b)
     for(const t of [0,1]){
       assert.equal(coat(other,t),c[t])
       if(t)assert.equal(ticket(other),ticket(z))
     }
   }
   worlds.push({z,n,c,h:ticket(z)})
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
       if(t)assert.notEqual(u.h,w.h)
     }
     group.push(w)
   }
   const k=group.length-1
   stats[t][k]=(stats[t][k]||0)+1
   if(k===5)six.push(id.toString(3).padStart(18,'0'))
   if(onPage)onPage(t,group,id)
 }
 console.error('Books with 1, 2, ... settings, level then tipped',stats)
 console.error('Six settings',six)
 return {stats,six}
}

// Rows of eight outfits, one or two possible outfits per entry.
const single=s=>s.split('')
const double=s=>single(s).map(x=>String(2*x)+(2*x+1))
const tables=[
 [single('0011234514024675'),double('0123321010322301')],
 [single('0123456702143576'),'01 23 6 45 23 01 45 23 23 01 7 45 01 23 45 01'.split(' ')]
]
const newCoat=Array.from('fc780911be2a19790e25fd780ef53d2acc3d064a357b0645bbeac2bd',h=>parseInt(h,16))
const fromCount=[
 newCoat.map(d=>'0167234623571347'[d]),
 newCoat.map(d=>double(String(d>>2))[0])
]
function ticket(z){
 const [s,t,u,x,y,v]=fresh(z,1)
 const r=z[4],b=s-r,d=b+v-y
 const pair=['00','01','10','11','12','21','22'].indexOf(''+t+x)
 return 7*(4*r+2*b+d)+pair
}
function separate(row,indices) {
 const signs=indices.map(i=>row[i]).join('')
 return signs.length===new Set(signs).size
}
function choose(t,indices) {
 if(separate(t[1],indices))return 1
 if(separate(t[0],indices))return 0
 throw Error('Both bells fail on '+indices)
}


const pages=[new Map(),new Map(),new Map()]
function record(m,id,k,book){
 let r=m.get(id)
 if(!r){r={indices:k,n:0,first:book};m.set(id,r)}
 ++r.n
}
const exchange=[0,0,0,0]
const {stats}=enumerate((t,g,id)=>{
 const mask=g.reduce((m,v)=>m|(1<<v.c[t]),0)
 record(pages[t],mask,g.map(w=>w.c[t]),id)
 if(t){
  const z=g.map(w=>w.h).sort((a,b)=>a-b)
  const keys=g.map(w=>w.c[t]),r=choose(tables[1],keys)
  const oldChoice=keys.every(i=>tables[1][r][i].length===2)
  exchange[2*Number(oldChoice)+choose(fromCount,z)]++
  record(pages[2],z.join(','),z,id)
 }
})
assert.deepEqual(exchange,[55130,413240,29100,1719886])
console.error('Neither, new only, old only, both',exchange)
const options=tables.concat([fromCount])
for(const [j,m] of pages.entries()){
 const rows=options[j], len=j===2?56:16
 for(const row of rows){
  assert.equal(row.length,len)
  assert(row.every(s=>/^[0-7]{1,2}$/.test(s)))
 }
 const all=Array(7).fill(0),ask=all.slice(),can=[],miss=[],labels=new Set()
 for(const {indices,n,first} of m.values()){
   assert(indices.every(i=>i>=0&&i<len))
   const r=choose(rows,indices)
   const k=indices.length
   all[k]+=n
   if(indices.every(i=>rows[r][i].length===2)){
     ask[k]+=n
     if(k===1)can.push(indices[0])
   }else if(k===1)miss.push(indices[0])
   for(const i of indices){
     labels.add(rows[0][i]+' '+rows[1][i])
     // Both cuffs up withstand one slip. Both down stay down.
     for(const s of rows[r][i]){
       for(const slip of [-1,0,1]){
         const down=[0,1].map(side=>+s>=4||slip===side)
         const read=(+s%4)+(down.every(Boolean)?4:0)
         assert.equal(read,+s)
         assert.deepEqual(indices.filter(h=>rows[r][h].includes(String(read))),[i])
       }
     }
   }
 }
 assert.equal(can.length+miss.length,len)
 assert.deepEqual(miss.sort((a,b)=>a-b),j===1?[2,10]:[])
 const sum=a=>a.reduce((m,x)=>m+x,0)
 console.error(['Level','Tipped','Tipped from counts'][j],m.size,'lists,',labels.size,'distinct columns')
 console.error('Possible question for every child by book size',ask,'of',all,sum(ask),'of',sum(all))
}
const snow=Array.from('111111111110022111',Number)
const cold=Array.from('012011111101111111',Number)
for(const b of [cold,snow]){
 const t=tips(b), v=[...solve(b).keys()], r=choose(tables[t],v)
 console.error(b.join(''),v,'bell',r+1,v.map(i=>tables[t][r][i]))
}
if(process.argv[2]==='--tipped'){
 for(const [mask,{first,n}] of [...pages[1]].sort(([a],[b])=>a-b))
   console.log(mask.toString(16).padStart(4,'0'),n,first.toString(3).padStart(18,'0'))
}
