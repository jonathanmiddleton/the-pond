/*
  g++ -O2 -std=c++17 the-bell-pull.cpp -o the-bell-pull && ./the-bell-pull
  A..R are the most significant through least significant ternary digits.
  Each window option other than "none" must actually alter a digit, so
  each book occurs at most once for any given lamp assignment.
*/
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <utility>
#include <vector>
using namespace std;
using Book = array<int,18>;
constexpr int windows[] = {0,3,14,19,35};
const array<vector<int>,5> beats = {{{24,28,34,56},{3,31,59},{10,14,42,48},{15,19,43,47},{3,31,59}}};
struct Stamp { int w,slot,red,blue; };
vector<Stamp> stamps;
void init() {
  set<int> reds,blues;
  for(int w=0;w<5;w++) for(int t: beats[w]){
    int r=(windows[w]-t+60)%60,b=(windows[w]+t)%60;
    reds.insert(r);
    blues.insert(b);
    stamps.push_back({w,(t<30 || t==59) ? 0 : 1,r,b});
  }
  assert(reds.size()+blues.size()==12 && stamps.size()==18);
  for(auto& s: stamps) {
    s.red=distance(reds.begin(),reds.find(s.red));
    s.blue=reds.size()+distance(blues.begin(),blues.find(s.blue));
  }
}
int encode(const Book& book){
  int result=0;
  for(int d:book) result=3*result+d;
  return result;
}
Book groundTruth(unsigned mask){
  Book b{};
  for(int i=0;i<18;i++) b[i]=((mask>>stamps[i].red)&1)+((mask>>stamps[i].blue)&1);
  return b;
}
// Ternary integer shifts for changing one window in a given half-day.
vector<int> edits(const Book& orig,int slot){
  vector<int> deltas{0};
  for(int w=0;w<5;w++){
    vector<int> indices;
    for(int i=0;i<18;i++) if(stamps[i].slot==slot && stamps[i].w==w) indices.push_back(i);
    int count=1;
    for(size_t i=0;i<indices.size();i++) count*=3;
    for(int value=0;value<count;value++){
      Book b=orig;
      int j=value;
      for(auto i:indices){b[i]=j%3;j/=3;}
      if(b!=orig) deltas.push_back(encode(b)-encode(orig));
    }
  }
  return deltas;
}
// Old lamp order R0,4,26,32,36 B2,6,24,28,34,38,56.
// On the subfamily R54=1-B34 and R42=1-B56 we have U=Y=1.
// S=R36+B56 and Z=1-B56+B28. The possible (T,X) in lexicographic
// order are (0,0),(0,1),(1,0),(1,1),(1,2),(2,1),(2,2).
int ticket(unsigned m){
  auto lamp=[&](int i){return (m>>i)&1;};
  int T=lamp(2)+lamp(6), X=lamp(2)+lamp(10);
  int a=T*3+X;
  if(a>=2)a--;
  if(a>=5)a--;
  return a+7*(lamp(4)*4+lamp(11)*2+lamp(8));
}
using U=uint64_t;
static constexpr int N=56;
static constexpr U ALL=(U(1)<<N)-1;
using G=array<U,N>;
inline U bit(int i){return U(1)<<i;}
#define FOREACH(i,mask) for(U i##tmp=mask,i=0;i##tmp&&(i=__builtin_ctzll(i##tmp),true);i##tmp&=i##tmp-1)
inline int pop(U x){return __builtin_popcountll(x);}
int edges(const G&g){int r=0;for(auto x:g)r+=pop(x);return r/2;}
void add(G&g,int i,int j){g[i]|=bit(j);g[j]|=bit(i);}
void edgeunion(G&g,const G&h){for(int a=0;a<N;a++)g[a]|=h[a];}
U clique(const G&g,U m=ALL,int k=9){
  if(k==1)return m&-m;
  while(pop(m)>=k){
    int i=__builtin_ctzll(m);
    m-=bit(i);
    if(pop(g[i]&m)>=k-1)if(auto c=clique(g,m&g[i],k-1))return bit(i)|c;
  }
  return 0;
}
// C[e] is the union of all prefix graphs containing e. F is the graph
// of inequalities already necessary on BOTH tables.
G F{},C[N][N]{},univ{};
vector<pair<int,int>> E;
bool has(const G& g,int x,int y){return (g[x]&bit(y))!=0;}

