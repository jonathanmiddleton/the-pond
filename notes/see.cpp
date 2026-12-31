// Geometry check for the integer keyframes of Wren's bow.
// No modelling of the material or dependence on the motion solver.
// File: consecutive records of 1 step number and 559 * 3 coordinates,
// little endian signed 32-bit integers, 4000 ticks per drawing unit.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
using namespace std;
constexpr int N=559;
using i64=int64_t;
struct V {
 int32_t x,y,z;
 V operator+(V q)const{return {x+q.x,y+q.y,z+q.z};}
 V operator-(V q)const{return {x-q.x,y-q.y,z-q.z};}
 i64 dot(V q)const{return (i64)x*q.x+(i64)y*q.y+(i64)z*q.z;}
 i64 norm2()const{return dot(*this);}
};
struct Frame{
 int32_t k;
 array<V,N> p;
};
static_assert(sizeof(Frame)==4*(1+N*3));
constexpr int min_link=624,max_link=642;
constexpr int gaps[5]={0,0,400,825,1130}; // 2, 3, >=4 edges apart
// All coordinates are checked within +-400000. All links shorter
// than 643. Witness components at most 10001. All dot products fit.
bool big(V v){return (v.x>400000||v.x< -400000||v.y>400000||v.y< -400000||v.z>400000||v.z< -400000);}
bool projects(V n,V v,int m){
 i64 a=v.dot(n);
 return a>0&&(__int128)a*a>=(__int128)n.norm2()*m*m;
}
// Try the shortest line between the mid-time segments for a
// separating axis. This suggestion can be wrong. Only the integer
// comparison of all eight endpoint differences can accept it.
double clip(double a){return min(1.,max(0.,a));}
V propose(V u,V v,V w){
 double a=u.norm2(),b=u.dot(v),c=u.dot(w),d=v.norm2(),e=v.dot(w);
 double denom=a*d-b*b;
 double s=denom>0?clip((b*e-d*c)/denom):0;
 double t=(b*s+e)/d;
 if(t<0||t>1){
  t=clip(t);
  s=clip((b*t-c)/a);
 }
 double x=w.x+s*u.x-t*v.x,y=w.y+s*u.y-t*v.y,z=w.z+s*u.z-t*v.z;
 double r=10000/max(1.,sqrt(x*x+y*y+z*z));
 return {(int)round(r*x),(int)round(r*y),(int)round(r*z)};
}
struct Box{V a,b;};
V bottom(V a,V b){return {min(a.x,b.x),min(a.y,b.y),min(a.z,b.z)};}
V top(V a,V b){return {max(a.x,b.x),max(a.y,b.y),max(a.z,b.z)};}
bool apart(Box p,Box q,int m){
 return (q.a.x-p.b.x>=m||p.a.x-q.b.x>=m||
         q.a.y-p.b.y>=m||p.a.y-q.b.y>=m||
         q.a.z-p.b.z>=m||p.a.z-q.b.z>=m);
}
i64 axes=0;
bool between(const Frame &first,const Frame &last){
 const auto &p=first.p,&q=last.p;
 auto no=[&](const char* why,int i,int j){
  cout<<"split "<<first.k<<" "<<last.k<<" "<<why<<" "<<i<<" "<<j<<"\n";
  return false;
 };
 Box box[N-1];
 V prior{};
 for(int i=0;i<N-1;i++){
  V u=p[i+1]-p[i],v=q[i+1]-q[i],e=u+v;
  if(u.norm2()>max_link*max_link||v.norm2()>max_link*max_link)return no("stretch",i,i);
  if(!projects(e,u,min_link)||!projects(e,v,min_link))return no("short",i,i);
  // Adjacent segments meet only at their common endpoint when
  // both pass strictly forwards in the same direction.
  if(i){
   V axis=prior+e;
   if(axis.dot(u)<=0||axis.dot(v)<=0||axis.dot(p[i]-p[i-1])<=0||axis.dot(q[i]-q[i-1])<=0)
     return no("hinge",i-1,i);
  }
  prior=e;
  box[i]={bottom(bottom(p[i],p[i+1]),bottom(q[i],q[i+1])),
          top(top(p[i],p[i+1]),top(q[i],q[i+1]))};
 }
 for(int i=0;i<N-1;i++)for(int j=i+2;j<N-1;j++){
  int m=gaps[min(4,j-i)];
  if(apart(box[i],box[j],m))continue;
  ++axes;
  V u=p[i+1]+q[i+1]-(p[i]+q[i]);
  V v=p[j+1]+q[j+1]-(p[j]+q[j]);
  V w=p[i]+q[i]-(p[j]+q[j]);
  V n=propose(u,v,w);
  if(abs(n.x)>10001||abs(n.y)>10001||abs(n.z)>10001)throw runtime_error("axis out of bounds");
  for(int a=i;a<=i+1;a++)for(int b=j;b<=j+1;b++)
   if(!projects(n,p[a]-p[b],m)||!projects(n,q[a]-q[b],m))return no("distance",i,j);
 }
 return true;
}
int main(int argc,char**argv){
 if(argc!=3){cerr<<"Run with a trajectory file and blue, red, both or free.\n";return 1;}
 string which=argv[2];
 bool freeEnd=which=="free",red=which=="red",together=which=="both";
 if(!freeEnd&&!red&&!together&&which!="blue")return 1;
 uint32_t test=1;
 if(*(uint8_t*)&test!=1)return 2;
 ifstream file(argv[1],ios::binary);
 if(!file)return 3;
 Frame a{},b{};
 int bad=0,count=0;
 while(file.read((char*)&b,sizeof b)){
  for(auto v:b.p)if(big(v))return 4;
  if(b.k<0||b.k>6600||(!count&&b.k!=0))return 5;
  if(b.p[0].y!=-4000||b.p[0].z||(!freeEnd&&(b.p[N-1].y!=-4000||b.p[N-1].z)))return 6;
  if(!count&&(b.p[0].x!=-36000||b.p[N-1].x!=36000))return 6;
  if(b.k>=6000&&(b.p[0].x!=(red?-36000:together?-178000:-320000)||
     (!freeEnd&&b.p[N-1].x!=(red?320000:together?178000:36000))))return 6;
  if(count){
   if(b.k<=a.k||b.p[0].x>a.p[0].x||(!freeEnd&&b.p[N-1].x<a.p[N-1].x))return 7;
   bad+=!between(a,b);
  }
  a=b;
  count++;
 }
 if(file.gcount()!=0||!file.eof()||count<2||a.k!=6600)return 8;
 for(int i=1;i<N;i++)if(a.p[i].x<=a.p[i-1].x)return 9;
 cout<<"# "<<count<<" frames, "<<bad<<" intervals unverified, "<<axes<<" axes tried. End strictly increasing.\n";
 return bad?10:0;
}
