// Five places on the rack. C++20, with unsigned 128-bit integers.
// Each line records a pair for breakfast and three pairs for the garden.
#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <cassert>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <thread>
#include <vector>
using namespace std;
using Mask=__uint128_t;
using Four=array<int,4>;
using Eight=array<int,8>;
using Counts=unsigned long long;
constexpr Mask bit(int n){return Mask(1)<<n;}
constexpr Mask all=bit(84)-1;
int low(Mask m){
    return static_cast<Counts>(m)?countr_zero(Counts(m)):64+countr_zero(Counts(m>>64));
}
int howMany(Mask m){return popcount(Counts(m))+popcount(Counts(m>>64));}

Eight change(const Eight &e,const Eight &p){
    Eight a{};
    for(int i=0;i<8;i++)a[p[i]]=e[i]==8?8:p[e[i]];
    return a;
}
Eight rotateBy(const Eight &e,int t){
    Eight p{0,1,2,3,4,5,6,7};
    for(int i=0;i<5;i++)p[i]=(i+t)%5;
    return change(e,p);
}
// The letter 8 at two places stands for breakfast, everywhere else we
// write down the number of the garden partner.
Eight box(Eight morning){
    Eight best=morning;
    for(int j=1;j<5;j++)best=min(best,rotateBy(morning,j));
    return best;
}
map<Eight,int> number;
void boxes(){
    Eight labels{0,1,2,3,4,5,6,7};
    do{
        Eight a;
        a[labels[0]]=a[labels[1]]=8;
        for(int i=2;i<8;i++)a[labels[i]]=labels[i^1];
        number[box(a)]=0;
    }while(next_permutation(labels.begin(),labels.end()));
    assert(number.size()==84);
    int n=0;
    for(auto &[a,id]:number)id=n++;
}

// All arrows up to a change of names on a platform.
vector<Four> arrows(){
    vector<Four> result;
    Four p{0,1,2,3};
    do{
        Four a;
        for(int i=0;i<4;i++)a[p[i]]=p[(i+1)%4];
        if(p[0]==0)result.push_back(a);
        a[p[2]]=p[0];   // the tail p[3] points to p[0]
        result.push_back(a);
    }while(next_permutation(p.begin(),p.end()));
    assert(result.size()==30);
    return result;
}
vector<int> marks(){
    vector<int> out;
    for(unsigned m=0;m<65536;m++){
        bool good=true;
        for(int i=0;i<4;i++)
            if(popcount((m>>(4*i))&15U)!=2||popcount((m>>i)&0x1111U)!=2)good=false;
        if(good)out.push_back(m);
    }
    assert(out.size()==90);
    return out;
}
void couple(Eight& a,int x,int y){a[x]=y;a[y]=x;}
void leftover(Eight& a,const Four &s,int x,int y){
    int first=-1;
    for(int v:s)if(v!=x&&v!=y){
        if(first<0)first=v;
        else couple(a,first,v);
    }
}
Eight least(Eight a){
    // Affine changes on the circle, and all changes of the three fixed names.
    Eight best=a;
    Eight p{0,1,2,3,4,5,6,7};
    do{
        for(int k=1;k<5;k++)for(int c=0;c<5;c++){
            for(int i=0;i<5;i++)p[i]=(k*i+c)%5;
            best=min(best,change(a,p));
        }
    }while(next_permutation(p.begin()+5,p.end()));
    return best;
}
struct Board{
    Mask squares=0,duplicates=0,options=1;
    Eight arrow{},key{};
    array<Mask,91> doubles{}; // 0 is a 16, the other options are 24s
    array<Mask,84> veto{};
};
vector<Board> boards;

void makeBoards(){
    boxes();
    const auto styles=arrows();
    const auto patterns=marks();
    // Group the three fixed names together, or split them one and two.
    // In the latter case the two moving names with the two fixed ones
    // can be brought to 0,1 or 0,2 by turning.
    vector<Four> left{{0,1,2,3}};
    for(int a=5;a<=7;a++)for(int d:{1,2}){
        Four s{a};int z=1;
        for(int i=1;i<5;i++)if(i!=d)s[z++]=i;
        left.push_back(s);
    }
    int raw16=0,raw24=0;
    for(Four s:left){
        Four t{};int z=0;
        for(int i=0;i<8;i++)if(find(s.begin(),s.end(),i)==s.end())t[z++]=i;
        for(auto a:styles)for(auto b:styles){
            Board h;
            for(int i=0;i<4;i++){
                h.arrow[s[i]]=s[a[i]];
                h.arrow[t[i]]=t[b[i]];
            }
            int id[16],count=0;
            bool excess=false;
            for(int x:s)for(int y:t){
                Eight dance{};
                int u=h.arrow[x],v=h.arrow[y];
                dance[x]=dance[y]=8;
                couple(dance,u,v);
                leftover(dance,s,x,u);leftover(dance,t,y,v);
                int j=number.at(box(dance));id[count++]=j;
                if(h.duplicates&bit(j))excess=true;
                if(h.squares&bit(j))h.duplicates|=bit(j);
                h.squares|=bit(j);
            }
            if(excess)continue;
            h.doubles[0]=h.duplicates;
            h.key=least(h.arrow);
            ++raw16;
            for(int m:patterns){
                Mask v=h.duplicates;
                bool ok=true;
                for(int j=0;j<16;j++)if(m>>j&1){
                    Mask r=bit(id[j]);
                    if(r&v)ok=false;
                    v|=r;
                }
                if(!ok)continue;
                int k=howMany(h.options);
                h.options|=bit(k);
                h.doubles[k]=v;
                // One overlapping square is possible only if unmarked.
                for(Mask w=v;w;w&=w-1)h.veto[low(w)]|=bit(k);
                ++raw24;
            }
            boards.push_back(h);
        }
    }
    assert(raw16==6084 && raw24==318708);
    sort(boards.begin(),boards.end(),[](const Board&x,const Board&y){
        if(x.key!=y.key)return x.key<y.key;
        return x.arrow<y.arrow;
    });
}
struct Possibility{
    Mask spots,twins,choices;
    int id;
};
struct Start{int id,option;};
vector<Start> starts;
void organize(){
    makeBoards();
    // Select one board for each least key. Keep ALL its middle markings.
    for(int i=0;i<int(boards.size());i++)if(i==0||boards[i].key!=boards[i-1].key)
        for(Mask r=boards[i].options&~Mask(1);r;r&=r-1)
            starts.push_back({i,low(r)});
    assert(starts.size()==13347);
}
const auto beginTime=chrono::steady_clock::now();
double elapsed(){return chrono::duration<double>(chrono::steady_clock::now()-beginTime).count();}
atomic<int> nextCase(0),done(0),hit(0);
atomic<Counts> totals[12]{};

