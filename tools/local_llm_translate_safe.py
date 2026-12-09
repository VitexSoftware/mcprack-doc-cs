import concurrent.futures, pathlib, subprocess, re, time
EN=pathlib.Path('/home/vitex/Projects/VitexSoftware/mcprack-doc-en')
files=sorted(EN.glob('source/**/*.rst'))
outdir=pathlib.Path('.translations2'); outdir.mkdir(exist_ok=True)
prompt='''Přelož všechen uživatelsky čitelný text v tomto RST souboru do češtiny. ZACHOVEJ přesně každý directive, option, anchor, toctree path, odkaz, code block, příkaz, JSON, env var, scope, route, package/product/server name a technický identifikátor. Přelož pouze nadpisy a věty. Neměň pořadí ani počet sekcí. Vrať pouze úplný RST soubor. Nevracej vysvětlení ani Markdown fences. Pozor: mcprack-management je vestavěná katalogová položka zajištěná při OAUTH_ENABLED=true; podléhá ACL a výběru a její nástroje jsou v aggregate jen po výběru. Samostatný záznam není automaticky ve všech konfiguracích.\n\n'''
def one(f):
 p=subprocess.run(['ollama','run','mistral:latest','--nowordwrap'],input=prompt+f.read_text(),text=True,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=1400)
 o=p.stdout.strip()
 if len(o)<300: return str(f),'short'
 q=outdir/f.relative_to(EN/'source');q.parent.mkdir(parents=True,exist_ok=True);q.write_text(o+'\n');return str(f),'ok'
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for x in concurrent.futures.as_completed([ex.submit(one,f) for f in files]):
  try: print(*x.result(),flush=True)
  except Exception as e: print('ERR',e,flush=True)