// If table A gives u and v the same label, differences from either
// endpoint imply differences from both.
void identify(G& g,int u,int v){
  assert(!has(g,u,v));
  U neighbors=g[u]|g[v];
  FOREACH(w,neighbors){add(g,u,w);add(g,v,w);}
}

// A clique of nine needs nine labels. Also, any two tickets seeing
// the same clique of seven must both use the eighth label.
bool obstruction(const G& g){
  if(clique(g))return true;
  for(int u=0;u<N;u++)for(int v=u+1;v<N;v++)
    if(!has(g,u,v)&&clique(g,g[u]&g[v],7)){
      G test=g;
      identify(test,u,v);
      if(clique(test))return true;
    }
  return false;
}

// If e and f repeat in one table, the other table must serve all
// prefixes containing e or f. So if F + C[e] + C[f] contains a K9,
// repeating e in a table implies separating f in that same table.
bool impossible(int u,int v){
  G required=F,other=F;
  edgeunion(other,C[u][v]);
  if(clique(other))return true;
  for(auto [x,y]:E)if(!has(F,x,y)){
    G test=other;
    edgeunion(test,C[x][y]);
    if(clique(test))add(required,x,y);
  }
  return obstruction(required);
}
void grow(){
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)if(has(univ,i,j))E.emplace_back(i,j);
  for(int round=1;;round++){
    G next=F;
    for(auto [u,v]:E)if(!has(F,u,v)&&impossible(u,v))add(next,u,v);
    cout<<"round "<<round<<", forced edges "<<edges(next)<<"\n";
    if(U witness=clique(next)){
      cout<<"K9";
      FOREACH(a,witness){
        assert((next[a]&witness)==(witness^bit(a)));
        cout<<" "<<a;
      }
      cout<<"\n";
      return;
    }
    if(obstruction(next)){cout<<"forced obstruction after identification\n";return;}
    if(F==next){cout<<"inconclusive\n";return;}
    F=next;
  }
}
int main(int argc,char**argv){
  init();
  int t=argc>1?atoi(argv[1]):47;
  if(t!=47 && t!=48)return 2;
  int n=0;for(auto &w:beats) for(int b:w)n+=b<=t;
  int f=1;for(int i=n;i<18;i++)f*=3;
  vector<pair<int,int>> ids;
  ids.reserve(4096*41*29);
  for(unsigned m=0;m<4096;m++){
    // This obstruction needs only 24 of the possible 56 tickets.
    static const set<int> keep={3,6,9,10,12,13,17,20,23,24,26,27,
                                28,29,31,32,35,38,42,43,45,46,49,52};
    if(!keep.count(ticket(m)))continue;
    auto b=groundTruth(m);
    int id=encode(b);
    auto home=edits(b,0),aft=edits(b,1);
    for(int x:home) for(int y:aft){
      int val=id+x+y;
      Book a;
      for(int i=17;i>=0;i--){a[i]=val%3;val/=3;}
      if(a[8]-a[1]==a[12]-a[15])continue;
      int i=0,prefix=0,suffix=0;
      for(auto &w:beats)for(int bb:w){int& z=bb<=t?prefix:suffix;z=3*z+a[i++];}
      ids.emplace_back(prefix*f+suffix,ticket(m));
    }
  }
  // Sort by prefix and then suffix. Each full book contributes a
  // clique of tickets. Its prefix graph is the union of these cliques.
  sort(ids.begin(),ids.end());
  int num=0;
  for(size_t i=0,j;i<ids.size();i=j){
    G g{};
    for(j=i;j<ids.size()&&ids[j].first/f==ids[i].first/f;){
      size_t k=j;U mask=0;
      for(;j<ids.size()&&ids[j].first==ids[k].first;j++)mask|=bit(ids[j].second);
      assert(size_t(pop(mask))==j-k);
      FOREACH(a,mask)g[a]|=mask^bit(a);
    }
    if(!edges(g))continue;
    num++;
    edgeunion(univ,g);
    for(int a=0;a<N;a++)FOREACH(b,g[a])if(U(a)<b)edgeunion(C[a][b],g);
  }
  cout<<"t="<<t<<" prefixes carrying an edge "<<num<<" edges "<<edges(univ)<<"\n";
  grow();
}
