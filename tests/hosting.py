from pathlib import Path
from playwright.sync_api import sync_playwright
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
root=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(root)))
Thread(target=srv.serve_forever,daemon=True).start()
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':900});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(f'http://127.0.0.1:{srv.server_port}/');pg.wait_for_selector('#main h1');assert not errs,errs
  pg.screenshot(path='/mnt/data/HimalOps-v7-preview.png')
  pg.select_option('#portal-switch','Intune');pg.screenshot(path='/mnt/data/HimalOps-v7-intune.png')
  pg.select_option('#portal-switch','Automation');pg.locator('#sh-command').fill('New-MgUser -DisplayName "Hosted Test" -UserPrincipalName hosted.test@himalops.example -AccountEnabled');pg.locator('#sh-run button.primary').click();assert pg.evaluate('!!shUser("hosted.test@himalops.example")')
  pg.reload();assert pg.evaluate('!!shUser("hosted.test@himalops.example")');assert pg.evaluate('storageAvailable')
  pg.evaluate("shRun('Set-MgUserLicense -UserId hosted.test@himalops.example -AddLicenses @{SkuId=\"s0\"} -RemoveLicenses @()')")
  assert pg.evaluate('shUser("hosted.test@himalops.example").license!=="None"');assert pg.evaluate('db.cloud.mailboxes.some(m=>m.address==="hosted.test@himalops.example")')
  assert not errs,errs;print('PASS: HTTP hosting, external scripts, localStorage across reload, PowerShell license assignment and mailbox provisioning');b.close()
finally:srv.shutdown()
