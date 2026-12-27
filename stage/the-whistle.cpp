// The whistle · The Pond.  14, 15 or 16.
// c++ -O3 -std=c++17 the-whistle.cpp -o check
// node the-whistle.cjs --tipped | ./check 14
// Enumerate all minimal sign tables where at least the requested number
// of codes can send a
// personal bit in their singleton masks while all masks are identifiable.
//
// Each code gets 1 or 2 signs on each row, with arbitrary overlaps.
// Deleting a sign can never spoil identification. We can therefore assume
// exactly three signs total on codes that can send a bit, two on the rest.
// We keep separate search cases for the two size-6 masks. Exchanging the
// names of the rows lets us fix the first size-6 mask to use the left row.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Mask = unsigned;
using Count = unsigned long long;

inline int bits(Mask s) { return __builtin_popcount(s); }
inline int first(Mask s) { return __builtin_ctz(s); }
template<class F> inline void each(Mask s, F fn) {
    for (; s; s &= s-1) fn(first(s));
}
struct State {
    // For each unplaced code, which other codes must it avoid on this row?
    Mask left[16]{}, right[16]{};
};
struct Option { Mask signs; int low, high; };
vector<Option> ways[256][2];
Mask pairs[16][16], triples[16][16][16], affected[16][65536];
// pairs[i][j] is the union of all masks containing i and j.
// triples[i][j][k] is the union of all masks containing i, j and k.
// affected[i][S] is the union of pairs[i][j] over j in S.
Mask leftUsers[8], rightUsers[8], leftSigns[16], rightSigns[16];
vector<Mask> masks, sixes;
Count visits[17];
constexpr int order[16]={2,10,3,11,0,8,6,14,4,12,5,13,1,9,7,15};

bool disjoint(Mask codes, Mask *signs) {
    Mask used=0;
    for (; codes; codes &= codes-1) {
        Mask signsHere=signs[first(codes)];
        if (used & signsHere) return false;
        used |= signsHere;
    }
    return true;
}
void printSolution() {
    for (Mask m : masks) assert(disjoint(m,leftSigns) || disjoint(m,rightSigns));
    printf("Single on both bells:");
    for(int i=0; i<16; ++i)
        if(bits(leftSigns[i])+bits(rightSigns[i])==2) printf(" %d",i);
    puts("");
    for (auto row : {leftSigns,rightSigns}) {
        for (int i=0; i<16; ++i) {
            each(row[i], [](int b) {printf("%d",b);});
            printf(" ");
        }
        puts("");
    }
}
inline Mask available(Mask forbidden, Mask *users) {
    Mask free=0;
    for (int b=0; b<8; ++b) if (!(users[b]&forbidden)) free |= 1u<<b;
    return free;
}
// Signs with identical users so far may be exchanged without changing
// any earlier assignment. Select an initial segment within each such class.
inline bool canonical(const Option &o, Mask *preceding) {
    return !preceding[o.low] && !(preceding[o.high] & ~o.signs);
}
inline void forceOpposite(Mask *forbidden, int i, Mask collisions, Mask unplaced) {
    // A collision between i and j forces the opposite row on every mask
    // containing both. For each future k in one of those masks, forbid
    // overlap with exactly the union of masks containing all three.
    each(collisions,[&](int j) {
        each(pairs[i][j] & unplaced,[&](int k) {
            forbidden[k] |= triples[i][j][k];
        });
    });
}

void solve(const State &state, Mask remaining, int misses, int depth) {
    ++visits[depth];
    if (!remaining) { printSolution(); fflush(stdout); return; }

    int i=-1, best=10000;
    Mask canL=0,canR=0;
    int forcedMisses=0;
    for (int v : order) {
        if (!(remaining & (1u<<v))) continue;
        Mask l=available(state.left[v],leftUsers);
        Mask r=available(state.right[v],rightUsers);
        int a=bits(l), b=bits(r);
        if (!a || !b) return;
        if (a==1 && b==1 && ++forcedMisses > misses) return;
        // Twice the number of choices before testing new collisions.
        int rank=a*b*(a+b-2*(misses==0));
        if (rank<best) {i=v; best=rank; canL=l; canR=r;}
        if (depth<4) break;
    }
    Mask prevL[8]{}, prevR[8]{};
    for (int b=0; b<8; ++b) for (int c=0; c<b; ++c) {
        if (leftUsers[b]==leftUsers[c]) prevL[b] |= 1u<<c;
        if (rightUsers[b]==rightUsers[c]) prevR[b] |= 1u<<c;
    }
    Mask bit=1u<<i, rest=remaining^bit;
    for (int doubleL=0; doubleL<=1; ++doubleL) {
        for (const Option &x : ways[canL][doubleL]) {
            if (!canonical(x,prevL)) continue;
            Mask hitL=leftUsers[x.low] | leftUsers[x.high];
            // New collisions on both rows involving i are incompatible
            // precisely when a mask contains the two collision partners.
            Mask allowedR=canR & available(affected[i][hitL],rightUsers);
            for (int doubleR=1-doubleL; doubleR>=0; --doubleR) {
                int nextMisses=misses - (doubleL+doubleR==0);
                if (nextMisses<0) continue;
                for (const Option &y : ways[allowedR][doubleR]) {
                    if (!canonical(y,prevR)) continue;
                    Mask hitR=rightUsers[y.low] | rightUsers[y.high];
                    State next=state;
                    forceOpposite(next.right,i,hitL,rest);
                    forceOpposite(next.left,i,hitR,rest);
                    leftSigns[i]=x.signs; rightSigns[i]=y.signs;
                    each(x.signs,[&](int b){leftUsers[b] |= bit;});
                    each(y.signs,[&](int b){rightUsers[b] |= bit;});
                    solve(next,rest,nextMisses,depth+1);
                    each(x.signs,[&](int b){leftUsers[b] ^= bit;});
                    each(y.signs,[&](int b){rightUsers[b] ^= bit;});
                }
            }
        }
    }
}
int main(int argc,char **argv) {
    if (argc!=2) return 2;
    int goal=atoi(argv[1]);
    if (goal<14 || goal>16) return 2;
    Mask m;
    while (scanf("%x %*d %*s",&m)==1) {
        assert(m>0 && m<65536);
        masks.push_back(m);
        if (bits(m)==6) sixes.push_back(m);
        each(m,[&](int i) {
            each(m,[&](int j) {
                pairs[i][j] |= m;
                each(m,[&](int k){triples[i][j][k] |= m;});
            });
        });
    }
    assert(masks.size()==450 && sixes.size()==2);
    for (Mask a=1; a<256; ++a) for (Mask b=a; b; b=(b-1)&a) {
        if (bits(b)<=2) ways[a][bits(b)-1].push_back({b,first(b),31-__builtin_clz(b)});
    }
    for (int i=0; i<16; ++i) for (Mask s=1; s<65536; ++s)
        affected[i][s]=affected[i][s&(s-1)] | pairs[i][first(s)];

    for (bool same : {false,true}) {
        fill(begin(visits),end(visits),0);
        State start;
        each(sixes[0],[&](int i){start.left[i] |= sixes[0];});
        each(sixes[1],[&](int i){(same?start.left:start.right)[i] |= sixes[1];});
        printf("target %d, %04x on L, %04x on %c\n",goal,sixes[0],sixes[1],same?'L':'R');
        fflush(stdout);
        solve(start,65535,16-goal,0);
        printf("nodes by depth");
        for (auto v : visits) printf(" %llu",v);
        puts("\nFINISHED");
        fflush(stdout);
    }
    puts("All representatives enumerated.");
}
