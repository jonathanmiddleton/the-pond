// Turn the cloth · The Pond
// Hole xy means x steps right and y down from the top left, as seen from the front.
// Every word gives one stitch on the face. Join the words on the reverse.
const scripts=[
  [
    "1100 0112 1122 2110 1102 0110 2011 1221",
    "1100 1021 1122 1201 1120 1001 1102 1221"
  ],
  [
    "1100 0112 1122 2110 1102 1221 2011 1001",
    "1100 1021 1122 1201 1102 1221 1120 1001"
  ],
  [
    "1100 0112 1122 2110 1102 0110 1120 2112",
    "1100 1021 1122 1201 0211 0110 2011 2112"
  ]
]
const routes=scripts.map(pair=>pair.map(s=>s.split(' ').map(w=>[...w].map(Number))))
function sew(image){
  const cols=image[0].length,rows=image.length
  const front=[],back=[],tiles=[]
  for(let j=0;j<rows;j++){
    const sign=j%2?-1:1
    for(let k=0;k<cols;k++){
      const i=j%2?cols-1-k:k
      const d=k===cols-1?2:j%2
      // The audience turns the cloth about a vertical axis.
      const u=cols-1-i,v=j
      const bit=Number(image[v][u]==='#')
      for(const [a,b,c,e] of routes[d][bit]){
        const x=2*i+a,y=2*j+b
        if(front.length){
           const f=front[front.length-1]
           back.push([f[2],f[3],x,y])
        }
        front.push([x,y,2*i+c,2*j+e])
      }
      tiles.push({i,j,u,v,d,bit})
    }
  }
  return {front,back,cols,rows,tiles}
}
function readCloth({cols,rows,back}){
  const spans=new Set()
  for(const [a,b,c,d] of back)spans.add([a+c,b+d].join())
  const has=(x,y)=>spans.has([x,y].join())
  return Array.from({length:rows},(_,j)=>Array.from({length:cols},(_,i)=>{
    const x=4*(cols-1-i)+2,y=4*j+2
    const h=has(x-1,y)&&has(x+1,y),v=has(x,y-1)&&has(x,y+1)
    if(h===v)throw Error('Ambiguous stitches')
    return h?'#':'.'
  }).join(''))
}
const fish=[
  "...............",
  "......###......",
  "..#..######....",
  "..###########..",
  "...########.#..",
  "..###########..",
  "..#..######....",
  "......##.......",
  "..............."
]
const cup=[
  ".....#..#......",
  "....#..#.......",
  ".....#..#......",
  "...#######.....",
  "...#######.#...",
  "...########....",
  "....#####......",
  "..##########...",
  "..............."
]
const heart=[
  "...............",
  "...###...###...",
  "..#####.#####..",
  "..###########..",
  "...#########...",
  "....#######....",
  ".....#####.....",
  ".......#.......",
  "..............."
]
if(typeof module!=='undefined')module.exports={routes,sew,readCloth,fish,cup,heart}

// Run node turn-the-cloth.cjs to check both sides, including every small picture.
if(typeof module!=='undefined'&&require.main===module){
 const assert=require('node:assert/strict')
 function test(picture){
   const plan=sew(picture),{cols,rows,front,back}=plan
   const cells=new Map()
   assert.equal(front.length,8*cols*rows)
   assert.equal(back.length,front.length-1)
   for(let i=0;i<front.length;i++){
     let [a,b,c,d]=front[i]
     assert.equal(Math.abs(a-c),1);assert.equal(Math.abs(b-d),1)
     const x=Math.min(a,c),y=Math.min(b,d)
     assert(x>=0&&y>=0&&x<cols*2&&y<rows*2)
     const tag=[x,y].join()
     const layer=(a-c)*(b-d)>0?1:2
     assert.equal(cells.get(tag)||0,layer-1)
     cells.set(tag,layer)
     if(i===0)continue
     const [, ,m,n]=front[i-1]
     assert.deepEqual(back[i-1],[m,n,a,b])
     assert.equal(Math.abs(m-a)+Math.abs(n-b),1)
   }
   assert.equal(cells.size,4*cols*rows)
   assert([...cells.values()].every(v=>v===2))
   assert.deepEqual(front[0].slice(0,2),[1,1])
   assert.deepEqual(front.at(-1).slice(-2),[rows%2?2*cols-1:1,2*rows])
   assert.deepEqual(readCloth({cols,rows,back}),picture)
 }
 for(const [w,h] of [[1,1],[4,1],[1,4],[3,3],[3,4],[4,3]]){
    for(let z=0;z<2**(w*h);z++){
      test(Array.from({length:h},(_,y)=>Array.from({length:w},(_,x)=>z>>(x+y*w)&1?'#':'.').join('')))
    }
    console.log(w,h,2**(w*h),'pictures')
 }
 for(const picture of [cup,fish,heart,Array(9).fill('#'.repeat(15)),Array(9).fill('.'.repeat(15))])test(picture)
 console.log('Five 15 by 9 pictures checked.')
}
