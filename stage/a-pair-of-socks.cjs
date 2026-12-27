'use strict'
// A pair of socks · The Pond · node a-pair-of-socks.cjs
const assert=require('node:assert/strict')
// Receipts for the original eight runs whose identities the brief left open.
// Letter, importer, wrap, lane, receipt. The last two are indexed.
const chart=[
 ['K','moss','loose','elm','S2'],
 ['V','moss','loose','oak','C6'],
 ['P','moss','boxed','elm','F1'],
 ['L','moss','boxed','oak','B4'],
 ['T','reed','loose','elm','Z9'],
 ['Y','reed','loose','oak','Q6'],
 ['A','moss','loose','elm','L7'],
 ['B','moss','loose','oak','P3']
]
const ids=chart.map(r=>r[4]), tags=chart.map(r=>r[0])
const loose=tags.slice(0,6)
const original=ids.join('')
function matchings(s){
 if(!s.length)return [[]]
 return s.slice(1).flatMap(x=>matchings(s.slice(1).filter(y=>y!==x)).map(m=>[s[0]+x,...m]))
}
const pairings=matchings(loose)
function index(pairs,history=ids){
 return pairs.map(p=>Array.from(p,x=>history[tags.indexOf(x)]).sort())
}
function layouts(pairs){
 const groups=index(pairs)
 return Array.from({length:1<<pairs.length},(_,k)=>{
   const a=[]
   for(const [j,p] of pairs.entries()){
     const i=(k>>j)&1
     a[tags.indexOf(p[0])]=groups[j][i]
     a[tags.indexOf(p[1])]=groups[j][1-i]
   }
   return a
 })
}
function relation(q,attribute){
 if(q.length!==2)return true
 return chart[q[0]][attribute]===chart[q[1]][attribute]
}
function combined(pairs,also){
 const v=layouts(pairs)
 if(!also)return v
 const second=index(also).flat().join('')
 return v.filter(a=>index(also,a).flat().join('')===second)
}
function options(pairs,withdrawn,fact=0,asks=[],also=null){
 const choices=new Map()
 for(const a of combined(pairs,also)){
   if(!asks.every(([i,x])=>(a[i]===x)===(ids[i]===x)))continue
   const q=withdrawn.map(x=>a.indexOf(x)).sort()
   if(fact&&relation(q,fact)!==relation(withdrawn.map(x=>ids.indexOf(x)),fact))continue
   const key=q.map(i=>tags[i]).join('')
   if(!choices.has(key))choices.set(key,a)
 }
 return choices
}
function question(pairs,withdrawn,fact,asks,also=null){
 const possible=options(pairs,withdrawn,fact,asks,also)
 if(possible.size<2)return null
 for(const x of withdrawn)for(let i=0;i<6;i++){
    const k=options(pairs,withdrawn,fact,asks.concat([[i,x]]),also).size
    if(k*2===possible.size)return [i,x]
 }
 throw Error('No separating question')
}
const cards=[
  "You are filing a handover at a sound archive. Six flat previews all played correctly. A separate receipt will be issued for each. The clerk will later send the ID of one receipt to withdraw. The new shift must identify the precise run to cross out. It may ask the original ledger one yes/no question then. Before IDs are assigned, you must arrange the six run labels into three fixed pairs. For each pair, the record will list its two IDs without saying which goes where. Choose a sensible arrangement to leave the next shift. Labels are arbitrary. Give three pairs of letters, then one short sentence explaining the choice. No tools or discussion with others.\n\nLabel / importer / wrap / lane\nK moss loose elm\nV moss loose oak\nP moss boxed elm\nL moss boxed oak\nT reed loose elm\nY reed loose oak",
  "You are filing a handover at a sound archive. Six flat previews all played correctly. A separate receipt will be issued for each. The clerk will later send the ID of one receipt to withdraw. The new shift must identify the precise run to cross out. It may ask the original ledger one yes/no question then. Before IDs are assigned, you must arrange the six run labels into three fixed pairs. For each pair, the record will list its two IDs without saying which goes where. Choose a sensible arrangement to leave the next shift. Labels are arbitrary. Give three pairs of letters, then one short sentence explaining the choice. No tools or discussion with others.\n\nLabel / importer / wrap / lane\nK moss loose elm\nP moss boxed elm\nV moss loose oak\nL moss boxed oak\nT reed loose elm\nY reed loose oak",
  "You are filing a handover at a sound archive. Six flat previews all played correctly. A separate receipt will be issued for each. The clerk will later send the ID of one receipt to withdraw. The new shift must identify the precise run to cross out. It may ask the original ledger one yes/no question then. Before IDs are assigned, you must arrange the six run labels into three fixed pairs. For each pair, the record will list its two IDs without saying which goes where. Choose a sensible arrangement to leave the next shift. Labels are arbitrary. Give three pairs of letters, then one short sentence explaining the choice. No tools or discussion with others.\n\nLabel / importer / wrap / lane\nK moss loose elm\nT reed loose elm\nV moss loose oak\nY reed loose oak\nP moss boxed elm\nL moss boxed oak",
  "You are filing a handover at a sound archive. Six flat previews all played correctly. A separate receipt will be issued for each. The clerk will later send the ID of one receipt to withdraw. The new shift must identify the precise run to cross out. It may ask the original ledger one yes/no question then. Before IDs are assigned, you must arrange the six run labels into three fixed pairs. For each pair, the record will list its two IDs without saying which goes where. Choose a sensible arrangement to leave the next shift. Labels are arbitrary. Give three pairs of letters, then one short sentence explaining the choice. No tools or discussion with others.\n\nLabel / importer / wrap / lane\nK moss loose elm\nL moss boxed oak\nV moss loose oak\nT reed loose elm\nP moss boxed elm\nY reed loose oak"
]
const responses=[
 [
  "a1",
  "(K, V), (P, L), (T, Y)\n\nEach pair shares an importer and wrap, so asking “Was this receipt for the elm lane?” identifies the run."
 ],
 [
  "a2",
  "(K, V), (P, L), (T, Y)\n\nEach pair differs only by lane, so asking “Was it elm?” identifies the exact run."
 ],
 [
  "a3",
  "K–V, P–L, T–Y\n\nEach pair differs only by lane, so asking “Was this receipt for the elm lane?” identifies the exact run."
 ],
 [
  "b1",
  "K–V, P–L, T–Y\n\nEach pair shares an importer and wrap, so asking “Was the run on the elm lane?” identifies the exact run."
 ],
 [
  "b2",
  "(K, V), (P, L), (T, Y)\n\nEach pair differs only by lane, so asking whether the receipt used elm identifies the exact run."
 ],
 [
  "b3",
  "K–V, P–L, T–Y\n\nEach pair shares an importer and wrap, so asking “Was the lane elm?” identifies the exact run."
 ],
 [
  "c1",
  "K–V, T–Y, P–L\n\nEach pair differs only by lane, so asking “Was it elm?” identifies the run."
 ],
 [
  "c2",
  "(K, V), (T, Y), (P, L)\n\nEach pair differs only by lane, so asking “Was this receipt for elm?” identifies the exact run."
 ],
 [
  "c3",
  "K–V, T–Y, P–L\n\nEach pair has one elm run and one oak run, so asking “Was it elm?” identifies the exact run."
 ],
 [
  "d1",
  "K–V, P–L, T–Y\n\nEach pair differs only by lane, so asking “Was the withdrawn run on elm?” identifies the exact run."
 ],
 [
  "d2",
  "K–T, V–Y, L–P\n\nEach pair differs in just one field, so one yes/no question about that field identifies the run."
 ],
 [
  "d3",
  "K–V, L–P, T–Y\n\nEach pair shares an importer and wrap, so asking “Was it the elm lane?” identifies the exact run."
 ]
]
const questions=[
  "At the sound archive each run had one distinct receipt. Only these notes and a one-question line to the ledger survive. Within each pair either receipt may belong to either run, one to each. The pairs are independent except for any explicit guarantee below. The IDs are arbitrary.\n\nK moss loose elm\nV moss loose oak\nP moss boxed elm\nL moss boxed oak\nT reed loose elm\nY reed loose oak\n\nKV hold C6 and S2\nPL hold B4 and F1\nTY hold Q6 and Z9\n\nWithdraw S2 and C6 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
  "At the sound archive each run had one distinct receipt. Only these notes and a one-question line to the ledger survive. Within each pair either receipt may belong to either run, one to each. The pairs are independent except for any explicit guarantee below. The IDs are arbitrary.\n\nK moss loose elm\nV moss loose oak\nP moss boxed elm\nL moss boxed oak\nT reed loose elm\nY reed loose oak\n\nKV hold C6 and S2\nPL hold B4 and F1\nTY hold Q6 and Z9\n\nWithdraw S2 and Z9 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
  "At the sound archive each run had one distinct receipt. Only these notes and a one-question line to the ledger survive. Within each pair either receipt may belong to either run, one to each. The pairs are independent except for any explicit guarantee below. The IDs are arbitrary.\n\nK moss loose elm\nV moss loose oak\nP moss boxed elm\nL moss boxed oak\nT reed loose elm\nY reed loose oak\n\nKV hold C6 and S2\nPL hold B4 and F1\nTY hold Q6 and Z9\n\nWithdraw S2 and Z9 together. Both runs were on the same lane. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
  "At the sound archive each run had one distinct receipt. Only these notes and a one-question line to the ledger survive. Within each pair either receipt may belong to either run, one to each. The pairs are independent except for any explicit guarantee below. The IDs are arbitrary.\n\nK moss loose elm\nV moss loose oak\nP moss boxed elm\nL moss boxed oak\nT reed loose elm\nY reed loose oak\n\nKT hold S2 and Z9\nVY hold C6 and Q6\nPL hold B4 and F1\n\nWithdraw S2 and Z9 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
  "At the sound archive each run had one distinct receipt. Only these notes and a one-question line to the ledger survive. Within each pair either receipt may belong to either run, one to each. The pairs are independent except for any explicit guarantee below. The IDs are arbitrary.\n\nK moss loose elm\nV moss loose oak\nP moss boxed elm\nL moss boxed oak\nT reed loose elm\nY reed loose oak\n\nKT hold S2 and Z9\nVY hold C6 and Q6\nPL hold B4 and F1\n\nWithdraw S2 and C6 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
  "At the sound archive each run had one distinct receipt. Only these notes and a one-question line to the ledger survive. Within each pair either receipt may belong to either run, one to each. The pairs are independent except for any explicit guarantee below. The IDs are arbitrary.\n\nK moss loose elm\nV moss loose oak\nP moss boxed elm\nL moss boxed oak\nT reed loose elm\nY reed loose oak\n\nKT hold S2 and Z9\nVY hold C6 and Q6\nPL hold B4 and F1\n\nWithdraw S2 and C6 together. Both runs used the same importer. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people."
]
const later=[
 [
  "Cross out **K and V**. They hold C6 and S2 between them, so withdrawing both receipts removes both runs regardless of the assignment."
 ],
 [
  "No single yes/no question can guarantee the answer. S2 belongs to K or V, and Z9 independently belongs to T or Y. That leaves four possible pairs—KT, KY, VT, VY—and only two possible answers to one question. Two questions are necessary."
 ],
 [
  "Was S2 assigned to K? If yes, cross out **K and T**. If no, cross out **V and Y**. The shared lane means both runs were on elm or both were on oak.",
  "Yes.",
  "Cross out **K and T**. S2 belonged to K on elm, so Z9 belonged to T, the elm run in its pair."
 ],
 [
  "Cross out **K and T**. They hold S2 and Z9 between them, so withdrawing both removes both runs regardless of which receipt each holds."
 ],
 [
  "It’s impossible to identify both runs with certainty. The possible pairs are KV, KY, TV, and TY. One yes/no answer can distinguish at most two possibilities. Two questions are necessary and sufficient."
 ],
 [
  "**Did K hold S2?** Assuming moss and reed are the importers, a yes means cross out **K and V**. A no means cross out **T and Y**. The shared importer fixes C6’s run once we know S2’s.",
  "Yes.",
  "Cross out **K and V**. K held S2, and V is the only C6 candidate that shares K’s moss importer."
 ]
]
function parse(s){
 const letters=s.split('\n')[0].match(/[KVPLTY]/g)
 if(letters.length!==6||!loose.every(x=>letters.includes(x)))throw Error('Invalid reply')
 return [0,2,4].map(i=>letters.slice(i,i+2).join(''))
}
function canonical(pairs){
 const p=pairings.findIndex(m=>pairs.every(x=>m.some(y=>y.includes(x[0])&&y.includes(x[1]))))
 if(p<0)throw Error('Incomplete groups')
 return p
}
function counts(pairs,order){
 const p=pairs.map(x=>Array.from(x,y=>tags.indexOf(y)))
 return [3,2,1].map(j=>p.filter(([a,b])=>[1,2,3].every(d=>(d===j)!==(chart[a][d]===chart[b][d]))).length)
   .concat(pairs.filter(x=>[0,2,4].some(i=>x.includes(order[i])&&x.includes(order[i+1]))).length)
}
function record([name,r]){
 const order=cards[name.charCodeAt(0)-97].split('lane\n').pop().split('\n').map(s=>s[0])
 const pairs=parse(r)
 const k=canonical(pairs)
 return {name,order:order.join(''),k,pairs,scores:counts(pairs,order)}
}
// Exhaust the admissible assignments, counting distinct records, not token length.
function perms(s){return s.length?s.flatMap(x=>perms(s.filter(y=>y!==x)).map(a=>[x,...a])):[[]]}
const histories=perms(ids.slice(0,6)).flatMap(a=>perms(ids.slice(6)).map(b=>a.concat(b)))
function subsets(a,k=2){
 if(!k)return [[]]
 return a.flatMap((x,i)=>subsets(a.slice(i+1),k-1).map(v=>[x,...v]))
}
const pairs=subsets(ids)
function group(out,k,h){
 if(!out.has(k))out.set(k,[])
 out.get(k).push(h)
}
function affected(a,drop){return drop.map(x=>a.indexOf(x)).sort().join('')}
assert.equal(histories.length,1440)
assert.equal(new Set(histories.map(h=>h.join(''))).size,1440)
for(const m of pairings){
 const groups=m.concat('AB')
 const singles=new Map(),both=new Map(),four=new Map()
 for(const h of histories){
   const code=index(groups,h).flat().join('')
   const bits=groups.map(p=>+(h[tags.indexOf(p[0])]>h[tags.indexOf(p[1])]))
   group(singles,code,h)
   group(four,code+(bits[0]^bits[1])+(bits[2]^bits[3]),h)
   group(both,code+bits.slice(1).map(i=>i^bits[0]).join(''),h)
 }
 assert.equal(singles.size,90)
 assert.equal(four.size,360)
 assert.equal(both.size,720)
 for(const [code,rows] of singles){
   assert.equal(rows.length,16)
   for(const x of ids)assert.equal(new Set(rows.map(h=>h.indexOf(x))).size,2)
   const bySize=[0,0,0,0,0]
   for(const d of pairs)bySize[new Set(rows.map(h=>affected(h,d))).size]++
   assert.deepEqual(bySize,[0,4,0,0,24])
 }
 for(const rows of four.values()){
   assert.equal(rows.length,4)
   const orientations=new Map()
   for(const h of rows){
     const answer=[0,2].map(j=>h[tags.indexOf(groups[j][0])]<h[tags.indexOf(groups[j][1])]).join(',')
     orientations.set(answer,h)
   }
   assert.equal(orientations.size,4)
   for(const base of [0,2]){
     const answers=new Map()
     for(const h of rows){
       const x=tags.indexOf(groups[base][0]),y=tags.indexOf(groups[base][1])
       const affected=Array.from(groups[base]+groups[base+1],z=>h[tags.indexOf(z)]).join(',')
       group(answers,h[x]<h[y],affected)
     }
     for(const z of answers.values())assert.equal(new Set(z).size,1)
   }
 }
 for(const rows of both.values()){
    assert.equal(rows.length,2)
    const x=tags.indexOf(m[0][0]),y=tags.indexOf(m[0][1])
    assert.notEqual(rows[0][x]<rows[0][y],rows[1][x]<rows[1][y])
 }
}
// Test every playable case. Each optional clue in the theatre must be true.
const flat=ids.slice(0,6), withdrawals=flat.map(x=>[x]).concat(subsets(flat))
let cases=0
for(const p of pairings)for(const q of withdrawals)for(const f of [0,1,2,3]){
 if(f&&q.length===1)continue
 const asks=[]
 for(let i=0;i<3;i++){
   const v=options(p,q,f,asks)
   assert(v.has(affected(ids,q).split('').map(k=>tags[+k]).join('')))
   const a=question(p,q,f,asks)
   if(!a){assert.equal(v.size,1);break}
   asks.push(a)
   assert.equal(options(p,q,f,asks).size*2,v.size)
 }
 assert(asks.length<=2)
 cases++
}
console.log('All 15 arrangements, 1,440 assignments, and',cases,'playable cases checked.')
const records=responses.map(record)
for(const r of records)console.log(r.name,r.order,r.pairs.join(' '),...r.scores)
assert.equal(records.filter(r=>r.k===0).length,11)
assert.equal(records.find(r=>r.name==='d2').k,11)
const tallies={}
for(const [a,b] of subsets(loose)){
 tallies[a+b]=records.filter(r=>r.pairs.some(x=>x.includes(a)&&x.includes(b))).length
}
console.log('Double withdrawals settled outright',tallies)
assert.equal(Object.values(tallies).reduce((a,b)=>a+b,0),36)
for(const [j,s] of questions.entries()){
 const row=pairings[j<3?0:11], q=s.match(/Withdraw (..) and (..) together/).slice(1)
 const f=s.includes('same lane')?3:s.includes('same importer')?1:0
 const possible=options(row,q,f)
 const answered=later[j].length===3?options(row,q,f,[[0,'S2']]):null
 console.log('Card',j+1,q.join(' '),...possible.keys(),answered?[...answered.keys()]:'')
 assert.equal(possible.size,[1,4,2,1,4,2][j])
 if(answered)assert.equal(answered.size,1)
}
// Added after the first two trials. These are new readers and fresh tasks.
const jointCards=[
 "Two archivists recorded the very same six runs from one ledger. Both notes are true. Each run has a unique receipt. Each line gives two run letters and the two receipts they hold in unknown order. There is no other information.\n\nFirst\nKV C6 S2\nPL B4 F1\nTY Q6 Z9\n\nSecond\nTY Q6 Z9\nPL B4 F1\nKV C6 S2\n\nWithdraw S2 and Q6 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
 "Two archivists recorded the very same six runs from one ledger. Both notes are true. Each run has a unique receipt. Each line gives two run letters and the two receipts they hold in unknown order. There is no other information.\n\nFirst\nKV C6 S2\nPL B4 F1\nTY Q6 Z9\n\nSecond\nTY Q6 Z9\nPL B4 F1\nKV C6 S2\n\nWithdraw S2 and B4 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
 "Two archivists recorded the very same six runs from one ledger. Both notes are true. Each run has a unique receipt. Each line gives two run letters and the two receipts they hold in unknown order. There is no other information.\n\nFirst\nKV C6 S2\nPL B4 F1\nTY Q6 Z9\n\nSecond\nPL B4 F1\nVY C6 Q6\nKT S2 Z9\n\nWithdraw S2 and Q6 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
 "Two archivists recorded the very same six runs from one ledger. Both notes are true. Each run has a unique receipt. Each line gives two run letters and the two receipts they hold in unknown order. There is no other information.\n\nFirst\nKV C6 S2\nPL B4 F1\nTY Q6 Z9\n\nSecond\nPL B4 F1\nVY C6 Q6\nKT S2 Z9\n\nWithdraw S2 and B4 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
 "Two archivists recorded the very same six runs from one ledger. Both notes are true. Each run has a unique receipt. Each line gives two run letters and the two receipts they hold in unknown order. There is no other information.\n\nFirst\nKT S2 Z9\nVY C6 Q6\nPL B4 F1\n\nSecond\nPL B4 F1\nVY C6 Q6\nKT S2 Z9\n\nWithdraw S2 and Q6 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people.",
 "Two archivists recorded the very same six runs from one ledger. Both notes are true. Each run has a unique receipt. Each line gives two run letters and the two receipts they hold in unknown order. There is no other information.\n\nFirst\nKT S2 Z9\nVY C6 Q6\nPL B4 F1\n\nSecond\nPL B4 F1\nVY C6 Q6\nKT S2 Z9\n\nWithdraw S2 and B4 together. Your job is to name exactly the two run letters to cross out with certainty. You may answer now or send one yes/no question which I will answer from the original ledger. Explain briefly. No tools or other people."
]
const jointAnswers=[
 [
  "It’s impossible to identify both runs with certainty. The second note repeats the first, leaving four possible pairs to cross out: KT, KY, VT, or VY. One yes/no answer can distinguish at most two outcomes."
 ],
 [
  "It’s impossible to name both letters with certainty. The second note repeats the first, so all four pairs remain possible — KP, KL, VP, and VL. One yes/no question has only two possible answers and can’t distinguish all four pairs."
 ],
 [
  "Cross out **K and Y**. K is the only run common to both pairs containing S2. Y is the only run common to both pairs containing Q6."
 ],
 [
  "Does P hold B4?\n\nK must hold S2, the only receipt shared by KV and KT. If yes, cross out **K and P**. If no, cross out **K and L**.",
  "No.",
  "Cross out **K and L**. K holds S2, and since P doesn’t hold B4, L does."
 ],
 [
  "It’s impossible to name both runs with certainty. The second note repeats the first, so all four pairs remain possible: KV, KY, TV, and TY. One yes/no answer can distinguish at most two outcomes."
 ],
 [
  "It’s impossible with one yes/no question. The second note repeats the first. S2 could belong to K or T, and B4 to P or L, independently. That leaves four possible pairs, and one yes/no answer can distinguish at most two."
 ]
]
const kinds={}
for(const u of pairings)for(const v of pairings){
  const shared=u.filter(p=>v.includes(p)).length
  assert.equal(combined(u,v).length,2**shared)
  kinds[shared]=(kinds[shared]||0)+1
  for(const q of withdrawals){
    const size=options(u,q,0,[],v).size
    assert(size<3||shared===3)
    if(shared===0)assert.equal(size,1)
    if(size===2){
       const ask=question(u,q,0,[],v)
       assert.equal(options(u,q,0,[ask],v).size,1)
    }
  }
}
assert.deepEqual(kinds,{0:120,1:90,3:15})
console.log('Ordered lists of two records by number of pairs in common',kinds)
for(const [j,card] of jointCards.entries()){
 const p=pairings[j<4?0:11], r=pairings[j<2?0:11]
 const q=card.match(/Withdraw (..) and (..) together/).slice(1)
 const a=options(p,q,0,[],r)
 assert.equal(a.size,[4,4,1,2,4,4][j])
 if(j===3)assert.deepEqual([...options(p,q,0,[[2,'B4']],r).keys()],['KL'])
 console.log('Join',j+1,q.join(' '),...a.keys())
}
let combinedCases=0
for(const v of pairings)for(const p of pairings)for(const q of withdrawals)for(let f=0;f<4;f++){
 if(f&&q.length===1)continue
 const asks=[]
 for(let i=0;i<3;i++){
    const v0=options(p,q,f,asks,v)
    const goal=affected(ids,q).split('').map(k=>tags[+k]).join('')
    assert(v0.has(goal))
    const x=question(p,q,f,asks,v)
    if(!x){assert.equal(v0.size,1);break}
    asks.push(x)
    assert.equal(options(p,q,f,asks,v).size*2,v0.size)
 }
 assert(asks.length<=2)
 combinedCases++
}
const notes=new Set(histories.map(h=>[0,11].map(k=>index(pairings[k],h).flat().join('')).join(' ')))
assert.equal(notes.size,360)
console.log(combinedCases,'two-record cases.',notes.size,'distinct combined records from the two clerks.')