struct Work{
    vector<Possibility> tray[12];
    Start placed[12];
    Counts calls[12]{};
    Work(){for(auto &v:tray)v.reserve(boards.size());}
    // Each recursion adds a whole row. Seen is at least one counter,
    // full two, added the positions touched by the latest row.
    bool fill(Mask seen,Mask full,int depth,Mask added){
        ++calls[depth];
        if(full==all)return true;
        auto &choices=tray[depth];
        choices.clear();
        Mask any=0,more=0;
        for(auto &r:tray[depth-1]){
            if((r.spots&full)|(r.twins&seen))continue;
            Mask opt=r.choices;
            if(opt!=1){
                for(Mask overlap=r.spots&added;overlap;overlap&=overlap-1)
                    opt&=~boards[r.id].veto[low(overlap)];
            }
            choices.push_back({r.spots,r.twins,opt,r.id});
            more|=any&r.spots;any|=r.spots;
        }
        // At least one future board must still reach each unfinished box.
        if((any|full)!=all)return false;
        // Any unfinished box works. Try one wanting just one counter
        // if possible, preferring a short list of candidates.
        Mask waiting=seen^full;
        if(!waiting)waiting=all^full;
        Mask few=waiting&~more;
        if(few==0)few=waiting;
        Mask k=few&-few;
        if(!(waiting&~more)&&choices.size()>3){
            int n[84]={};
            for(auto &r:choices){
                int w=howMany(r.choices);
                for(Mask v=r.spots&waiting;v;v&=v-1)n[low(v)]+=w;
            }
            for(Mask v=waiting;v;v&=v-1)if(n[low(v)]<n[low(k)])k=v&-v;
        }
        for(auto &r:choices)if(r.spots&k){
            for(Mask v=r.choices;v;v&=v-1){
                const int t=low(v);
                placed[depth]={r.id,t};
                Mask doubleHits=full|(r.spots&seen)|boards[r.id].doubles[t];
                if(fill(seen|r.spots,doubleHits,depth+1,r.spots))return true;
            }
        }
        return false;
    }
    void run(){
        for(;;){
            int k=nextCase.fetch_add(1);
            if(k>=int(starts.size())||hit)break;
            placed[0]=starts[k];
            const auto [j,t]=starts[k];
            // No other 24 may have a smaller key. Smaller 16s are fine.
            tray[0].clear();
            for(int id=0;id<int(boards.size());id++){
                auto &r=boards[id];
                tray[0].push_back({r.squares,r.duplicates,id<j?1:r.options,id});
            }
            auto &a=boards[j];
            if(fill(a.squares,a.doubles[t],1,a.squares)){
                ++hit;
                cout<<"filling";
                int n=0;
                for(int i=0;n<168;i++){
                    auto [b,v]=placed[i];
                    cout<<" "<<b<<","<<v;
                    n+=v?24:16;
                }
                cout<<endl;
                break;
            }
            int nd=++done;
            if(nd<=6||nd%100==0)
                fprintf(stderr,"%d (%d) at %.3f\n",nd,k,elapsed());
        }
        for(int i=1;i<12;i++)totals[i]+=calls[i];
    }
};

int main(int argc,char**argv){
    organize();
    int workers=argc>1?atoi(argv[1]):1;
    if(workers<1)return 2;
    vector<thread> group;
    for(int i=0;i<workers;i++)group.emplace_back([]{Work w;w.run();});
    for(auto &t:group)t.join();
    assert(hit || done==int(starts.size()));
    cout<<done<<" starts, "<<hit<<" answers in "<<elapsed()<<" s\n";
    for(int i=1;i<=10;i++)cout<<totals[i]<<(i<10?' ':'\n');
}
