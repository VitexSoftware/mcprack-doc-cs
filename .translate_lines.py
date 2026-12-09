from pathlib import Path
import re,json,subprocess,concurrent.futures,time
stop=re.compile(r'\b(the|and|with|from|for|this|that|your|you|when|then|where|which|only|must|should|will|can|are|is|was|were|available|enabled|disabled|required|optional|default)\b',re.I)
entries=[]
for f in sorted(Path('source').rglob('*.rst')):
 ls=f.read_text().splitlines(); incode=False
 for n,l in enumerate(ls):
  if re.match(r'^\s*\.\. (code-block|literalinclude|include|image|raw|math)::',l): incode=True
  elif incode and l.strip() and not l.startswith('   '): incode=False
  if incode: continue
  s=l.strip()
  if not s or re.match(r'^(\.\.|:|[=\-~^`#*_]{3,}$)',s):continue
  if stop.search(l): entries.append({'id':len(entries),'file':str(f),'line':n,'src':l})
print('entries',len(entries),flush=True)
manifest=Path('.translation-lines.json'); manifest.write_text(json.dumps(entries,ensure_ascii=False))

def chunk(items):
 lines='\n'.join(f'[{x["id"]}] {x["src"]}' for x in items)
 prompt='''Přelož následující číslované řádky technické dokumentace do češtiny. Výstup musí mít PŘESNĚ jeden řádek pro každý vstup, stejné [číslo] a beze změny pořadí. Zachovej technické identifikátory, příkazy, názvy balíčků/produktů/serverů, proměnné, cesty, URL, role RST, dvojité backticky a odkaz :doc:`…` beze změny. Přelož jen přirozený anglický text. Nevkládej úvod, závěr ani Markdown.\n\n'''+lines
 p=subprocess.run(['ollama','run','qwen2.5-coder:7b','--nowordwrap'],input=prompt,text=True,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=700)
 found={}
 for line in p.stdout.splitlines():
  m=re.match(r'^\[(\d+)\]\s?(.*)$',line.strip())
  if m and int(m.group(1)) in {x['id'] for x in items}: found[int(m.group(1))]=m.group(2)
 return found

batches=[entries[i:i+55] for i in range(0,len(entries),55)]
allout={}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 futs=[ex.submit(chunk,b) for b in batches]
 for i,fut in enumerate(concurrent.futures.as_completed(futs)):
  try:
   d=fut.result();allout.update(d);print('batch complete',len(d),'total',len(allout),flush=True)
  except Exception as e: print('ERR',e,flush=True)
Path('.translation-output.json').write_text(json.dumps(allout,ensure_ascii=False,indent=2))
