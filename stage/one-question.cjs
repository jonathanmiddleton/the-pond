// Ask the first.  Run with Node 18+ and no packages.
'use strict'
const assert = require('node:assert/strict')

// Entries are indexed by piles from left to right. Signs are constants.
// Lower-case letters copy a visitor and capitals reverse the answer.
const rules = [
  "00011- 00110+ 01100- 11000+",
  "00021+ 00120- 01110a 02100+ 12000-",
  "00032+ 00131B 00230- 01121b 01220+ 02210- 03200+ 12110b 13100B 23000-",
  "00043+ 00142- 00241+ 00340- 01132- 01231+ 01330C 02221+ 02320c 03310C 04300+ 12121C 12220- 13210- 14200- 23110+ 24100+ 34000-",
  "00044- 00143+ 00242d 00341- 00440+ 01133- 01232D 01331+ 01430d 02222+ 02321- 02420D 03311+ 03410d 04400+ 11132- 11231- 11330- 12122+ 12221A 12320+ 13211+ 13310- 14300D 22121- 22220- 23111+ 23210D 24200d 33110+ 34100- 44000+"
]
const times = [2, 3, 5, 7, 8]

// Count landings only. Positions on this line have the same labels
// throughout. The third site from the left is always home.
function walks(width) {
  const groups = new Map()
  const seen = new Set()
  function visit(p, counts, piles, route) {
    if (route.length === 11) {
      const beach = piles[11] + '@' + p
      if (!groups.has(beach)) groups.set(beach, [])
      groups.get(beach).push({route, piles, beach})
      assert(!seen.has(route))
      seen.add(route)
      return
    }
    for (const delta of [-1, 1]) {
      const q = p + delta
      if (q < 0 || q >= width) continue
      const copy = counts.slice()
      copy[q]++
      visit(q, copy, piles.concat(copy.join('')), route + (delta < 0 ? 'L' : 'R'))
    }
  }
  visit(2, Array(width).fill(0), [''], '')
  const rows = [...groups.values()]
  assert.equal(Math.max(...rows.map(g => g.length)), 18)
  console.log(width, 'places,', seen.size, 'walks,', rows.length, 'final observations')
  return rows
}

function sixCards(groups) {
  // Restrict the Kitchen cards on the eleven-ring to -2 through +3.
  const cards = [[1,[1]], [3,[0,1]], [5,[-2,2]], [6,[1]], [7,[-1,0,3]], [8,[-2,2]]]
  const mail = new Set()
  for (const {piles,beach} of groups.flat()) {
    const ticket = cards.map(([t,labels]) =>
      labels.reduce((s,j) => s+Number(piles[t][j+2] || 0),0) % 2
    ).join('')
    assert(!mail.has(beach + '/' + ticket))
    mail.add(beach + '/' + ticket)
  }
  assert.equal(mail.size,793)
  console.log('Six simple cards decode all 793.')
}

function replay(groups) {
  const books = rules.map(s => new Map(s.split(' ').map(k => [k.slice(0,5), k[5]])))
  const seen = new Set()
  const first = new Set()
  let calls = 0
  for (const {piles, route, beach} of groups.flat()) {
    const bits = []
    for (const [i, step] of times.entries()) {
      const h = piles[step]
      const mark = books[i].get(h)
      assert(mark && /^[+a-dA-D-]$/.test(mark))
      if ('+-'.includes(mark)) {
        bits.push(Number(mark === '+'))
      } else {
        const from = 'abcd'.indexOf(mark.toLowerCase())
        if (i === 4 && h === '12221') {
          assert.equal(from, 0)
          calls++
          first.add(route.slice(0,8))
        } else assert.equal(from, i - 1)
        bits.push(bits[from] ^ Number(mark === mark.toUpperCase()))
      }
    }
    const message = beach + '/' + bits.join('')
    assert(!seen.has(message))
    seen.add(message)
  }
  assert.deepEqual([seen.size, calls, first.size], [486, 24, 6])
  console.log('All 486 decoded. Asked the first on 24 walks with 6 different prefixes.')
}

function *calendars(prefix = []) {
  if (prefix.length === 5) {
    yield prefix
    return
  }
  for (let x = prefix.at(-1) || 1; x <= 10; x++) yield *calendars([...prefix, x])
}

// Keep pairs with a common final observation. Label each by the last
// visitor who can see a difference before hearing anyone. All later
// answers will coincide if the transcripts still agree at that point.
function prepare(groups, visits) {
  const views = visits.map(() => new Map())
  const pairs = []
  for (const g of groups) {
    if (g.length < 2) continue
    const rows = g.map(w => visits.map((t,i) => {
      const ids = views[i]
      const h = w.piles[t]
      if (!ids.has(h)) ids.set(h, ids.size)
      return ids.get(h)
    }))
    for (const [n, a] of rows.entries()) for (const b of rows.slice(0,n)) {
      let j = 4
      while (j >= 0 && a[j] === b[j]) j--
      if (j < 0) return null
      pairs.push([a, b, j, 0])
    }
  }
  return {pairs, views}
}

