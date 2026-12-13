from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js','portal-experience.js','fluent-ui.js']:
 html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':900});pg.set_default_timeout(4000);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content(html);assert not errors,errors
 def nav(portal,page):
  pg.select_option('#portal-switch',portal);pg.evaluate("document.querySelectorAll('#nav details').forEach(d=>d.open=true)");pg.locator('[data-page='+json.dumps(page)+']').click()
 def f(n):return pg.locator('#modal [name='+json.dumps(n)+']')
 def submit():pg.locator('#modal form button.primary').click()
 assert pg.evaluate('db.users.length')>=30;pg.screenshot(path='/tmp/himalops-v7-workspace-test.png')
 nav('Microsoft 365','Users');pg.locator('[data-action="ws:newuser"]').click()
 for k,v in {'first':'Chris','last':'Demo','name':'Chris Demo','username':'chris.demo','dept':'IT','job':'Analyst'}.items():f(k).fill(v)
 submit();f('license').select_option('Microsoft 365 E3');submit();submit();assert pg.evaluate('db.users.some(u=>u.upn==="chris.demo@himalops.example") && db.cloud.mailboxes.some(m=>m.address==="chris.demo@himalops.example")'),errors
 pg.locator('.object-tabs [data-action="ws:tab:Properties"]').click();pg.locator('#ws-profile [name="job"]').fill('Senior Analyst');pg.locator('#ws-profile button.primary').click();assert pg.evaluate('db.users.find(u=>u.upn==="chris.demo@himalops.example").job')=='Senior Analyst'
 pg.locator('[data-action="ws:tab:Groups"]').click();pg.locator('#ws-membership [name="group"]').select_option('g1');pg.locator('#ws-membership button.primary').click();assert pg.evaluate('db.groups.find(g=>g.id==="g1").members.includes(db.users.find(u=>u.upn==="chris.demo@himalops.example").id)')
 pg.locator('[data-action="ws:tab:Licenses"]').click();pg.locator('#ws-license [name="license"]').select_option('None');pg.locator('#ws-license button.primary').click();assert pg.evaluate('!db.cloud.mailboxes.find(m=>m.address==="chris.demo@himalops.example").available')
 pg.locator('#global-search').fill('HO-LAP-101');pg.locator('[data-ws-hit="device"]').click();assert pg.locator('h1').inner_text()=='HO-LAP-101';pg.locator('[data-action="ws:tab:Device compliance"]').click();assert 'Manage device posture' in pg.locator('#main').inner_text();pg.locator('[data-action="ws:tab:Recovery keys"]').click();assert 'Fictional recovery key' in pg.locator('#main').inner_text()
 # Use original approval path and assert both reviewers are independent.
 nav('Entra','Conditional Access');pg.locator('[data-action="new:policies"]').click();f('name').fill('V6 Test CA');f('scope').select_option('All users');f('state').select_option('On');submit();f('reason').fill('Test change review');submit();assert pg.evaluate('ops().requests.at(-1).state')=='Pending';r=pg.evaluate('ops().requests.at(-1).id');pg.locator('[data-action="ops:review:'+r+'"]').click();assert pg.locator('#ops-decision').count()==0;pg.select_option('#operator','u7');pg.locator('[data-action="ops:review:'+r+'"]').click();f('decision').select_option('Approve');f('note').fill('Reviewed test');submit();assert pg.evaluate('ops().requests.at(-1).state')=='Applied'
 count=pg.evaluate('(()=>{let n=0;for(let [p,ls] of Object.entries(portals))for(let [t] of ls){portal=p;go(t);n++}return n})()');assert not errors,errors
 print('PASS',count,'pages, workforce, wizard, mailbox, profile, group, license, global search, device blade, approval');b.close()

