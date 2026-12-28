// The price of tea. A verifier for the accompanying text, in C++17.
// c++ -O3 -std=c++17 the-price-of-tea.cpp -o tea
// ./tea < the-price-of-tea.txt
// Each letter prescribes one step. Every dot requires a proof of a finish.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Set = uint64_t;
using Path = vector<int>;
constexpr int MAX = 35;

Set one(int x) { return Set{1} << x; }
int count(Set a) { return __builtin_popcountll(a); }
int pop(Set& a) {
    int x = __builtin_ctzll(a);
    a ^= one(x);
    return x;
}
void check(bool valid, string why) {
    if (!valid) throw runtime_error(why);
}

// Rebuild all useful arrows. For each trial list and forced meal in A,
// keep exactly those books in which every reply agrees with the bells.
int slip(int order, int i) {
    int z = 0;
    for (int j = 1; j <= 6; ++j)
        if (order & (1 << ((i+j)%7))) z += j%2 ? -1 : 1;
    return z > 0 ? (z+1)/2 : z/2; // ceiling including negative values
}
int visits[4096][2];
void office() {
    for (int meal : {0,1}) {
        for (auto& q : visits) q[meal] = -1;
        for (int others = 0; others < 64; ++others) {
            int bells = 0;
            for (int i = 1; i <= 6; ++i)
                if (slip(2*others+meal,i)%2) bells |= 1 << (i-1);
            for (int j = 0; j < 4096; ++j) {
                int list = ((j%64) & ~bells) | ((j/64) & bells);
                if (list != others) continue;
                check(visits[j][meal] == -1, "two mornings with fixed A");
                visits[j][meal] = list;
            }
        }
        for (auto& q : visits) check(q[meal] >= 0, "missing forced morning");
    }
    for (auto& a : visits) check(slip(2*a[0],0)==slip(2*a[1]+1,0),"different slips");
}

int n, books, sheets;
Set edge[MAX], back[MAX], linkTo[MAX], all;

void openRow(int size, int number) {
    n = size;
    all = one(n)-1;
    int pos[64];
    fill(pos,pos+64,-1);
    for (int i = 0; i < n; ++i) {
        string stars;
        cin >> stars;
        int key = 21;
        if (stars != ".") for (char c : stars) {
            check(c>='1' && c<='6', "bad star");
            key ^= 1 << (c-'1');
        }
        check(pos[key]<0 && slip(2*key,0)==number,"bad list");
        pos[key]=i;
        edge[i]=back[i]=0;
    }
    for (int j=0;j<64;++j)
        check((pos[j]>=0)==(slip(2*j,0)==number), "incomplete row");
    for (auto& a : visits) {
        int i=pos[a[0]], j=pos[a[1]];
        if (i>=0 && i!=j) {
            check(j>=0, "arrow left row");
            edge[i] |= one(j);
            back[j] |= one(i);
        }
    }
    for (int i=0;i<n;++i) {
        linkTo[i] = edge[i]&back[i];
        for (int r=0;r<n;++r) if (linkTo[i]&one(r)) {
            Set siblings=linkTo[i]&~one(r);
            check(!(siblings&~(edge[r]|back[r])), "missing sibling arrow");
        }
    }
    sheets=(n+1)/2;
    books=n-1;
    for(int i=1;i<n;i*=2) ++books;
}

// Determine a break in a row of Yeses followed by Noes. Each surviving
// hypothesis is the number of Yeses. A test divides them into those that
// pay (one sheet) and those that don't. For a link to an already read
// value with unspecified sign we allow for a sheet on either side.
struct Test { Set pays; bool uncertain; };

int capacity[45][45];
bool canDivide(const vector<Test>& tests, Set cases, int d, int f) {
    int w=count(cases);
    if (w<=1) return true;
    if (d<=0 || f<=0 || w>capacity[d][f]) return false;
    for (auto t : tests) {
        Set a=cases & t.pays, b=cases ^ a;
        if (!a || !b) continue;
        if (count(a)>capacity[d-1][f-1] ||
            count(b)>capacity[d-1][f-t.uncertain]) continue;
        if (canDivide(tests,a,d-1,f-1) &&
            canDivide(tests,b,d-1,f-t.uncertain)) return true;
    }
    return false;
}

bool divide(const Path& p, Set known, Set yes, Set no, int d, int f, bool plain=false) {
    int u=int(p.size());
    if (!u) return true;
    Set cases=one(u+1-plain)-1; // all Yes represented by all No on plain path
    if (count(cases)>capacity[d][f]) return false;
    vector<Test> tests;
    for (int i=0;i<u;++i) {
        int x=p[i];
        Set low=one(i+1)-1;
        if (edge[x]&yes) tests.push_back({low,false});
        if (back[x]&no) tests.push_back({cases&~low,false});
        if ((linkTo[x]&known) && !(edge[x]&yes) && !(back[x]&no))
            tests.push_back({low,true});
        for(int j=0;j<i;++j) if(edge[x]&one(p[j]))
            tests.push_back({low&~(one(j+1)-1),false});
    }
    return canDivide(tests,cases,d,f);
}

