'use strict'
// The second trip · The Pond · run offline with Node
const assert=require('node:assert/strict')
// Index the names and the pegs from zero. A washing w hangs name i at peg w[i].
const six=[0,1,2,3,4,5]
function all(rest=six){
 if(!rest.length)return [[]]
 return rest.flatMap(i=>all(rest.filter(j=>j!==i)).map(p=>[i,...p]))
}
const lines=all()
function even(w){
 let crossings=0
 for(let i=0;i<w.length;i++)for(let j=0;j<i;j++)if(w[j]>w[i])crossings++
 return crossings%2===0
}
function pairFree(w){
 for(let i=0;i<6;i++)for(let j=0;j<i;j++)
   if(w[i]===i&&w[j]===j || w[i]===j&&w[j]===i)return false
 return true
}
function possible(k) {
 if(k===2)return lines.filter(pairFree)
 if(k===3)return lines.filter(even)
 if(k===4)return lines
 throw Error('Choose two, three or four trips')
}
function parts(w,req){return req.map(i=>w[i]).sort().join('')}
function after(F,names,pegs){return F.filter(w=>parts(w,names)===pegs)}
function choices(F,j){return [...new Set(F.map(w=>w[j]))].sort()}

const pairs=six.flatMap(i=>six.slice(i+1).map(j=>[i,j]))
const requests=pairs.concat(six.map(i=>[i]))
function blocks(F,req){
 const d=new Map()
 for(let w of F){
   const out=parts(w,req)
   if(!d.has(out))d.set(out,[])
   d.get(out).push(w)
 }
 return d
}
function inspect(k,F,limit){
 const hist=new Map()
 let uniform=true,cases=0,total=0,ordered=0,thus=0
 function visit(allowed,free,start,depth,count){
   cases++
   total+=allowed.length
   ordered+=count;thus+=count*allowed.length
   const key=depth+' trips / '+free.length+' left'
   const row=hist.get(key)||[0,1000,0,6,1]
   row[0]++
   row[1]=Math.min(row[1],allowed.length)
   row[2]=Math.max(row[2],allowed.length)
   for(const i of free){
     const support=choices(allowed,i)
     assert(support.length>=2)
     row[3]=Math.min(row[3],support.length)
     row[4]=Math.max(row[4],support.length)
     if(support.length!==free.length || support.some(q=>allowed.filter(w=>w[i]===q).length*free.length!==allowed.length))uniform=false
   }
   hist.set(key,row)
   if(depth===k)return
   for(let j=start;j<requests.length;j++){
     const req=requests[j]
     if(!req.every(n=>free.includes(n))||free.length-req.length<2)continue
     const rest=free.filter(v=>!req.includes(v))
     for(const g of blocks(allowed,req).values())visit(g,rest,j+1,depth+1,count*(depth+1))
   }
 }
 visit(F,six,0,0,1)
 const num=pairs.map(e=>blocks(F,e).size)
 assert.deepEqual([...new Set(num)],[limit])
 if(k>=3)assert(uniform)
 console.log({trips:k,lines:F.length,pairOptions:limit,cases,total,ordered,thus,uniform})
 console.log('Unordered histories, min/max assignments and min/max options per remaining name')
 console.log(Object.fromEntries(hist))
}
assert.equal(lines.length,720)
assert.equal(new Set(lines.map(p=>p.join(''))).size,720)
const chalk=lines.filter(w=>w.filter((x,i)=>i!==x).length===3)
assert.equal(chalk.length,40)
inspect(1,chalk,9)
for(let k of [2,3,4]){
 const F=possible(k)
 assert.equal(F.length,[,,304,360,720][k])
 inspect(k,F,k===2?14:15)
}
