#include<bits/stdc++.h>
#include<omp.h>
using namespace std;
using P=void*;
struct V{
 float x,y,z;
 V operator+(V a)const{return {x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return {x-a.x,y-a.y,z-a.z};}
 V operator*(V a)const{return {x*a.x,y*a.y,z*a.z};}
 V operator*(float a)const{return {x*a,y*a,z*a};}
 float dot(V a)const{return x*a.x+y*a.y+z*a.z;}
 float len()const{return sqrtf(dot(*this));}
 V unit()const{return *this*(1.f/max(1e-12f,len()));}
};
V w{1,1,1};
struct alignas(16) Ray{V p;float near;V d;float time;float far;unsigned mask,id,flags;V ng;float u,v;unsigned prim,geom;unsigned extra[64];};
extern "C"{
P rtcNewDevice(const char*); P rtcNewScene(P);P rtcNewGeometry(P,int);void rtcCommitGeometry(P);void rtcCommitScene(P);unsigned rtcAttachGeometry(P,P);P rtcSetNewGeometryBuffer(P,int,unsigned,unsigned,size_t,size_t);void rtcIntersect1(P,Ray*,P);void rtcOccluded1(P,Ray*,P);
}
P scene;
struct Obj{char name[32];V c,d;unsigned n;};
struct Tri{V p[3],n[3];};
vector<Tri> tri;vector<int> idx;vector<Obj> obj;
void load(string s){
 ifstream f(s+".geo",ios::binary);Obj o;
 while(f.read((char*)&o,sizeof o)){idx.insert(idx.end(),o.n,obj.size());obj.push_back(o);auto k=tri.size();tri.resize(k+o.n);f.read((char*)&tri[k],o.n*sizeof(Tri));}
 auto dev=rtcNewDevice("threads=6");scene=rtcNewScene(dev);auto g=rtcNewGeometry(dev,0);auto n=tri.size();
 V *v=(V*)rtcSetNewGeometryBuffer(g,1,0,0x9003,12,n*3);auto t=(unsigned*)rtcSetNewGeometryBuffer(g,0,0,0x5003,12,n);for(int i=0;i<n*3;i++){v[i]=tri[i/3].p[i%3];t[i]=i;}
 rtcCommitGeometry(g);rtcAttachGeometry(scene,g);rtcCommitScene(scene);cerr<<"Loaded "<<n<<" tris\n";
}
thread_local unsigned seed;
float rn(){seed^=seed<<13;seed^=seed>>17;seed^=seed<<5;return (seed>>8)*0x1p-24f;}
V ball(){V a;do{a={2*rn()-1,2*rn()-1,2*rn()-1};}while(a.dot(a)>1);return a;}
float sat(float x){return min(1.f,max(x,0.f));}
float vhash(int x,int y){unsigned k=unsigned(x)*1597334677u+unsigned(y)*3812015801u;k^=k>>16;k*=2246822519u;k^=k>>13;return (k>>8)*0x1p-24f;}
float noise(float x,float y){int i=floorf(x),j=floorf(y);float a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return ((1-a)*vhash(i,j)+a*vhash(i+1,j))*(1-b)+((1-a)*vhash(i,j+1)+a*vhash(i+1,j+1))*b;}
struct Hit{V p,n,al,em;float ref,rough;int id;};
bool hit(V p,V d,Hit& h,bool detail=true){
 Ray r;r.p=p;r.d=d;r.near=.00004;r.far=50;r.geom=~0u;r.mask=~0u;r.time=0;r.flags=r.id=0;
 rtcIntersect1(scene,&r,nullptr);if(r.geom==~0u)return false;
 auto&t=tri[r.prim];V n=(t.n[0]*(1-r.u-r.v)+t.n[1]*r.u+t.n[2]*r.v).unit();if(n.dot(d)>0)n=n*(-1);
 p=p+d*r.far;int id=idx[r.prim];auto&o=obj[id];V q=p-o.c;
 float x=q.x,z=q.z,y=q.y,rad=hypotf(x,z);V a={.79,.766,.727},em{};float ref=.012,rough=.39;
 switch(*o.name){
 case 'O':a={.758,.735,.692};ref=0;if(detail)a=a*(.972+.056*noise((p.x+p.y)*600,p.z*600));break;
 case 'B':a={.824,.801,.758};ref=.025;rough=.30;if(o.d.y<.02&&o.d.x>.59){float edge=min(.2985f-abs(x),o.d.z*.5f-abs(z));a=a*(.55+.45*sat(edge*510));};break;
 case 'L':if(o.name[1]=='E'){a={};em=V{1,.88,.72}*6;}else{a={.84,.85,.85};ref=.049;rough=.16;
 if(o.d.x>.585&&o.d.z>.07&&o.d.z<.80&&abs(n.y)>.9){float edge=min(o.d.x*.5f-abs(x),o.d.z*.5f-abs(z));a=a*(.27+.73*sat(edge*490));}
 if(o.d.x>.074&&o.d.x<.078&&o.d.y<0){a=w*(.37+.39*abs(sinf(atan2f(z,x)*2+1)));if(abs(x)<.001&&z>.027)a=w*.02;}
 if(o.d.x>.11&&o.d.x<.13&&o.d.y<0&&rad>.056)a=a*.21;
 if(o.d.x>.19&&o.d.x<.21&&o.d.y<.003&&z<-.03)a=a*.35;
 if(detail&&o.d.x>.59&&o.d.z>.103&&o.d.z<.11&&x>-.095&&x<.02&&abs(z)<.042){float u=x+.038;float f=hypotf(u,z);if(f>.043&&f<.047&&cosf(atan2f(z,u)*32)>.74)a=a*.12;}
 }break;
 case 'R':a={.009,.01,.012};ref=.022;break;
 case 'I':a=V{.088,.085,.081};ref=.55;rough=.145;
 if(detail&&o.d.x>.39){float ang=atan2f(z,x);a=a*(.5+.6*powf(sinf(ang*3+.4),2));ref=.24+.57*abs(sinf(ang*3+.4));rough=.055;}
 break;
 case 'v':a={.48,.027,.014};break;
 case 'D':if(o.name[1]=='a'){a={};em=V{.8,.91,1}*5.4;}else{
 float u=p.x,v=p.z+p.y;float plank=floorf(v*9);float l=v*310+noise(u*2,v*9)*5+noise(u*6,v*27)*1.3;
 float f=.48*noise(u*2,l*.19)+.30*noise(u*11,l)+.12*noise(u*35,l*3)+.10*vhash(plank,5);
 a=V{.184,.062,.015}+V{.57,.356,.173}*f;rough=.29;ref=.042;}break;
 case 'S':{float f=.43*noise(p.x*4,p.y*4)+.26*noise(p.x*19,p.y*19)+.17*noise(p.x*65,p.y*65)+.14*noise(p.x*340,p.y*340);a=V{.17,.155,.14}*(.41+f);ref=.028;rough=.39;}break;
 case 'G':if(o.name[1]=='r'){a=o.d.z<.01?V{.083,.076,.067}:V{.43,.47,.47};break;}
 a=V{.007,.010,.014};ref=.095;rough=.031;
 if(o.d.x>.39&&detail){
 float u=rad/.198f;float angle=atan2f(z,x);
 if(u>.91){ref=.055;a=a*.45;if(u>.965)em=w*(.078*powf(sinf(3*angle),4));}
 else if(u>.78){a=V{.023,.025,.026}*(.7+.36*cosf(angle*2)+.18*sinf(u*164));ref=.064;}
 else{
 float f=powf(sat(u/.78),3);float xx=x*103,zz=z*103;
 float k=hypotf(xx-roundf(xx),zz-roundf(zz));float s=(.015+.14*f)*(.6+.4*sinf(angle*3+1))*(k<.24?.24:1);
 a=V{.74,.88,1}*s;ref=.065+.05*f;
 float rim=expf(-powf((u-.71f)*38,2));
 a=a+w*(.07*rim*(.7-.58*sinf(angle)));
 float gx=x/.154f+d.x*.31f,gz=z/.154f+d.z*.25f;
 float win=sat((.2f-abs(gx-.63f+.17f*gz*gz))*65)*sat((.37f-abs(gz-.305f))*65);
 em=V{.62,.8,1}*(win*.32f+powf(sat(.66f*gx+.67f*gz+.05f),6)*.18f);
 if(u>.70)em=em*sat((.78f-u)*13.f);
 if(u<.61&&u>.56)a=a*(.47+.4*cosf(4*angle));
 }
 }else if(detail&&o.d.x<.3){if(z<-.012&&z>-.024&&fabs(remainderf(x,.039f))<.007&&fabs(remainderf(z,.003f))<.0008)em=w*.38;if(z>.002&&z<.033&&x<.02&&x>-.12&&fabs(remainderf(z,.011f))<.002&&fabs(remainderf(x,.045f))<.015)em=w*(.10+.56*vhash(int(520*x),int(300*z)));}
 break;
 }
 h={p,n,a,em,ref,rough,id};return true;
}
bool clearpath(V p,V d,float len){
 Ray r;r.p=p;r.d=d;r.near=.00008;r.far=len-.0003;r.mask=~0u;r.time=0;r.id=r.flags=0;rtcOccluded1(scene,&r,nullptr);return r.far>0;
}
struct L{V p,u,v,a;};
L ls[]={{{1.887,-.84,1.85},{0,.286,0},{0,0,.244},{1.28,1.48,1.84}},{{.92,-.83,2.679},{.082,0,0},{0,.082,0},{.47,.38,.28}},{{.92,-2.13,2.679},{.085,0,0},{0,.085,0},{.40,.33,.26}},{{.74,-2.77,1.55},{.43,0,0},{0,0,.72},{.72,.64,.59}},{{-.49,-.80,1.48},{.2,0,0},{0,.1,0},{.047,.042,.034}}};
V light(Hit h,int i){
 auto&l=ls[i];V a=l.p+l.u*(2*rn()-1)+l.v*(2*rn()-1)-h.p;float d=a.len();a=a*(1.f/d);
 float c=h.n.dot(a);if(c<=0)return {};
 float k=i==0?a.x:i==3?-a.y:a.z;
 if(k<=0||!clearpath(h.p,a,d))return {};
 return l.a*(c*k/(d*d+(i==3?.76f:.16f)));
}
V direct(Hit h){V b{};for(int i=0;i<5;i++)b=b+light(h,i);return b;}
V diff(Hit h){
 V d=(h.n+ball().unit()).unit();Hit h2;
 if(!hit(h.p,d,h2,false))return {};
 V l=direct(h2);
 float occ=clearpath(h2.p,(h2.n+ball().unit()).unit(),.44)?1:.15;
 return h2.al*(l+V{.215,.192,.173}*occ)*.73;
}
V refl(Hit h,V d){
 V a=(d-h.n*(2*h.n.dot(d))+ball()*h.rough).unit();Hit r;
 if(a.dot(h.n)<0||!hit(h.p,a,r,false))return {};
 return r.em+r.al*(direct(r)+V{.30,.261,.227});
}
struct Pix{V p,n,a,di,ind,spec;int id;float ao;};
int main(int argc,char**argv){
 string v=argv[1];load(v);ifstream cam(v+".cam");int W=atoi(argv[2]),H=W*25/21,N=atoi(argv[3]);vector<Pix> pix(W*H),tmp(W*H);
 for(int j=1;j<=3;j++){
 V o,t,u,l;for(V*p:{&o,&t,&u,&l})cam>>p->x>>p->y>>p->z;
 if(argc>4&&j!=atoi(argv[4]))continue;
 double st=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic,2)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
 int k=y*W+x;seed=k*747796405u+2891336453u;V d=(t+u*((x+.5f)/W)+l*((y+.5f)/H)).unit();Hit h;
 if(!hit(o,d,h)){pix[k].spec=w*.13;continue;}
 V li{},gi{},spec{};float ao=0;float f=h.ref+(1-h.ref)*powf(sat(1+h.n.dot(d)),5)*.51;
 for(int s=0;s<N;s++){
 for(int i=0;i<3;i++){float dist=.016f+.27f*rn()*rn();V b=(h.n+ball().unit()).unit();ao+=clearpath(h.p,b,dist)?1.f:0.f;}
 li=li+direct(h);gi=gi+diff(h);
 if(f>.015){V g=refl(h,d);spec=spec+g*(1.f/max(1.f,g.len()*(f<.06?.46f:.16f)));}
 }
 pix[k]={h.p,h.n,h.al,li*(1.f/N),gi*(1.f/N),h.em+spec*(f/N),h.id,ao/(3*N)};
 }
 cerr<<v<<j<<" trace "<<omp_get_wtime()-st<<endl;
 for(int step:{1,2,4,8}){
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
 int k=y*W+x;auto&a=pix[k];V di{},gi{},sp{};float ao=0,wd=0,wg=0,ws=0;
 for(int r=-2;r<=2;r++)for(int c=-2;c<=2;c++){
 int X=x+c*step,Y=y+r*step;if(X<0||X>=W||Y<0||Y>=H)continue;
 auto&b=pix[Y*W+X];if(a.id!=b.id||a.n.dot(b.n)<.95)continue;
 float z=1.f/(1+r*r+c*c);float idif=(a.di-b.di).len(),sd=(a.spec-b.spec).len();
 float iw=z/(1+idif*idif*(step*step*5));float sw=z/(1+sd*sd*step*step*8);
 ao+=z*b.ao;gi=gi+b.ind*z;wg+=z;di=di+b.di*iw;wd+=iw;sp=sp+b.spec*sw;ws+=sw;
 }
 tmp[k]=a;if(wg){if(step<=2)tmp[k].ao=ao/wg;tmp[k].ind=gi*(1/wg);if(step<=4)tmp[k].di=di*(1/wd);if(step<=4)tmp[k].spec=sp*(1/ws);}
 }
 pix.swap(tmp);
 }
 ofstream out(v+to_string(j)+".ppm",ios::binary);out<<"P6\n"<<W<<" "<<H<<"\n255\n";
 for(auto&a:pix){
 V col=(a.a*(a.di+a.ind+V{.018,.016,.015})*(.28+.72*a.ao*a.ao)+a.spec*(.5+.5*a.ao))*V{.95,1,1.056};
 for(float x:{col.x,col.y,col.z}){float t=x*1.08f;float k=t*(2.51f*t+.03f)/(t*(2.43f*t+.59f)+.14f);out.put((char)roundf(255*powf(sat(k),.4545f)));}
 }
 cerr<<v<<j<<" done "<<omp_get_wtime()-st<<endl;
 }
}