// A known set may include values that will be read earlier in the finish.
// Their actual signs are not in yes or no yet. A two-way link to any of
// them is enough, since the porter can pick its direction at the time.
struct Desk {
    Set yes, no;
    bool read(int a, Set seen) const {
        return (edge[a]&yes)||(back[a]&no)||(linkTo[a]&seen);
    }
    bool directed(int a,int b,Set seen) const {
        if (!(edge[a]&one(b))) return false;
        return (edge[a]&yes)||(back[b]&no)||(edge[a]&back[b]&seen);
    }
    bool pair(int a,int b,Set seen) const {
        if(linkTo[a]&one(b)) return read(a,seen)||read(b,seen);
        if(!read(a,seen)||!read(b,seen)) return false;
        return directed(a,b,seen)||directed(b,a,seen);
    }

    // Any linked component touching seen can save one receipt per pair.
    // The root is chosen next to seen. Use the children before parents
    // pairing and the parents before children reading order in the text.
    int forest(Set x,Set seen) const {
        int paid=0;
        while (x) {
            Set queue=one(pop(x));
            int size=0;
            bool joins=false;
            while(queue) {
                ++size;
                int i=pop(queue);
                joins=joins || (linkTo[i]&seen);
                queue |= linkTo[i]&x;
                x &= ~linkTo[i];
            }
            if(!joins) return -1;
            paid+=size/2;
        }
        return paid;
    }

    // Prove that t pairs and some singles suffice. A false return is
    // inconclusive. The effort bound can only reject a possible proof.
    bool groups(Set x, Set seen, int t, int& effort) const {
        if (t<0 || 2*t>count(x)) return false;
        if (forest(x,seen)>=t) return true;
        if (--effort<0) return false;
        Set a=x;
        while (a) {
            int i=pop(a);
            if (!read(i,seen)) continue;
            if (t>0) {
                Set cand=edge[i]&x;
                while (cand) {
                    int j=pop(cand);
                    Set both=one(i)|one(j);
                    if (((linkTo[i]&one(j)) || (read(j,seen)&&directed(i,j,seen))) &&
                        groups(x^both,seen|both,t-1,effort))
                        return true;
                }
            }
        }
        if (count(x)>2*t) {
            Set b=x;
            while(b) {
                int i=pop(b);
                if (read(i,seen) && groups(x^one(i),seen|one(i),t,effort))
                    return true;
            }
        }
        return false;
    }
    bool small(Set x, Set seen, int t) const {
        int effort=180;
        return groups(x,seen,t,effort);
    }

    // Look for a directed path a,b,c,d,e,f. In addition we need:
    // 1) each card is readable, and ad, cd and ef are readable as pairs;
    // 2) a and b can each be tried against a known Yes as second,
    //    OR b and c against a known No as first. A common witness works
    //    if it enables one alternative or the other for either value.
    bool six(Set x, Set seen, int t) const {
        if (t<3 || count(x)<2*t) return false;
        Set able=0, z=x;
        while(z) {
            int i=pop(z);
            if(read(i,seen)) able |= one(i);
        }
        if(count(able)<6) return false;
        Set choices=able;
        while(choices) {
            int a=pop(choices);
            Set A=able^one(a), left=A&edge[a];
            while(left) {
                int b=pop(left);
                Set B=A^one(b), mid=B&edge[b];
                while(mid) {
                    int c=pop(mid);
                    if (!((edge[a]&yes)&&(edge[b]&yes)) &&
                        !((back[b]&no)&&(back[c]&no)) &&
                        !(seen&edge[a]&edge[b]&back[b]&back[c])) continue;
                    Set C=B^one(c), next=C&edge[c];
                    while(next) {
                        int d=pop(next);
                        if(!pair(a,d,seen) || !pair(c,d,seen)) continue;
                        Set D=C^one(d), more=D&edge[d];
                        while(more) {
                            int e=pop(more);
                            Set E=D^one(e), last=E&edge[e];
                            while(last) {
                                int f=pop(last);
                                if(!pair(e,f,seen)) continue;
                                Set row=able^(E^one(f));
                                if(small(x^row, seen|row,t-3)) return true;
                            }
                        }
                    }
                }
            }
        }
        return false;
    }
};

