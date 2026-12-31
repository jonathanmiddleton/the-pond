// The last lodger. Reed, The Pond. C++20 with unsigned __int128.
// Feed the output of the-street.py on standard input. Optional argument
// names a new text file for the list of orbits. See the-last-lodger.md.
// Walk the graph by intersecting the local cone at each corner with its remaining walls.
#include <algorithm>
#include <functional>
#include <cstdio>
#include <numeric>
#include <vector>
#include <array>
#include <unordered_map>
#include <fstream>
#include <iostream>
#include <cstdint>
#include <bit>
#include <ctime>
#include <stdexcept>
#include <map>
#include <string>
using namespace std;
using msk=__uint128_t;
using ll=long long;
using ul=uint64_t;
constexpr int M=98,S=336,F=(1<<14)-1;
using line=array<int,M>;
using vec=array<int,28>;
using board=array<vec,M>;
int countmsk(msk a){return popcount((ul)a)+popcount((ul)(a>>64));}
int nextbit(msk a){return (ul)a?countr_zero((ul)a):64+countr_zero((ul)(a>>64));}
constexpr msk bit(int i){return msk(1)<<i;}
void test(bool ok,const char *msg="test"){if(!ok)throw runtime_error(msg);}
struct hashfunc{
  size_t operator()(msk z)const{
     ul x=(ul)(z>>64)*0xD6E8FEB86659FD93ULL+(ul)z;
     x^=x>>31;x*=0x9FB21C651E98DF25ULL;x^=x>>26;
     return x;
  }
};
board W;
int perm[S][M];
msk sub[S][14][128];
vector<int> ties[F+1];
inline int image14(int s,int q){
    return (int)(sub[s][0][q&127]|sub[s][1][q>>7]);
}
void init(){
 for(int i=0;i<M;++i)for(int& x:W[i]){cin>>x;test(cin.good()&&x>=-20&&x<=20,"row");}
 for(int s=0;s<S;++s){
    for(int& z:perm[s]){cin>>z;test(cin.good()&&0<=z&&z<M,"permutation");}
    for(int j=0;j<14;++j)for(int k=1;k<128;++k)
        sub[s][j][k]=sub[s][j][k&(k-1)]|bit(perm[s][7*j+countr_zero(unsigned(k))]);
 }
 for(int q=0;q<=F;++q){
    int best=F;
    for(int i=0;i<S;++i){
        int s=image14(i,q);
        if(s<best){best=s;ties[q].clear();}
        if(s==best)ties[q].push_back(i);
    }
 }
}
msk canonical(msk u){
 int q=(int)(u&F);
 int second=(int)(u>>14)&F;
 const auto& v=ties[q];
 int best=F+1;
 msk key=~msk(0);
 for(int s:v){
    int now=image14(s,second);
    if(now>best)continue;
    if(now<best){best=now;key=~msk(0);}
    msk z=0;
    for(int j=4;j<14;++j)z|=sub[s][j][int(u>>(7*j))&127];
    key=min(z,key);
 }
 return key+(best<<14)+image14(v.front(),q);
}
msk first(){
 msk act=0;
 for(int i=0;i<M;++i){
    int x;cin>>x;test(cin.good());if(x)act|=bit(i);
 }
 return canonical(act);
}
int forPivot(ll v){
    if(v>1000000000||v<-1000000000)throw runtime_error("minor too large");
    return int(v);
}
ll nodes,edges,proposed,checks,stopped,biggest;
int maxd;
map<int,ll> byN,byZ;
int best;
struct ray {
 line x;
 msk support;
};
void reduce(line &a){
 int g=0;
 for(int x:a){g=gcd(x,g);if(g==1)return;}
 test(g>0,"zero");
 for(int& x:a)x/=g;
}
void interp(ray &to,const ray&pos,const ray&neg,int j){
 int a=pos.x[j],b=-neg.x[j];
 test(a>0&&b>0);
 int g=gcd(a,b);a/=g;b/=g;
 array<ll,M> y;
 ll t=0;
 for(int r=0;r<M;++r){
    y[r]=ll(b)*pos.x[r]+ll(a)*neg.x[r];
    if(t!=1)t=gcd(t,y[r]);
 }
 test(t>0);
 for(int r=0;r<M;++r)to.x[r]=forPivot(y[r]/t);
 to.support=pos.support|neg.support;
}
// An index of the supports of the current extreme directions.
// A node stores the intersection of all supports below it.
struct Node{
    msk shared;
    int lo, hi;
    int left, right;
};
struct Tag{
    msk val; int id;
};
struct Tree{
    vector<Node> data;
    vector<Tag> s;
    int build(int lo,int hi){
        msk all=~msk(0),any=0;
        for(int i=lo;i<hi;i++){all&=s[i].val;any|=s[i].val;}
        int at=data.size();
        data.push_back({all,lo,hi,-1,-1});
        if(hi-lo<=12)return at;
        // Among a sample of the possible splits, take the most balanced.
        int by=0;msk split=0;
        int size=hi-lo;
        int sample=min(size,48);
        for(msk m=any^all;m;m&=m-1){
            msk b=m&-m;int yes=0;
            for(int i=0;i<sample;i++)yes+=bool(s[lo+i*(size/sample)].val&b);
            int score=min(yes,sample-yes);
            if(!split||score>by){by=score;split=b;}
            if(score==sample/2)break;
        }
        test(split!=0,"duplicate ray");
        int mid=partition(s.begin()+lo,s.begin()+hi,[&](Tag a){return bool(a.val&split);})-s.begin();
        test(mid>lo&&mid<hi);
        int l=build(lo,mid),r=build(mid,hi);data[at].left=l;data[at].right=r;
        return at;
    }
    bool other(msk forbid,int a,int b,int where=0)const{
        auto &n=data[where];
        if(n.shared&forbid)return false;
        if(n.left>=0)return other(forbid,a,b,n.left)||other(forbid,a,b,n.right);
        for(int k=n.lo;k<n.hi;++k){
           const Tag &q=s[k];
           if(!(q.val&forbid)&&q.id!=a&&q.id!=b)return true;
        }
        return false;
    }
};
struct Split{
    const vector<ray> &old;
    vector<ray> &now;
    int j,lim,maxs;
    Tree all,pos,neg;
    Split(const vector<ray>& w,vector<ray>& n,int idx,int lim,int maxs)
       :old(w),now(n),j(idx),lim(lim),maxs(maxs){
        for(int i=0;i<int(w.size());++i){
            Tag t{w[i].support,i};
            all.s.push_back(t);
            if(w[i].x[j]>0)pos.s.push_back(t);
            if(w[i].x[j]<0)neg.s.push_back(t);
        }
    }
    bool visit(int left,int right){
        auto &a=pos.data[left], &b=neg.data[right];
        msk both=a.shared|b.shared;
        int cnt=countmsk(both);
        if(cnt>maxs)return true;
        // Visit both children of the larger group.
        if(a.left>=0&&(b.left<0||a.hi-a.lo>=b.hi-b.lo))
            return visit(a.left,right)&&visit(a.right,right);
        if(b.left>=0)return visit(left,b.left)&&visit(left,b.right);
        for(int k=a.lo;k<a.hi;++k){
            auto u=pos.s[k];
            if(countmsk(u.val|b.shared)>maxs)continue;
            for(int l=b.lo;l<b.hi;++l){
               auto v=neg.s[l];
               msk w=u.val|v.val;
               ++proposed;
               if(countmsk(w)>maxs)continue;
               ++checks;
               // A direction with exactly 26 zeros has independent zeros.
               // With 25 still shared, no third direction can fit.
               if(countmsk(u.val)<maxs-1&&countmsk(v.val)<maxs-1&&all.other(~w,u.id,v.id))continue;
               now.emplace_back();
               interp(now.back(),old[u.id],old[v.id],j);
               if(int(now.size())>lim)return false;
            }
        }
        return true;
    }
    bool go(){
        if(pos.s.empty()||neg.s.empty())return true;
        all.build(0,all.s.size());
        pos.build(0,pos.s.size());
        neg.build(0,neg.s.size());
        return visit(0,0);
    }
};
// Reduce 27 independent tight rows with the total held constant.
struct Corner{
 msk active,basis;
 board a;
 int d;
 int pin[28];
 int n;
 line value;
 void locate(msk u){
    active=u; basis=0;
    d=1;
    a=W;
    int free=((1u<<28)-2);
    msk rest=active;
    while(free){
       test(rest!=0,"rank");
       int i=nextbit(rest);
       rest&=rest-1;
       const vec& p=a[i];int j=-1;
       for(unsigned alt=free;alt;alt&=alt-1){
          int k=countr_zero(alt);
          if(p[k]){j=k;break;}
       }
       if(j==-1)continue;
       int old=d;d=abs(p[j]);
       int e=p[j]>0?1:-1;
       free^=1<<j;pin[j]=i;
       for(int r=0;r<M;++r)if(r!=i){
          auto& row=a[r];
          int q=row[j]*e;
          if(!q&&d==old)continue;
          for(int k=0;k<28;++k)if(k!=j){
             ll v=ll(row[k])*d-ll(q)*p[k];
             test(v%old==0,"pivot");
             row[k]=forPivot(v/old);
          }
          row[j]=q;
       }
       a[i].fill(0);a[i][j]=d;basis|=bit(i);
    }
    for(int r=0;r<M;++r){
       test(a[r][0]>=0&&((a[r][0]==0)==bool(active&bit(r))),"active");
       value[r]=a[r][0];
    }
    maxd=max(maxd,d);
    reduce(value);
    n=forPivot(accumulate(value.begin(),value.begin()+14,0LL));
    test(n>0&&d%n==0,"n");
 }
 bool directions(vector<ray>& ways,int limit){
    ways.clear();ways.resize(27);
    for(int j=1;j<=27;++j){
       ray &y=ways[j-1];
       for(int i=0;i<M;++i)y.x[i]=a[i][j];
       y.support=bit(pin[j]);reduce(y.x);
    }
    msk left=active^basis;
    int added=0;
    while(left){
       // choose a row making few opposing pairs
       int which=-1;ll lo=-1;
       for(msk rest=left;rest;rest&=rest-1){
          int r=nextbit(rest),p=0,q=0;
          for(auto& w:ways){p+=w.x[r]>0;q+=w.x[r]<0;}
          test(p>0,"no interior");
          ll work=ll(p)*q;
          if(lo<0||work<lo){lo=work;which=r;}
          if(!work)break;
       }
       int j=which;
       left^=bit(j);
       vector<int> pos,neg,keep;
       for(int i=0;i<int(ways.size());++i){
           int s=ways[i].x[j];
           if(s>0)pos.push_back(i);
           if(s<0)neg.push_back(i);
           else keep.push_back(i);
       }
       vector<ray> now;now.reserve(keep.size()+min(2*ways.size(),pos.size()*neg.size()));
       if(!Split(ways,now,j,limit,2+added).go())return false;
       for(int i:keep){
          if(ways[i].x[j]>0)ways[i].support|=bit(j);
          now.push_back(ways[i]);
       }
       if(int(now.size())>limit)return false;
       ways.swap(now);
       ++added;
    }
    return true;
 }
};

