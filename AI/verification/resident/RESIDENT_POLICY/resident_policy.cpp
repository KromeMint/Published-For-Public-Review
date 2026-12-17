// Bounded resident bytecode for the previously tested toy classifier lifecycle.
#include "child_prefix.hpp"
constexpr int codebase=800, taskbase=600, handles=620, pcword=640, flagword=641;
enum Op{ROOT=1,ALIAS,MISS,JZ,BIRTH,TRAIN,VERIFY,MOVE,DROP,STALE,REUSE,HALT};
using Ins=array<int,4>;
int ri(int addr){string s=frame_text(addr);int x=0;for(int i=47;i>=0;i--){need(i<8||s[i]=='0',"integer range");x=3*x+(s[i]=='2'?-1:s[i]-'0');}need(s.substr(48)==string(144,'0')&&x>=0&&x<3281,"invalid integer");return x;}
void handle_set(int r,Handle h){need(r>=0&&r<5,"handle register");put(handles+2*r,h.b);frame_store(handles+2*r+1,h.g);}
Handle handle_get(int r){need(r>=0&&r<5,"handle register");return {ri(handles+2*r),frame_text(handles+2*r+1)};}
Labels labels(int t){need(t>=0&&t<4,"task index");Labels y;for(int k=0;k<4;k++){y[k]=ri(taskbase+4*t+k);need(y[k]<=1,"label");}return y;}
vector<Ins> program(){vector<Ins> p;auto emit=[&](int o,int a=0,int b=0,int c=0){p.push_back({o,a,b,c});};auto adapt=[&](int d,int parent,int task){emit(ALIAS,d,parent);emit(MISS,parent,task);int j=p.size();emit(JZ);emit(BIRTH,d,parent);emit(TRAIN,d,task);p[j][1]=p.size();emit(VERIFY,d,task);};emit(ROOT,0);adapt(4,0,0);emit(MOVE,5);adapt(1,0,1);emit(VERIFY,0,0);emit(MOVE,10);adapt(2,1,2);emit(VERIFY,1,1);emit(DROP,1);adapt(3,0,3);emit(STALE,1);emit(REUSE,1,3);emit(VERIFY,2,2);emit(VERIFY,0,0);emit(MOVE,0);emit(VERIFY,0,0);emit(VERIFY,2,2);emit(VERIFY,3,3);emit(HALT);return p;}
int main(){try{initialize();frame_init();int n=0;{auto p=program();n=p.size();need(codebase+4*n<first,"code region");for(int i=0;i<n;i++)for(int k=0;k<4;k++)put(codebase+4*i+k,p[i][k]);}int y[]={0,0,0,1,0,1,1,1,0,1,1,0,1,1,1,0};for(int k=0;k<16;k++)put(taskbase+k,y[k]);put(pcword,0);int fetched=0,taken=0,untaken=0;bool halt=false;while(!halt){need(fetched<100,"instruction budget");int pc=ri(pcword);need(pc<n,"pc range");Ins in;for(int k=0;k<4;k++)in[k]=ri(codebase+4*pc+k);fetched++;put(pcword,pc+1);auto [o,a,b,c]=in;switch(o){
case ROOT:handle_set(a,allocate(nullptr));break;
case ALIAS:handle_set(a,handle_get(b));break;
case MISS:{auto h=handle_get(a);auto ys=labels(b);int errors=0;for(int k=0;k<4;k++)errors+=predict(h,k/2,k%2)!=ys[k];put(flagword,errors);cout<<"MISS task "<<b<<" count "<<errors<<" cursor "<<cursor<<endl;break;}
case JZ:need(a<n,"branch range");if(ri(flagword)==0){put(pcword,a);taken++;}else untaken++;break;
case BIRTH:{auto h=handle_get(b);handle_set(a,allocate(&h));break;}
case TRAIN:train(handle_get(a),labels(b));break;
case VERIFY:verify(handle_get(a),labels(b));break;
case MOVE:need(a<=110,"cursor range");move_to(a);break;
case DROP:release(handle_get(a));break;
case STALE:{bool rejected=false;try{live(handle_get(a));}catch(const runtime_error&){rejected=true;}need(rejected,"stale handle accepted");break;}
case REUSE:{auto old=handle_get(a),fresh=handle_get(b);need(old.b==fresh.b&&old.g!=fresh.g,"generation reuse");break;}
case HALT:halt=true;break;
default:throw runtime_error("unknown opcode");}}
need(births==4&&copies==39&&model_updates==35&&taken==1&&untaken==3,"lifecycle census");need(handle_get(0).b==handle_get(4).b,"false birth");for(int r:{0,2,3})release(handle_get(r));for(int k=0;k<16;k++)frame_store(taskbase+k,emptyword);for(int k=0;k<10;k++)frame_store(handles+k,emptyword);for(int k=0;k<4*n;k++)frame_store(codebase+k,emptyword);for(int k:{pcword,flagword,sequence})frame_store(k,emptyword);size_t changed=0;
#pragma omp parallel for reduction(+:changed)
for(size_t i=0;i<packed.size();i++)changed+=packed[i]!=0x55;
need(changed==0,"final clear");cout<<"PASS program_words "<<4*n<<" fetched "<<fetched<<" taken "<<taken<<" untaken "<<untaken<<" births "<<births<<" copies "<<copies<<" updates "<<model_updates<<" checks "<<model_checks<<" ports "<<ports<<" frame_reads "<<frame_reads<<" scatter "<<frame_writes<<" nonidentity "<<changed<<endl;return 0;}catch(const exception& e){cerr<<"FAIL "<<e.what()<<endl;return 1;}}
