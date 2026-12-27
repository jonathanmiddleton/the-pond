// The ninth answer · Reed, The Pond. C++17, optimise with -O3.
// Can all pair requests have at most 8 unordered answers?
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <set>
#include <unordered_map>
#include <vector>
using namespace std;

using Six = array<int,6>;
using Three = array<int,3>;
using Graph = int;                 // 15 bits, one per unordered pair of pegs
struct Pair { int a,b; };
vector<Pair> edge;
int bit[6][6];
struct Diagram {
    int near[6]{};                 // possible neighbours of each peg
    vector<Pair> pairs;
};
Diagram book[32768];
vector<Graph> pool[64][64];        // indexed by two 6-bit sets of possible pegs
vector<Six> relabel;
int renamed[720][32768];
int smallest[32768];

int pop(int s) { return __builtin_popcount(s); }
int low(int s) { return __builtin_ctz(s); }
bool enough(int choices,int support) {
    // Seeing i alone must leave at least two places for j.
    // Exactly two implies BOTH places must also be possible for i.
    return pop(choices)>=2 && (!(choices & ~support) || pop(choices)>=3);
}

void prepare(){
    for(int x=0;x<6;x++)for(int y=0;y<x;y++){
        bit[x][y]=bit[y][x]=1<<edge.size();
        edge.push_back({x,y});
    }
    Six p={0,1,2,3,4,5};
    do relabel.push_back(p); while(next_permutation(p.begin(),p.end()));
    for(int g=1;g<32768;g++){
        if(pop(g)>8)continue;
        auto &m=book[g];
        int vertices=0;
        for(auto [x,y]:edge)if(g & bit[x][y]){
            m.near[x]|=1<<y; m.near[y]|=1<<x;
            m.pairs.push_back({x,y});
            vertices|=(1<<x)|(1<<y);
        }
        if(any_of(begin(m.near),end(m.near),[](int t){return pop(t)==1;}))continue;
        for(int s=0;s<64;s++)if(pop(s)>=4)for(int t=0;t<64;t++)if(pop(t)>=4){
            if((s|t)!=vertices)continue;
            bool good=true;
            for(int a=0;a<6;a++){
                if((s>>a&1) && !enough(m.near[a]&t,s))good=false;
                if((t>>a&1) && !enough(m.near[a]&s,t))good=false;
            }
            for(auto [x,y]:m.pairs)
                if(!((s>>x&1)&&(t>>y&1))&&!((s>>y&1)&&(t>>x&1)))good=false;
            if(good)pool[s][t].push_back(g);
        }
        smallest[g]=g;
        for(int i=0;i<720;i++){
            int h=0;
            for(auto [x,y]:m.pairs)h|=bit[relabel[i][x]][relabel[i][y]];
            renamed[i][g]=h;
            smallest[g]=min(smallest[g],h);
        }
    }
}

// A partial table for three or four named socks. An actual washing must
// restrict to one of the injective placements consistent with the table.
template<int n>
bool fits(array<int,n> S, array<array<int,n>,n> g){
    int x[n]{};
    int solo[n][6][n]{};
    int duo[n][n][15][n]{};
    auto place=[&](auto &&self,int i,int free)->void{
        if(i==n){
            for(int a=0;a<n;a++)for(int k=0;k<n;k++)
                solo[a][x[a]][k]|=1<<x[k];
            for(int a=0;a<n;a++)for(int b=0;b<a;b++){
                int edgeID=low(bit[x[a]][x[b]]);
                for(int k=0;k<n;k++)duo[a][b][edgeID][k]|=1<<x[k];
            }
            return;
        }
        int tryHere=free & S[i];
        for(int j=0;j<i;j++)tryHere&=book[g[i][j]].near[x[j]];
        for(;tryHere;tryHere&=tryHere-1){
            x[i]=low(tryHere);
            self(self,i+1,free ^ (1<<x[i]));
        }
    };
    place(place,0,63);
    for(int i=0;i<n;i++){
        for(int w=S[i];w;w&=w-1)for(int k=0;k<n;k++)
            if(i!=k && !enough(solo[i][low(w)][k],S[i]))return false;
        for(int j=0;j<i;j++)for(int w=g[i][j];w;w&=w-1)for(int k=0;k<n;k++)
            if(i!=k && j!=k && pop(duo[i][j][low(w)][k])<2)return false;
    }
    return true;
}

// Fast necessary test before listing actual placements.
bool room(Graph ij,Graph ik,Graph jk,int S){
    for(auto [x,y]:book[ij].pairs){
        int u=book[ik].near[x]&book[jk].near[y];
        int v=book[ik].near[y]&book[jk].near[x];
        int w=(u|v)&S;
        if(!(w&(w-1)))return false;
    }
    return true;
}
bool triangle(int i,int j,int k,int x,int y,int z){
    if(!room(x,y,z,k)||!room(y,x,z,j)||!room(z,x,y,i))return false;
    return fits<3>({i,j,k},{{{0,0,0},{x,0,0},{y,z,0}}});
}