msk along(const Corner& b, const ray& e,int* nights=nullptr){
  msk extra=0;
  int u=0,v=0;
  for(int j=0;j<M;++j)if(e.x[j]<0){
     int p=b.value[j],q=-e.x[j];
     test(p>0,"outwards");
     ll val=ll(p)*v-ll(q)*u;
     if(!v||val<0){
        u=p;v=q;extra=bit(j);
     }else if(!val)extra|=bit(j);
  }
  test(v>0,"infinite");
  ++edges;
  if(nights){
     ll k=ll(b.n)*v,g=k;
     for(int j=0;j<M&&g>1;++j)g=gcd(g,ll(b.value[j])*v+ll(e.x[j])*u);
     *nights=forPivot(k/g);
  }
  msk newact=(b.active^e.support)|extra;
  test(countmsk(newact)>=27,"short");
  return newact;
}
void stats(string name,map<int,ll> data){
 cout<<name;
 for(auto [key,c]:data)cout<<" "<<key<<":"<<c;
 cout<<endl;
}
// Number of distinct renamings. Only elements preserving the lamps
// and house masks can stabilize a vertex.
int orbit(msk x){
    test(canonical(x)==x);
    int a=x&F,b=(x>>14)&F,h=0;
    for(int s:ties[a])if(image14(s,b)==b){
        msk z=x&((1<<28)-1);
        for(int k=4;k<14;++k)z|=sub[s][k][int(x>>(7*k))&127];
        if(z==x)++h;
    }
    test(h>0&&S%h==0);
    return S/h;
}
msk pure(bool all){
    // Light only at g. Either zero sleeps or two there and one everywhere else.
    vec q{};
    q[0]=1;
    if(all){
        for(int i=14;i<27;++i)q[i]=1;
        q[27]=3;
    }
    msk z=0;
    for(int j=0;j<M;++j){
        int v=inner_product(q.begin(),q.end(),W[j].begin(),0);
        test(v>=0);
        if(!v)z|=bit(j);
    }
    return canonical(z);
}
int main(int argc,char**argv){
    init();
    msk seed=first(),u=pure(false),v=pure(true);
    test(u!=v&&seed!=u&&seed!=v);
    ofstream trace;
    if(argc>1){test(!ifstream(argv[1]).good(),"choose a fresh file");
        trace.open(argv[1]);test(trace.good(),"file");}
    vector<msk> queue{seed};
    unordered_map<msk,ll,hashfunc> balance;
    balance.emplace(seed,0);
    unordered_map<msk,int,hashfunc> length;
    ll total=0,arcs=0,toOne=0;
    int upper=0;
    map<int,ll> least;
    Corner c;
    vector<ray> outgoing;
    while(!queue.empty()){
        msk here=queue.back();
        queue.pop_back();
        ++nodes;
        c.locate(here);
        int size=orbit(here);
        total+=size;
        test(length.try_emplace(here,c.n).first->second==c.n,"length at vertex");
        int fewest=1000000000;
        for(int x:c.value)if(x)fewest=min(fewest,x);
        ++least[fewest];
        if(fewest>=4){
            cout<<"all at least "<<fewest<<" nights "<<c.n<<" orbit "<<size<<" readings";
            for(int i=0;i<28;++i)cout<<" "<<c.value[i];
            cout<<endl;
        }
        ++byN[c.n];
        byZ[c.n]+=size;
        if(c.n>best){
            best=c.n;
            cout<<"record "<<best<<" orbit "<<size<<" readings";
            for(int i=0;i<28;++i)cout<<" "<<c.value[i];
            cout<<endl;
        }
        bool special=here==u||here==v;
        if(special){
            test(c.n==1&&size==14);
            ++stopped;
        }else{
            // An overrun aborts the entire calculation.
            test(c.directions(outgoing,4000000),"capacity");
            ll degree=outgoing.size();
            biggest=max(biggest,degree);
            test(degree>=27);
            vector<int> near;
            for(const ray& d:outgoing){
                int nights;
                msk there=canonical(along(c,d,&nights));
                test(length.try_emplace(there,nights).first->second==nights,"length at edge");
                near.push_back(min(nights,c.n));
                auto [it,fresh]=balance.try_emplace(there,0);
                if(fresh)queue.push_back(there);
                if(there==u||there==v){toOne+=size;continue;}
                arcs+=size;
                it->second+=size;
                balance.at(here)-=size;
            }
            // At most 23 terms including the vertex itself. Any parallel
            // edges after renaming count separately on the actual street.
            sort(near.begin(),near.end(),greater<int>());
            upper=max(upper,c.n+accumulate(near.begin(),near.begin()+22,0));
        }
        if(trace.is_open()){
            trace<<hex<<(ul)(here>>64)<<" "<<(ul)here<<dec<<" "<<size<<" "<<c.n<<" "
                 <<(special?0:outgoing.size())<<"\n";
        }
        if(nodes%25000==0||(!special&&outgoing.size()>100000))
           cout<<"seen "<<balance.size()<<" processed "<<nodes<<" time "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    if(trace.is_open()){trace.flush();test(trace.good(),"write");}
    test(balance.size()==size_t(nodes)&&stopped==2,"unfinished");
    // Every oriented edge leaving a mixed orbit and going to another
    // mixed orbit has a reverse edge counted with the appropriate weight.
    for(auto [z,a]:balance)test(a==0,"unbalanced");
    test(arcs%2==0);
    cout<<"representatives "<<nodes<<" vertices "<<total<<" maximum "<<best<<endl;
    cout<<"mixed edges "<<arcs/2<<" mixed to pure "<<toOne<<" largest mixed degree "<<biggest<<endl;
    cout<<"largest basis determinant "<<maxd<<endl;
    stats("least positive, in orbits",least);
    cout<<"maximum sum on 23 terms "<<upper<<endl;
    stats("by orbit",byN);
    stats("by vertex",byZ);
    return 0;
}
