// Fixed point scan for necessary conditions. Requires a C++17 compiler.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <cstdint>
#include <iostream>
#include <vector>
using Z = std::int64_t;
constexpr Z S = Z(1)<<24, H=Z(1)<<20, quarter=27633741218861LL;
Z mag(Z x){return x<0?-x:x;}
Z mul(Z x,Z y){return (x*y)/S;}
Z up(Z x,Z y){return (x*y+S-1)/S;} // nonnegative

// polynomials in u, |u| <= 1; absolute error < 24 units
Z sinc(Z u){
    Z v=mul(u,u), t=S;
    for(Z n=13;n>=3;n-=2)t=S-mul(v,t)/(n*(n-1));
    return t;
}
Z cosine(Z u){
    Z v=mul(u,u),t=S;
    for(Z n=12;n>=2;n-=2)t=S-mul(v,t)/(n*(n-1));
    return t;
}
struct CS{Z c,s;};
CS trig(Z v){
    assert(mag(v)<=65*S);
    Z k=(mag(v)*H+quarter/2)/quarter;
    if(v<0)k=-k;
    Z u=(v*H-k*quarter)/H;
    assert(mag(u)<S);
    Z c=cosine(u), s=mul(u,sinc(u));
    switch ((k%4+4)%4){
        case 0:return {c,s};
        case 1:return {-s,c};
        case 2:return {-c,-s};
        default:return {s,-c};
    }
}
Z rad(Z x){
    Z v=S*S-x*x;
    Z r=std::sqrt((double)v);
    assert(0<=r && r<=S && r*r<=v && (r+1)*(r+1)>v);
    return r;
}
struct Point{Z x,r,h,g;};
const std::vector<Point>& mesh(int n){
    static std::array<std::vector<Point>,18> grids;
    int k=0;while((1<<k)<n)++k;
    assert((1<<k)==n && k<18);
    auto &v=grids[k];
    if(!v.empty())return v;
    Z h=S/(2*n);
    for(int i=0;i<n;++i){
        Z x=(2*i+1)*h, r=rad(x);
        v.push_back({x,r,h,1+std::max(rad(x-h)-r,r-rad(x+h))});
    }
    return v;
}
struct Box{Z a,A,d,D,b,B;}; // centers followed by halfwidths
Z nodes=0, tests=0;
bool prune(Box v, bool small, bool both, int n){
    Z loss=0;
    for(auto [x,r,h,g]:mesh(n)){
        tests++;
        Z ar=mul(v.a,r);
        auto [co,si]=trig(ar);
        Z f=mul(x,small?mul(r,sinc(ar)):si);
        Z t=up(v.A,r+g)+up(v.a,g);
        Z df=h+up(x,small?g+v.A:t)+48;
        Z dz=up(v.D,mag(f)+df)+up(mag(v.d),df);
        auto [c,s]=trig(mul(v.d,f));
        Z err=h+g+dz+80;
        Z val=std::max(Z(0),mag(mul(x,c)-mul(r,s))-err);
        loss+=mul(val,val);

        if(both){
            Z j=mul(r,co), dj=g+up(r,t)+48;
            Z de=up(v.B,r+g)+up(mag(v.b),g)+up(v.D,mag(j)+dj)+up(mag(v.d),dj);
            Z z=mul(v.b,r)+mul(v.d,j);
            Z m=std::max(Z(0),mag(trig(z).c)-de-48);
            loss+=mul(m,m);
        }
        if(1000*loss >= (both?55:54)*n*S)return true;
    }
    return false;
}
void cover(Box v,bool small,bool both){
    nodes++;
    if(!small && !both && v.a-v.A>=S && v.a+v.A<=4*S && v.d-v.D>=S/2 && v.d+v.D<=2*S)return;
    if(both && v.a-v.A>=2*S && v.a+v.A<=4*S && v.d-v.D>=S/2 && v.d+v.D<=2*S && v.b-v.B>=S && v.b+v.B<=5*S)return;
    Z ra=up(v.A,mag(v.d)+v.D),rd=v.D,rb=v.B;
    Z width=std::max({ra,rd,rb});
    if(width<3*S) {
        int n=64;
        while(n*S<8*(S+(mag(v.d)+v.D)*(1+(v.a+v.A)/S)+mag(v.b)+v.B))n*=2;
        if(width<S/8)n*=2;
        if(width<S/128)n*=4;
        if(prune(v,small,both,n))return;
    }
    if(width<S/2048){
        std::cerr<<"unresolved "<<v.a/(double)S<<' '<<v.d/(double)S<<' '<<v.b/(double)S<<'\n';
        std::exit(1);
    }

    Z *u=&v.a,*r=&v.A;
    if(width==rd){u=&v.d;r=&v.D;}
    if(width==rb){u=&v.b;r=&v.B;}
    assert(*r>0 && *r%2==0);
    *r/=2;
    *u-=*r; cover(v,small,both);
    *u+=2*(*r);cover(v,small,both);
}

int main(){
    // A near-optimal box must survive both necessary-condition tests.
    Box keep{28065*S/10000,S/1024,13977*S/10000,S/1024,28862*S/10000,S/1024};
    assert(!prune(keep,false,false,2048));
    assert(!prune(keep,false,true,2048));
    tests=0;
    cover({S/2,S/2,0,24*S,0,0},true,false);
    std::cout<<"small a "<<nodes<<" boxes "<<tests<<" samples"<<std::endl;
    for(int j=1;j<64;j++){
        cover({j*S+S/2,S/2,0,24*S,0,0},false,false);
        if(j%10==0||j==1)std::cout<<"a through "<<j+1<<" "<<nodes<<" "<<tests<<std::endl;
    }
    std::cout<<"both factors"<<std::endl;
    cover({5*S/2,3*S/2,5*S/4,3*S/4,0,32*S},false,true);
    std::cout<<"covered "<<nodes<<" boxes "<<tests<<" samples"<<std::endl;
}
