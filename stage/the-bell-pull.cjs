'use strict'
// The bell pull · The Pond. Offline, using node the-bell-pull.cjs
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
       else assert.equal(memo(other),memo(z))
     }
   }
   worlds.push({z,n,c,h:ticket(z),m:memo(z),v:ticket108(z)})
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
       else assert.notEqual(u.v,w.v)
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

function ticket(z){
 const [s,t,u,x,y,v]=fresh(z,1)
 const r=z[4],b=s-r,d=b+v-y
 const pair=['00','01','10','11','12','21','22'].indexOf(''+t+x)
 return 7*(4*r+2*b+d)+pair
}

function ticket108(z){
 const [s,t,u,v,w]=fresh(z,0)
 return ((((2*z[4]+s-z[4])*3+t)*3+w)*3+u-v+1)
}
function memo(z){
 const [s,t,u,v,w]=fresh(z,0)
 return 24*z[4]+12*(s-z[4])+6*(t%2)+3*(w%2)+1+u-v
}
function prefix(id,missing){
 let n=id
 for(const w of missing)n-=(Math.floor(id/w)%3)*w
 return n
}
const absent=beat=>old.flatMap((e,k)=>e.t>beat?[3**(17-k)]:[])
function known(s,beat){
 const b=Array(18).fill(0)
 let k=0
 old.forEach((e,i)=>{if(e.t<=beat)b[i]=Number(s[k++])})
 assert.equal(k,s.length)
 return integer(b)
}
function edges(g,field){
 const a=[]
 for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){
   const u=g[i][field],v=g[j][field]
   a.push(Math.min(u,v)*128+Math.max(u,v))
 }
 return a
}

const first=['01011111111','11211011111','11111011111']
const common=[19,22,37,40,58]
const special=[[67,85],[46,49],[10,13]]
const members=[...common,...special.flat()]
const chosen=first.map(s=>known(s,41))

// Number outfits from zero. The two branches use the same eight outfits.
const buttons='8017171266380404542623733891967AE2B26C18D59E00F7'
const responses=['5476173216503471','5476103201452367']
const tipped=['0123104524675130','0123456205715643']
const fromMemo=responses.map(row=>[...buttons].map(h=>row[parseInt(h,16)]).join(''))
function oneBell(b){
 return [...'BEFILMPQ'].every(c=>b[alphabet.indexOf(c)]===1) &&
  (b[0]===1)!==(b[7]===1) && (b[2]===1)!==(b[9]===1)
}
function distinct(list){return new Set(list).size===list.length}
function levelBook(b){return oneBell(b)?0:1}
function compatible(t,g,r){
 return distinct(g.map(w=>t?tipped[r][w.c[1]]:fromMemo[r][w.m]))
}
function inputs(v){
 // Each of the eleven tickets can be realized with U=V=1.
 const a=(v-1)/3
 return [a/18|0,(a/9|0)%2,(a/3|0)%3,1,1,a%3]
}
function label(id){return id.toString(3).padStart(18,'0')}

// Every listed pair has to share one complete page. Different completions
// may force different pairs apart, since the clerk chooses the bell early.
const witness=first.map(()=>new Map())
const late=absent(48),soon=absent(41),middle=absent(42)
const forced=new Map(), once=new Set(), forcedLevel=new Map()
function checkPair(w){
 const z=w.z.slice()
 assert.equal(z[9],z[5])
 z[12]=1-z[5]
 const [s,T,U,V,W]=fresh(z,0)
 assert.deepEqual([z[4],s-z[4],T,U,V,W],inputs(w.v))
}
function add(map,p,impossible){
 const n=(map.get(p)||0)|impossible
 assert.notEqual(n,3)
 if(n)map.set(p,n)
}
const marked=new Set(members)
enumerate((t,g,id)=>{
 if(t){
   if(g.length>1){
    const p=prefix(id,late)
    const bad=Number(!compatible(t,g,0))+2*Number(!compatible(t,g,1))
    add(forced,p,bad)
   }
   return
 }
 const p=prefix(id,middle)
 const bell=levelBook(Array.from(label(p),Number))
 if(!bell)once.add(p)
 if(g.length<2)return
 assert(compatible(t,g,bell))
 add(forcedLevel,p,Number(!compatible(t,g,0))+2*Number(!compatible(t,g,1)))
 const index=chosen.indexOf(prefix(id,soon))
 if(index<0)return
 const q=g.filter(w=>marked.has(w.v))
 if(q.length<2)return
 for(const w of q)checkPair(w)
 for(const edge of edges(q,'v'))witness[index].set(edge,label(id))
})
assert.equal(once.size,16)
assert([...once].every(p=>forcedLevel.get(p)===2))
assert.equal(forcedLevel.size,4941)
assert.equal(forced.size,39231)
console.log('Forced level prefixes',forcedLevel.size,'of which one bell',once.size)
console.log('Forced tipped prefixes',forced.size)
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
 const nine=[...common,...special[i],...special[j]]
 assert.equal(new Set(nine).size,9)
 const pairs=edges(nine.map(v=>({v})),'v')
 assert.equal(new Set(pairs).size,36)
 assert(pairs.every(e=>witness[i].has(e)||witness[j].has(e)))
 console.log(first[i],first[j],nine,'36 of 36 pairs')
}
if(process.argv[2]==='--pages')
 console.log(JSON.stringify(witness.map(m=>Object.fromEntries(m))))
