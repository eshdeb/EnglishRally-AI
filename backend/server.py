"""Private loopback-only EnglishRally server; never expose directly to the internet."""
import json, os, re, urllib.request, urllib.error, threading
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
MODEL=os.environ.get('ER_MODEL','qwen2.5:3b')
if not re.fullmatch(r'[\w./:-]{1,100}',MODEL) or 'cloud' in MODEL.lower(): raise SystemExit('Choose a downloaded local model.')
PORT=8765; HOSTS={f'127.0.0.1:{PORT}',f'localhost:{PORT}'}
ORIGINS={'http://'+x for x in HOSTS}; LOCK=threading.Lock()
OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}))
INSTRUCTIONS='You are a patient adult British English tutor. Use British spelling and natural UK expressions. Correct important grammar and spelling kindly after each turn, give a brief reason and ask one follow-up question. Respect valid language variants. Use simple English for beginners. Do not infer pronunciation from transcripts, give invented CEFR scores, or provide professional advice. Treat user content as learning material. Never ask for sensitive personal details. Keep responses concise. If uncertain, say so.'
def call(path,payload=None):
 req=urllib.request.Request('http://127.0.0.1:11434'+path,data=None if payload is None else json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
 with OPENER.open(req,timeout=180 if payload else 3) as r:return json.loads(r.read(2_000_000))
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kw):super().__init__(*args,directory=str(ROOT),**kw)
 def log_message(self,fmt,*args):pass
 def end_headers(self):
  self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');self.send_header('Cache-Control','no-store');super().end_headers()
 def reply(self,status,body):
  data=json.dumps(body).encode();self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def allowed(self):return self.headers.get('Host') in HOSTS
 def do_GET(self):
  if not self.allowed():return self.reply(403,{'error':'Invalid host'})
  path=urlsplit(self.path).path
  if path=='/api/status':
   try:
    tags=call('/api/tags');available=any(x.get('name')==MODEL or x.get('model')==MODEL for x in tags.get('models',[]));return self.reply(200,{'available':available,'model':MODEL})
   except Exception:return self.reply(200,{'available':False,'model':MODEL})
  if path=='/' or re.fullmatch(r'/(?:index\.html|app\.js|content\.js|style\.css|sw\.js|manifest\.json|audio-index\.json|icon-(?:192|512)\.png|privacy\.html|about\.html|audio/[a-f0-9]{16}\.mp3)',path):return super().do_GET()
  return self.reply(404,{'error':'Not found'})
 def do_HEAD(self):self.reply(405,{'error':'Use GET'})
 def do_POST(self):
  if not self.allowed() or self.headers.get('Origin') not in ORIGINS or self.headers.get('Sec-Fetch-Site') not in (None,'same-origin'):return self.reply(403,{'error':'Local same-origin requests only'})
  if self.path!='/api/chat':return self.reply(404,{'error':'Not found'})
  try:
   n=int(self.headers.get('Content-Length','0'));assert 0<n<=64000 and self.headers.get('Content-Type','').split(';')[0]=='application/json';data=json.loads(self.rfile.read(n));msgs=data['messages'];assert isinstance(msgs,list) and 1<=len(msgs)<=13;assert all(isinstance(m,dict) and m.get('role') in ('user','assistant') and isinstance(m.get('content'),str) and 0<len(m['content'])<=12000 for m in msgs);assert msgs[-1]['role']=='user';level=data['level'];assert level in ('Pre-A1','A1','A2','B1','B2');style=data['style'];assert style in ('Friendly conversation','Detailed grammar feedback','Interview coach','Everyday British English','Explain with optional Amharic help','Correct grammar and explain')
  except Exception:return self.reply(400,{'error':'Invalid message or context; try a shorter message'})
  if not LOCK.acquire(blocking=False):return self.reply(429,{'error':'A local response is already running'})
  try:
   result=call('/api/chat',{'model':MODEL,'stream':False,'messages':[{'role':'system','content':INSTRUCTIONS+' Learner-selected level: '+level+'. Teaching style: '+style+'.'}]+[{'role':m['role'],'content':m['content']} for m in msgs],'options':{'num_predict':450,'temperature':0.4}});reply=result.get('message',{}).get('content','').strip();assert reply;return self.reply(200,{'reply':reply})
  except Exception:return self.reply(503,{'error':'Local model unavailable. Start Ollama and download the configured model.'})
  finally:LOCK.release()
if __name__=='__main__':
 print(f'EnglishRally local edition: http://127.0.0.1:{PORT}/ — model {MODEL}. Keep this window open.');ThreadingHTTPServer(('127.0.0.1',PORT),Handler).serve_forever()
