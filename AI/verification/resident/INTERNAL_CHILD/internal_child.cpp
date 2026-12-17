// Fixed-size internal lifecycle test, no external spawn commands.
#include "backend_prefix.hpp"
constexpr int first=1152, width=24, slots=4, sequence=1149;
const string emptyword(192,'0');
QG q(int v,int d=1){Z n,den;for(int k=0;k<abs(v);k++)n=plusz(n,one());if(v<0)n=negz(n);for(int k=0;k<d;k++)den=plusz(den,one());return {norm({n,den}),{{},one()}};}
void put(int a,int v,int d=1){storeq(a,q(v,d));}
int compare(int a,int b){return cmpg(loadq(a),loadq(b));}
void copyw(int d,int a){storeq(d,loadq(a));}
void addw(int d,int a,int b,bool sub=false){storeq(d,addg(loadq(a),sub?negg(loadq(b)):loadq(b)));}
void mulw(int d,int a,int b){storeq(d,mulg(loadq(a),loadq(b)));}
void need(bool b,const char* why){if(!b)throw runtime_error(why);}
struct Handle{int b;string g;};
long long births=0,copies=0,model_updates=0,model_checks=0,ports=0;
void live(Handle h){need(h.b>=first&&h.b<first+slots*width&&(h.b-first)%width==0,"invalid handle");need(frame_text(h.b+22)!=emptyword&&frame_text(h.b+23)==h.g,"stale handle");}
Handle allocate(const Handle* p){if(p)live(*p);int b=-1;for(int a=first;a<first+slots*width;a+=width)if(frame_text(a+22)==emptyword){b=a;break;}need(b>=0,"pool full");for(int k=0;k<width;k++)frame_store(b+k,emptyword);if(p){for(int k=0;k<13;k++){copyw(b+k,p->b+k);copies++;}}else{int w[]={1,0,0,0,1,0,1,1,-1,0,0,1};for(int k=0;k<12;k++)put(b+k,w[k]);put(b+12,-1,2);}put(b+21,1,2);storeq(sequence,addg(loadq(sequence),q(1)));copyw(b+23,sequence);put(b+22,1);births++;return {b,frame_text(b+23)};}
void release(Handle h){live(h);for(int k=0;k<width;k++)frame_store(h.b+k,emptyword);}
int predict(Handle h,int x,int y){live(h);int b=h.b;put(b+13,x);put(b+14,y);for(int k=0;k<3;k++){mulw(b+15+k,b+3*k,b+13);mulw(b+19,b+3*k+1,b+14);addw(b+15+k,b+15+k,b+19);addw(b+15+k,b+15+k,b+3*k+2);if(compare(b+15+k,b+20)<0)copyw(b+15+k,b+20);}copyw(b+18,b+12);for(int k=0;k<3;k++){mulw(b+19,b+9+k,b+15+k);addw(b+18,b+18,b+19);}return compare(b+18,b+20)>0;}
using Labels=array<int,4>;
void verify(Handle h,Labels y){for(int k=0;k<4;k++){need(predict(h,k/2,k%2)==y[k],"prediction mismatch");model_checks++;}}
Handle request(Handle p,Labels y){for(int k=0;k<4;k++)if(predict(p,k/2,k%2)!=y[k]){auto h=allocate(&p);cout<<"SPAWN mismatch sample "<<k<<" parent "<<p.b<<" child "<<h.b<<" cursor "<<cursor<<endl;return h;}cout<<"NO_SPAWN task already satisfied cursor "<<cursor<<endl;return p;}
void train(Handle h,Labels y){int b=h.b;for(int e=1;e<=40;e++){int err=0;for(int k=0;k<4;k++)if(predict(h,k/2,k%2)!=y[k]){err++;model_updates++;for(int j=0;j<3;j++){mulw(b+19,b+15+j,b+21);addw(b+9+j,b+9+j,b+19,!y[k]);}addw(b+12,b+12,b+21,!y[k]);}if(!err){cout<<"TRAIN slot "<<b<<" epochs "<<e<<endl;return;}}throw runtime_error("budget");}
void move_to(int t){while(cursor!=t){if(cursor<t){ports+=event3(cursor,false);cursor++;}else{cursor--;ports+=event3(cursor,true);}}frame_cache.clear();}
vector<string> snapshot(Handle h){live(h);vector<string> s;for(int k=0;k<13;k++)s.push_back(frame_text(h.b+k));return s;} // verification only
void same(Handle h,const vector<string>& s){need(snapshot(h)==s,"parameter isolation");model_checks+=13;}
int main(){try{initialize();frame_init();Labels A{0,0,0,1},O{0,1,1,1},X{0,1,1,0},NAND{1,1,1,0};auto p=allocate(nullptr);auto ps=snapshot(p);auto unchanged=request(p,A);need(unchanged.b==p.b&&births==1,"false spawn");move_to(5);auto c=request(p,O);same(c,ps);train(c,O);verify(c,O);same(p,ps);auto cs=snapshot(c);move_to(10);auto g=request(c,X);same(g,cs);train(g,X);verify(g,X);same(c,cs);same(p,ps);auto gs=snapshot(g);release(c);for(int k=0;k<width;k++){need(frame_text(c.b+k)==emptyword,"release");model_checks++;}auto n=request(p,NAND);need(n.b==c.b&&n.g!=c.g,"reuse generation");bool stale=false;try{live(c);}catch(const runtime_error&){stale=true;}need(stale,"stale accepted");train(n,NAND);verify(n,NAND);same(g,gs);same(p,ps);move_to(0);verify(p,A);verify(g,X);verify(n,NAND);same(p,ps);same(g,gs);release(p);release(g);release(n);frame_store(sequence,emptyword);size_t changed=0;
#pragma omp parallel for reduction(+:changed)
 for(size_t i=0;i<packed.size();i++)changed+=packed[i]!=0x55;
 need(!changed,"final clear");cout<<"PASS births "<<births<<" inherited "<<copies<<" model_updates "<<model_updates<<" model_checks "<<model_checks<<" port_updates "<<ports<<" frame_reads "<<frame_reads<<" scatter "<<frame_writes<<" nonidentity "<<changed<<endl;return 0;}catch(const exception& e){cerr<<"FAIL "<<e.what()<<endl;return 1;}}
