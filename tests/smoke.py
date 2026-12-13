from playwright.sync_api import sync_playwright
from pathlib import Path
import os
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js']:
 html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox']); pg=b.new_page(viewport={'width':1400,'height':900}); errors=[];pg.on('pageerror',lambda e: errors.append(str(e)));pg.set_content(html); pg.wait_for_timeout(200)
 print('initial errors',errors)
 ps=pg.evaluate('Object.fromEntries(Object.entries(portals).map(([k,v])=>[k,v.map(x=>x[0])]))')
 for portal, pages in ps.items():
  pg.select_option('#portal-switch',portal)
  for page in pages:
   pg.locator('#nav button').filter(has_text=page).last.click() if False else pg.locator('#nav button[data-page='+__import__('json').dumps(page)+']').click()
   assert pg.locator('#main h1').count(),page
 print('pages',sum(map(len,ps.values())), 'errors',errors)
 # exercise direct engine and UI through forms
 pg.select_option('#portal-switch','Active Directory');pg.locator('[data-page="AD users"]').click();pg.locator('[data-action="ext:new:ad"]').click();pg.locator('[name=name]').fill('Maya Brooks');pg.locator('[name=upn]').fill('maya@northstar.example');pg.locator('[name=dept]').fill('Finance');pg.locator('#ext-editor button.primary').click();pg.locator('[data-page="Entra Connect"]').click();pg.locator('[data-action="ext:adsync"]').click();assert pg.evaluate('db.users.some(u=>u.upn==="maya@northstar.example")')
 pg.select_option('#portal-switch','Entra');pg.locator('[data-page="Dynamic groups"]').click();pg.locator('[data-action="ext:new:dynamic"]').click();pg.locator('[name=group]').select_option('g2');pg.locator('[name=value]').fill('Finance');pg.locator('#ext-editor button.primary').click();assert pg.evaluate('db.groups.find(g=>g.id==="g2").members.includes(db.users.find(u=>u.upn==="maya@northstar.example").id)')
 pg.select_option('#portal-switch','Azure');pg.locator('[data-page="Virtual machines"]').click();pg.locator('[data-action="ext:new:vms"]').click();pg.locator('[name=name]').fill('VM-01');pg.locator('#ext-editor button.primary').click();assert pg.evaluate('ex().vms.length===1');pg.locator('[data-page="Azure role assignments"]').click();pg.locator('[data-action="ext:new:azureRoles"]').click();pg.locator('[name=user]').select_option('u1');pg.locator('[name=role]').select_option('Virtual Machine User Login');pg.locator('[name=scope]').select_option('rg1');pg.locator('#ext-editor button.primary').click();assert pg.evaluate('vmTest({user:"u1",vm:ex().vms[0].id})[0]')
 pg.select_option('#portal-switch','Automation');pg.locator('[data-page="Graph explorer"]').click();pg.locator('[name=verb]').select_option('POST');pg.locator('[name=body]').fill('{"displayName":"Graph User","userPrincipalName":"graph@northstar.example"}');pg.locator('#ext-graph button').click();assert pg.evaluate('db.users.some(u=>u.upn==="graph@northstar.example")')
 pg.locator('[data-page="PowerShell console"]').click();pg.locator('[name=command]').fill('Update-MgUser -UserId graph@northstar.example -AccountEnabled false');pg.locator('#ext-ps button').click();assert pg.evaluate('!db.users.find(u=>u.upn==="graph@northstar.example").enabled')
 pg.select_option('#portal-switch','SharePoint');pg.locator('[data-page="Site access test"]').click();pg.locator('[name=user]').select_option('u3');pg.locator('[name=site]').select_option('sp1');pg.locator('#ext-site button').click();assert 'passed' in pg.locator('#ext-result').inner_text()
 pg.select_option('#portal-switch','Microsoft 365');print('final errors',errors);assert not errors; b.close()