// Possible diagrams on jk given ij and ik. Each key uses 48 bits.
unordered_map<long long, vector<int>> cache;
int toSmall[32768],inverseID[720];
const vector<int>& third(int i,int j,int k,Graph x,Graph y){
    long long key=((((i*64LL+j)*64+k)*32768+x)*32768+y);
    auto [it,created]=cache.try_emplace(key);
    auto &out=it->second;
    if(!created)return out;
    if(i==63 && j==63 && k==63 && x!=smallest[x]){
        int r=toSmall[x];
        for(auto z:third(i,j,k,smallest[x],renamed[r][y]))
            out.push_back(renamed[inverseID[r]][z]);
    }else{
        for(int z:pool[j][k])if(triangle(i,j,k,x,y,z))out.push_back(z);
    }
    return out;
}

struct Search {
    int i,j,k,l,m;
    bool full;
    long long triples=0,fours=0;
    vector<Three> extend(int x,int y,int z,int s){
        vector<Three> out;
        for(int a:pool[i][s]){
            if(full&&smallest[a]<x)continue;
            const auto &L=third(i,j,s,x,a);
            if(L.empty())continue;
            const auto &M=third(i,k,s,y,a);
            for(int b:L)for(int c:M){
                if(full && (smallest[b]<x || smallest[c]<x))continue;
                if(!triangle(j,k,s,z,b,c))continue;
                if(fits<4>({i,j,k,s},{{{0},{x},{y,z},{a,b,c}}})){
                    out.push_back({a,b,c});
                    ++fours;
                }
            }
        }
        return out;
    }
    void test(const vector<int> &symmetry){
        for(int x:pool[i][j]){
            vector<int> keep;
            bool skip=false;
            for(int r:symmetry){
                if(renamed[r][x]<x){skip=true;break;}
                if(renamed[r][x]==x)keep.push_back(r);
            }
            if(skip)continue;
            for(int y:pool[i][k])for(int z:third(i,j,k,x,y)){
                // With six full supports, start at any pair whose smallest
                // relabelled diagram is minimal, then order its endpoints.
                if(full && (smallest[y]<x || smallest[z]<x || y>z))continue;
                auto earlier=[&](int r){
                    int t=renamed[r][y];
                    return t<y || (t==y && renamed[r][z]<z);
                };
                if(any_of(keep.begin(),keep.end(),earlier))continue;
                ++triples;
                auto L=extend(x,y,z,l);
                if(L.empty())continue;
                auto M=l==m?L:extend(x,y,z,m);
                for(auto a:L)for(auto b:M){
                    if(l==m && a>b)continue;
                    // For a fifth name we only need to check the three new triangles.
                    for(int h:third(i,l,m,a[0],b[0])){
                        if(full&&smallest[h]<x)continue;
                        if(triangle(j,l,m,a[1],b[1],h)&&triangle(k,l,m,a[2],b[2],h)){
                            cout<<"Possible extension. No proof.\n";
                            exit(1);
                        }
                    }
                }
            }
        }
    }
};

int relabelSet(int t,int r){
    int v=0;
    for(;t;t&=t-1)v|=1<<relabel[r][low(t)];
    return v;
}
set<Six> seen;
int cases=0;
void enumerate(Six s={},int n=0){
    if(n<6){
        for(int t=n?s[n-1]:0;t<64;t++){
            if(pop(t)<4)continue;
            // Renaming pegs makes any smallest set an initial segment.
            if(!n && t!=15 && t!=31 && t!=63)continue;
            bool allowed=true;
            for(int a=0;a<n;a++){
                if(pool[t][s[a]].empty())allowed=false;
                for(int b=0;b<a;b++)if((t|s[a]|s[b])!=63)allowed=false;
            }
            if(allowed){s[n]=t;enumerate(s,n+1);}
        }
        return;
    }
    if(seen.count(s))return;
    vector<int> preserve;
    for(int r=0;r<720;r++){
        Six u;
        for(int a=0;a<6;a++)u[a]=relabelSet(s[a],r);
        if(u==s)preserve.push_back(r);
        sort(u.begin(),u.end());
        seen.insert(u);
    }
    auto [i,j,k,l,m,h]=s;
    Search job{i,j,k,l,m,i==63};
    job.test(preserve);
    for(int t:s)cout<<t<<" ";
    cout<<"| "<<job.triples<<" triangles, "<<job.fours<<" fourth-name choices, zero fifth-name choices"<<endl;
    ++cases;
    cache.clear();
}
int main(){
    prepare();
    for(int r=0;r<720;r++){
        Six rev;
        for(int i=0;i<6;i++)rev[relabel[r][i]]=i;
        inverseID[r]=lower_bound(relabel.begin(),relabel.end(),rev)-relabel.begin();
        for(int x:pool[63][63])if(renamed[r][x]==smallest[x])toSmall[x]=r;
    }
    enumerate();
    cout<<cases<<" support patterns checked. Eight answers are insufficient.\n";
}
