from pathlib import Path
import hashlib,sys
p=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(p)).encode()+b'\0'+p).hexdigest()=='0c9513e8b5077080e8b53a10df6c2ea4f89b180e'
s=p.decode()
s=s.replace('REUSE,HALT};','REUSE,HALT,TRY_BIRTH,FAIL_TEST};')
a=s.index('vector<Ins> program(){'); b=s.index('int main(){',a)
s=s[:a]+'''vector<Ins> program(){return {
 {ROOT,0},{BIRTH,1,0},{BIRTH,2,0},{BIRTH,3,0},{MOVE,5},
 {TRY_BIRTH,4,0},{JZ,14},{VERIFY,0,0},{VERIFY,1,0},{VERIFY,2,0},{VERIFY,3,0},
 {DROP,1},{TRY_BIRTH,4,0},{JZ,15},{FAIL_TEST},{STALE,1},{REUSE,1,4},
 {MOVE,0},{VERIFY,0,0},{VERIFY,2,0},{VERIFY,3,0},{VERIFY,4,0},{HALT}};}
int full=0,success=0,recovery_checks=0;
'''+s[b:]
needle='case TRAIN:'
assert s.count(needle)==1
s=s.replace(needle,'''case TRY_BIRTH:{auto h=handle_get(b),old=handle_get(a);auto gen=frame_text(sequence);auto bc=births,cc=copies,wc=frame_writes;
 vector<string> before;for(int k=0;k<slots*width;k++)before.push_back(frame_text(first+k));
 bool exhausted=false;Handle child{};try{child=allocate(&h);}catch(const runtime_error& e){if(string(e.what())!="pool full")throw;exhausted=true;}
 if(exhausted){need(births==bc&&copies==cc&&frame_writes==wc,"counter mutation");need(frame_text(sequence)==gen,"generation mutation");need(handle_get(a).b==old.b&&handle_get(a).g==old.g,"handle mutation");recovery_checks+=3;for(int k=0;k<slots*width;k++){need(frame_text(first+k)==before[k],"pool mutation");recovery_checks++;}put(flagword,1);full++;cout<<"FULL returned status 1 at cursor "<<cursor<<endl;}
 else{handle_set(a,child);put(flagword,0);success++;cout<<"SUCCESS returned status 0 at cursor "<<cursor<<endl;}break;}
case TRAIN:''')
a=s.index('need(births==4&&');b=s.index('for(int k=0;k<16;k++)',a)
s=s[:a]+'''need(births==5&&copies==52&&model_updates==0&&taken==1&&untaken==1&&full==1&&success==1&&cursor==0,"recovery census");cout<<"RECOVERY full "<<full<<" success "<<success<<" nonmutation_checks "<<recovery_checks<<endl;for(int r:{0,2,3,4})release(handle_get(r));'''+s[b:]
Path('recovery.cpp').write_text(s)
