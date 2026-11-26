from pathlib import Path
import subprocess,tempfile,shutil,json
root=Path('/home/user/llm-bench');target=Path('/home/user/integracja-partia01');stages=['partial-stage','shard05-stage','shard06-next','shard06-more','shard06-final'];conflicts=[];applied=[];new=[];skipped=[]
def head(rel):
 r=subprocess.run(['git','show','HEAD:'+rel],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
 return r.stdout if r.returncode==0 else None
for stage in stages:
 for p in sorted((Path('/home/user')/stage/'localbench/tasks').glob('*.py')):
  rel='localbench/tasks/'+p.name;dest=target/rel; incoming=p.read_bytes(); current=dest.read_bytes() if dest.exists() else None; base=head(rel)
  if incoming==current:continue
  if base is None:
   if current is None: dest.write_bytes(incoming);new.append((stage,rel));continue
   if p.name=='_english_review.py' and stage=='shard06-final':
    dest.write_bytes(incoming);applied.append((stage,rel,'supersedes earlier staging'));continue
   conflicts.append((stage,rel,'new file differs from existing'));continue
  if incoming==base:continue
  if current==base:dest.write_bytes(incoming);applied.append((stage,rel,'clean base'));continue
  with tempfile.TemporaryDirectory() as tmp:
   x=Path(tmp)/'current';b=Path(tmp)/'base';y=Path(tmp)/'incoming';x.write_bytes(current);b.write_bytes(base);y.write_bytes(incoming)
   proc=subprocess.run(['git','merge-file','-p',str(x),str(b),str(y)],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
   if proc.returncode==0:
    dest.write_bytes(proc.stdout);applied.append((stage,rel,'3-way'))
   else: conflicts.append((stage,rel,'overlapping changes'))
 # tests: copy with unique staging prefix; ignore special conftest, probes
 tests=Path('/home/user')/stage/'tests'
 if tests.exists():
  for p in tests.glob('test_*.py'):
   dest=target/'tests'/('staged_'+stage.replace('-','_')+'_'+p.name)
   shutil.copy2(p,dest)
print(json.dumps({'applied':applied,'new':new,'conflicts':conflicts},indent=2,ensure_ascii=False));(target/'merge-report.json').write_text(json.dumps({'applied':applied,'new':new,'conflicts':conflicts},indent=2,ensure_ascii=False))