// At each pile view choose ONE Boolean function of a single earlier
// answer. Bits 0 and 1 of a mask allow constants. Each other pair allows
// one earlier answer and its complement. The answer inspected is private.
// Index 0 in a transcript integer is the most recent wave.
function masks(i, allowed) {
  return Array.from({length: 1 << i}, (_, transcript) => {
    const answers = [1,2]
    for (let j = 0; j < i; j++) if ((allowed >> j) & 1) {
      const x = (transcript >> j) & 1
      answers[x] |= 4 << (2*j)
      answers[1-x] |= 8 << (2*j)
    }
    return answers
  })
}

function possible({pairs, views}, allowed) {
  const options = allowed.map((v,i) => masks(i,v))
  function visit(i, remaining) {
    if (!remaining.length) return true
    const count = 1 << i
    const size = views[i].size * count
    const edges = []
    const later = []
    const weight = new Int32Array(size)
    for (const row of remaining) {
      const [a, b, last, transcript] = row
      const u = a[i]*count + transcript
      const v = b[i]*count + transcript
      edges[u] ??= []
      edges[v] ??= []
      weight[u]++
      weight[v]++
      if (last === i) {
        edges[u].push(v)
        edges[v].push(u)
      } else later.push([u,v,row])
    }
    // Last chances require opposite answers. Colour the graph or fail.
    const side = new Int8Array(size).fill(-1)
    const blocks = []
    for (let u = 0; u < size; u++) if (edges[u] && side[u] < 0) {
      const block = [u]
      let mass = 0
      side[u] = 0
      for (const v of block) {
        mass += weight[v]
        for (const w of edges[v]) {
          if (side[w] < 0) {
            side[w] = 1 - side[v]
            block.push(w)
          } else if (side[w] === side[v]) return false
        }
      }
      blocks.push({block, mass, ready: []})
    }
    blocks.sort((a,b) => b.mass - a.mass)
    const index = new Int32Array(size)
    blocks.forEach(({block},j) => { for (const u of block) index[u] = j })
    for (const row of later) {
      const [u,v] = row
      blocks[Math.max(index[u], index[v])].ready.push(row)
    }
    // A view may have vertices with DIFFERENT earlier transcripts.
    // Intersect its mask across all such vertices, even on the last visit.
    const menu = new Int32Array(views[i].size).fill(-1)
    const answer = new Int8Array(size)
    const undo = [], child = []
    function assign(j) {
      if (j === blocks.length) return visit(i+1,child)
      const {block,ready} = blocks[j]
      // Complementing this entire wave and relabelling it wherever it
      // is heard preserves feasibility. Fix one block's orientation.
      for (let flip = 0; flip < (j ? 2 : 1); flip++) {
        const old = undo.length, n = child.length
        let ok = true
        for (const v of block) {
          const h = v >> i, transcript = v & (count-1)
          answer[v] = side[v] ^ flip
          undo.push(h, menu[h])
          menu[h] &= options[i][transcript][answer[v]]
          if (!menu[h]) { ok = false; break }
        }
        if (ok) {
          for (const [u,v,[a,b,last,t]] of ready) {
            if (answer[u] === answer[v]) child.push([a,b,last,2*t+answer[u]])
          }
          // Any solution for the whole set must work on a subset.
          if (j+1 === blocks.length || n === child.length ||
              child.length < 3 || i < 1 || visit(i+1,child)) {
            if (assign(j+1)) return true
          }
          child.length = n
        }
        while (undo.length > old) {
          const before = undo.pop()
          menu[undo.pop()] = before
        }
      }
      return false
    }
    return assign(0)
  }
  return visit(0,pairs)
}

function check(groups, fixed) {
  let total = 0, possibleViews = 0, trials = 0
  for (const times of calendars()) {
    total++
    const task = prepare(groups,times)
    if (!task) continue
    possibleViews++
    if (fixed) {
      // Predetermine the identity separately for each visitor.
      for (const x of [1,2]) for (const y of [1,2,4]) for (const z of [1,2,4,8]) {
        assert(!possible(task,[0,1,x,y,z]))
        trials++
      }
    } else {
      // Every earlier index is available. Choice depends on the piles.
      assert(!possible(task,[0,1,3,7,15]))
      trials++
    }
  }
  assert.deepEqual([total,possibleViews,trials], [2002,20,fixed ? 480 : 20])
  console.log(total, 'calendars,', possibleViews, 'survive the view test,',
              trials, fixed ? 'fixed' : 'adaptive', 'cases ruled out')
}

if (require.main === module) {
  const five = walks(5), six = walks(6)
  replay(five)
  sixCards(six)
  assert(possible(prepare(five,times), [0,1,1,1,9]))
  check(five,true)
  check(six,false)
  // The obstruction persists with at most one step on the sixth site.
  const once = six.filter(g => Number(g[0].piles[11][5]) <= 1)
  console.log('At most once on the sixth site,', once.flat().length, 'walks')
  check(once,false)
}
