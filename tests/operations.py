from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js','portal-experience.js','fluent-ui.js']:
 html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox']);pg=b.new_page(viewport={'width':1400,'height':900});errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content(html)
 def nav(portal,page):
  pg.select_option('#portal-switch',portal);pg.evaluate("document.querySelectorAll('#nav details').forEach(d=>d.open=true)");pg.locator('[data-page='+json.dumps(page)+']').click()
 def f(name):return pg.locator('#modal [name='+json.dumps(name)+']') if pg.locator('#modal form').count() else pg.locator('#main [name='+json.dumps(name)+']')
 def submit():pg.locator('#modal form button.primary' if pg.locator('#modal form').count() else '#main form button.primary').first.click()
 def queue():
  submit();assert pg.locator('#ops-request').count()==1;f('reason').fill('CHG-2001 approved business requirement');submit();assert pg.evaluate('ops().requests.at(-1).state')=='Pending'
 def review(decision='Approve'):
  r=pg.evaluate('ops().requests.at(-1).id');pg.locator('[data-action="ops:review:'+r+'"]').click();assert pg.locator('#ops-decision').count()==0;pg.select_option('#operator','u7' if pg.evaluate('ops().operator')=='u6' else 'u6');pg.locator('[data-action="ops:review:'+r+'"]').click();f('decision').select_option(decision);f('note').fill('Reviewed change scope and rollback');submit();assert pg.evaluate('ops().requests.at(-1).state')==('Applied' if decision=='Approve' else 'Rejected'),(pg.evaluate('ops().requests.at(-1)'),errors)
 assert pg.evaluate('db.users.some(u=>u.id==="u6"&&u.name==="Khem Paneru"&&u.upn==="khem.paneru@himalops.example")')
 pg.locator('#app-launcher').click();pg.locator('[data-center="Entra"]').click();assert pg.locator('#center-title').inner_text()=='Microsoft Entra admin center'
 assert pg.evaluate('db.users.some(u=>u.upn==="aashis.panti@himalops.example")&&db.assignments.filter(r=>["u6","u7"].includes(r.user)&&r.role==="Global Administrator").length===2')
 nav('Entra','Users');pg.locator('[data-action="new:users"]').click();f('name').fill('Lab Test');f('upn').fill('labtest');f('license').select_option('Microsoft 365 E3');submit();assert pg.evaluate('db.users.some(u=>u.upn==="labtest@himalops.example")&&db.cloud.mailboxes.some(m=>m.address==="labtest@himalops.example")')
 nav('Entra','Conditional Access');pg.locator('[data-action="new:policies"]').click();f('name').fill('Approval CA');f('scope').select_option('All users');f('state').select_option('On');f('control').select_option('Require compliant device');queue();assert not pg.evaluate('db.policies.some(p=>p.name==="Approval CA")');review();assert pg.evaluate('db.policies.some(p=>p.name==="Approval CA"&&p.state==="On")');assert pg.evaluate('db.audit.some(a=>a.actor==="aashis.panti@himalops.example"&&a.action.includes("review"))')
 nav('Intune','Windows compliance policies');pg.locator('[data-action="ops:new:rules"]').click();f('name').fill('Require Windows firewall');f('scope').select_option('All Windows devices');f('firewall').select_option('Yes');queue();review();assert pg.evaluate('ops().rules.length===1')
 nav('Intune','Device posture & reports');pg.locator('[data-action="ops:posture:d1"]').click();f('firewall').select_option('No');submit();pg.locator('[data-action="cloud:sync:d1"]').click();assert pg.evaluate('!db.devices.find(d=>d.id==="d1").compliant');assert 'Firewall required' in pg.locator('#main').inner_text();assert pg.evaluate('labEvaluate({user:"u1",device:"d1",app:"Microsoft 365",location:"Canada",method:"authenticator",client:"Browser",mfa:"yes"},true).code==="53000"')
 nav('Intune','Settings catalog');pg.locator('[data-action="ops:new:catalog"]').click();f('name').fill('Enable firewall');f('scope').select_option('All Windows devices');queue();review();nav('Intune','Device posture & reports');pg.locator('[data-action="cloud:sync:d1"]').click();assert pg.evaluate('db.devices.find(d=>d.id==="d1").compliant');assert pg.evaluate('labEvaluate({user:"u1",device:"d1",app:"Microsoft 365",location:"Canada",method:"authenticator",client:"Browser",mfa:"yes"},true).status==="Success"')
 nav('Entra','Device settings');f('scope').select_option('None');queue();review();assert pg.evaluate('ops().join.scope==="None"');assert pg.evaluate('!enrollment({user:"u1",name:"Blocked test",os:"Windows 11",ownership:"Corporate"})[0]')
 nav('Entra','Authentication method targeting');f('method').select_option('authenticator');f('scope').select_option('None');queue();review();assert pg.evaluate('!usable(db.users.find(u=>u.id==="u1"),"authenticator")')
 nav('Intune','Compliance policy settings');f('unassigned').select_option('Not compliant');queue();review('Reject');assert pg.evaluate('ops().compliance.unassigned==="Compliant"')
 nav('Intune','Windows update simulation');f('device').select_option('d4');f('age').fill('1');submit();assert 'Deferred' in pg.locator('#main').inner_text();f('device').select_option('d4');f('age').fill('4');submit();assert pg.evaluate('db.devices.find(d=>d.id==="d4").pendingRestart');f('device').select_option('d4');f('age').fill('4');f('restart').select_option('Yes');submit();assert pg.evaluate('!db.devices.find(d=>d.id==="d4").pendingRestart')
 nav('Entra','Roles & administrators');pg.locator('[data-action="new:assignments"]').click();f('role').select_option('Groups Administrator');f('user').select_option('u1');f('kind').select_option('Active');queue();assert not pg.evaluate('db.assignments.some(a=>a.user==="u1"&&a.role==="Groups Administrator")');review();assert pg.evaluate('db.assignments.some(a=>a.user==="u1"&&a.role==="Groups Administrator")')
 nav('Intune','Managed devices');pg.locator('[data-action="ws:device:d2"]').click();pg.locator('[data-action="cloud:wipe:d2"]').click();assert pg.locator('#ops-request').count()==1;f('reason').fill('CHG-2002 authorized lost device wipe');submit();assert pg.evaluate('db.devices.find(d=>d.id==="d2").managed');review();assert pg.evaluate('!db.devices.find(d=>d.id==="d2").managed')
 # smoke all navigation (shared entries included)
 allpages=pg.evaluate('Object.entries(portals).map(([p,ls])=>[p,ls.map(x=>x[0])])');count=0
 for portal,ls in allpages:
  for page in ls:pg.evaluate("([p,t])=>{portal=p;go(t)}",[portal,page]);count+=1
 assert not errors,errors
 print('PASS:',count,'navigation entries; user/mailbox creation, CA request and separate review, self-approval prevention, audit attribution, Windows compliance, catalog remediation, device join restriction, MFA targeting, rejection, CA compliance enforcement, update ring deferral and restart, role assignment approval, device wipe approval.');b.close()