uint64_t leaves[3], steps;
bool finish(const Path& p, Set fresh, Set yes, Set no, int q, int f) {
    Set read=yes|no;
    Desk desk{yes,no};
    int a=int(p.size()), m=count(fresh);
    // We can always forget comparisons if we have enough left to start over.
    int need=max(0,a+m-f);
    if (a+m+need<=q && desk.small(all^read, read,need)) {
        ++leaves[0];
        return true;
    }
    for (int bonus : {0,1}) {
        // A group of six pays for three pairs with only two extra books.
        for (int d=0;d<=q-m && d<=a;++d) {
            if(capacity[d][d]<=a) continue;
            int hi=min(m/2,q-m-d+bonus);
            int lo=max({0,m-f,3*bonus});
            for (int t=hi;t>=lo;--t) {
                int r=f-(m-t);
                if (capacity[d][r]<=a) break;
                for (bool before : {false,true}) {
                    Set first=read;
                    Set byBreak=before?first:(first|fresh);
                    Set byGroup=before?(all^fresh):first;
                    if (!divide(p,byBreak,yes,no,d,r)) continue;
                    if (bonus ? desk.six(fresh,byGroup,t) : desk.small(fresh,byGroup,t)) {
                        ++leaves[1+bonus];
                        return true;
                    }
                }
            }
        }
    }
    return false;
}

const string R="ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789";
const string L="abcdefghijklmnopqrstuvwxyz!#$%*+?@~";
Set sizeOf(const Path& p, Set fresh) { return (p.size()+1)*one(count(fresh)); }
Set verify(Path p, Set fresh, Set yes, Set no, int q) {
    ++steps;
    int f=sheets-count(yes);
    if(q<0||f<0) throw runtime_error("over budget");
    char ch;
    if(!(cin>>ch)) throw runtime_error("directions ended early");
    Set total=sizeOf(p,fresh);
    if (ch=='.') {
        if(!finish(p,fresh,yes,no,q,f)) {
            cerr<<" unresolved "<<steps<<" q "<<q<<" f "<<f<<" row";
            for(auto i:p) cerr<<" "<<i;
            cerr<<" fresh "<<fresh<<" yes "<<yes<<" no "<<no<<endl;
            throw runtime_error("no finish");
        }
        return total;
    }
    bool right=R.find(ch)!=string::npos;
    size_t j=(right?R:L).find(ch);
    if (j>=size_t(n) || !(fresh&one(int(j)))) throw runtime_error("bad move");
    int x=int(j);
    fresh^=one(x);
    if(p.empty()) return verify({x},fresh,yes,no,q);
    int a=right?p.back():x, b=right?x:p.front();
    if(!(edge[a]&one(b))) throw runtime_error("no such book");
    Path longer=p;
    if(right) longer.push_back(x);
    else longer.insert(longer.begin(),x);
    Set pass=verify(longer,fresh,yes,no,q-1);
    if(right) p.pop_back();
    else p.erase(p.begin());
    Set fail=verify(p,fresh,yes|one(b),no|one(a),q-1);
    if(pass+fail!=total) throw runtime_error("wrong number of guests");
    return total;
}

void tryRow() {
    fill(leaves,leaves+3,0);
    steps=0;
    // Grow the written row outwards, beginning at the twelfth position
    // for 35 and at the first position for the other two.
    int start=n==35?11:0;
    Path row{start};
    Set rest=all^one(start), ways=0;
    for(int h=1;h<n;++h) {
        int id=-1;
        cin>>id; check(id==h,"wrong heading");
        bool right=n!=35 || h==1 || (h>=5 && h<=26);
        int v=right?row.back()+1:row.front()-1;
        check(0<=v && v<n && (rest&one(v)),"bad main row");
        rest^=one(v);
        int a=right?row.back():v, b=right?v:row.front();
        check((edge[a]&one(b))!=0,"bad main arrow");
        Path live=row;
        if(right) live.pop_back();
        else live.erase(live.begin());
        Set cases=verify(live,rest,one(b),one(a),books-h);
        check(cases==Set(h)*one(n-h-1),"first failure");
        ways+=cases;
        if(right) row.push_back(v);
        else row.insert(row.begin(),v);
    }
    check(!rest && divide(row,0,0,0,books-(n-1),sheets,true),"plain path");
    ways+=n+1;
    check(ways==one(n),"incomplete");
    cout<<n<<" places, "<<ways<<" selections, "<<books<<" books, "<<sheets<<" receipts.\n"
        <<"  Finishes after a failure, in three groups: "
        <<leaves[0]<<" "<<leaves[1]<<" "<<leaves[2]<<"\n"<<flush;
}

int main() {
    try {
        ios::sync_with_stdio(false);
        cin.tie(nullptr);
        for(int h=0;h<=44;++h) for(int j=0;j<=44;++j)
            capacity[h][j]=(!h||!j) ? 1 :
                min(100,capacity[h-1][j-1]+capacity[h-1][j]);
        office();
        openRow(7,-1); tryRow();
        openRow(21,1); tryRow();
        openRow(35,0); tryRow();
        check(slip(2*42,0)==2,"last list");
        string rest;
        check(!(cin>>rest),"extra entries");
        cout<<"All three rows verified. The fourth has one place.\n";
    } catch (const exception& e) {
        cerr<<"Not verified. "<<e.what()<<"\n";
        return 1;
    }
}
