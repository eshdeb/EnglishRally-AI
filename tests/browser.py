import os, threading, pathlib
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(r)));threading.Thread(target=s.serve_forever,daemon=True).start()
try:
 with sync_playwright() as p:
  engine=os.getenv('ER_BROWSER','chromium');kw={}
  if engine=='chromium' and os.getenv('CHROMIUM'):kw={'executable_path':os.getenv('CHROMIUM'),'args':['--no-sandbox']}
  with getattr(p,engine).launch(**kw) as browser:
   ctx=browser.new_context(viewport={'width':390,'height':844});page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(f'http://127.0.0.1:{s.server_port}/');page.locator('[data-nav=reading]').click();page.locator('[data-act=answer]').first.click();assert page.locator('.result').inner_text();page.reload();assert page.evaluate('d.events.length')==1
   page.locator('[data-nav=writing]').click();page.locator('#draft').fill('Yesterday I go to shopping');page.on('dialog',lambda d:d.accept());page.locator('[data-act=check]').click();assert 'went shopping' in page.locator('#feedback').inner_text()
   page.locator('[data-nav=assessment]').click();page.locator('[data-act=startassessment]').click()
   for i in range(15):page.locator('[data-act=assessmentskip]').click()
   assert 'insufficient evidence' in page.locator('main').inner_text();assert page.evaluate('d.events.length')==1
   page.wait_for_function('!!navigator.serviceWorker.controller',timeout=120000);ctx.set_offline(True);page.reload();page.locator('[data-nav=reading]').click();assert page.locator('.passage').inner_text();assert page.evaluate('async()=>{const r=await fetch(Object.values(CLIPS)[0],{headers:{Range:"bytes=0-31"}});return r.status===206&&(await r.arrayBuffer()).byteLength===32}');assert not errors,errors
   print('PASS',engine,'navigation, quiz persistence, rule correction, skipped assessment, offline shell and audio range')
finally:s.shutdown()
