'use strict'
// The ninth answer · The Pond. Offline, using node the-ninth-answer.cjs
const assert=require('node:assert/strict')
const pairs=['AB','AC','AD','AE','AF','BC','BD','BE','BF']
const routes=[
 ['00','010','011','100','101','1100','1101','1110','1111'],
 ['110','010','011','100','101','000','001','1110','1111']
]
const weights=[8,4,4,4,4,4,4,4,4]

// Peg A is 0, B is 1, etc. A ticket requests the first two numbers.
const index=[0,1,2,3,4,5],worlds=[]
for(const i of index)for(const j of index)for(const k of index){
  if(i<j && i<k && j!==k){
     const page=index.slice()
     page[i]=j;page[j]=k;page[k]=i
     worlds.push(page)
  }
}
assert.equal(worlds.length,40)
assert.equal(new Set(worlds.map(p=>p.join(''))).size,40)
for(const i of index)for(const j of [null,...index.filter(j=>j>i)]){
  const groups=new Map()
  for(const p of worlds){
    const result=(j===null?[p[i]]:[p[i],p[j]]).sort().map(t=>'ABCDEF'[t]).join('')
    if(!groups.has(result))groups.set(result,[])
    groups.get(result).push(p)
  }
  for(const group of groups.values())for(const t of index){
    if(t!==i&&t!==j)assert(new Set(group.map(p=>p[t])).size>=2)
  }
  if(j!==null){
    assert.equal(groups.size,9)
    assert.deepEqual([...groups.values()].map(g=>g.length).sort(),[4,4,4,4,4,4,4,4,8])
  }
  if(i===0 && j===1)assert.deepEqual(pairs.map(k=>groups.get(k).length),weights)
}
for(const row of routes){
 assert.equal(row.length,pairs.length)
 let total=0
 for(let i=0;i<9;i++){
    for(let j=0;j<9;j++)if(i!==j)assert(!row[j].startsWith(row[i]))
    total+=weights[i]*row[i].length
 }
 assert.equal(total,128)
 console.log('Arrivals', [2,3,4].map(t=>weights.reduce((n,w,i)=>n+w*(row[i].length===t),0)),total)
}

// Remove any question with only one possible answer. Split a tree at
// its first yes/no branch. Generate all sorted lists of leaf depths.
// There are at most 8 steps from the root in a full tree with 9 leaves.
const trees=[null,new Set(['0'])]
for(let n=2;n<=9;n++){
 const lists=new Set()
 for(let k=1;k<=n/2;k++)for(const l of trees[k])for(const r of trees[n-k])
    lists.add([...(l+r)].map(d=>Number(d)+1).sort().join(''))
 trees.push(lists)
}
const options=[]
for(const list of trees[9])for(const heavy of new Set(list)){
 const sum=[...list].reduce((n,d)=>n+4*Number(d),4*Number(heavy))
 const arrival=Array(9).fill(0)
 for(const d of list)arrival[d]+=4
 arrival[heavy]+=4
 options.push({list,heavy,sum,arrival})
}
const best=Math.min(...options.map(t=>t.sum))
assert.equal(best,128)
const winners=options.filter(t=>t.sum===best)
assert.equal(trees[9].size,28)
assert.equal(winners.length,2)
console.log(trees[9].size,'depth profiles',winners)
