import json, pathlib, subprocess, re, py_compile
r=pathlib.Path(__file__).resolve().parents[1]
for f in ['app.js','content.js','sw.js']:subprocess.run(['node','--check',str(r/f)],check=True)
paths=json.loads((r/'audio-index.json').read_text());assert len(paths)==331==len(set(paths));assert all((r/p).stat().st_size>100 for p in paths)
l=json.loads((r/'content.js').read_text().splitlines()[0][len('const LESSONS='):-1]);assert len(l)==20 and len({x['id'] for x in l})==20
for x in l:
 for s in ['reading','listening','grammar']:
  q=x[s+'Q'];assert q['answer'] not in q['wrong'] and len(set(q['wrong']))==len(q['wrong'])
 assert len(x['vocab'])==4
py_compile.compile(str(r/'backend/server.py'),doraise=True)
print('PASS: JS syntax, 20 lessons, 60 objective question structures, 331 audio files, backend Python syntax.')
