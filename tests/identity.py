from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js']:
 html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox']);pg=b.new_page(viewport={'width':1400,'height':900});errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content(html)
 def nav(portal,page):
  pg.select_option('#portal-switch',portal);pg.locator('[data-page='+__import__('json').dumps(page)+']').click()
 nav('Entra','External identities');pg.locator('#lab-invite [name=name]').fill('Guest User');pg.locator('#lab-invite [name=email]').fill('guest@partner.example');pg.locator('#lab-invite button').click();uid=pg.evaluate('invitations().at(-1).user');assert pg.evaluate('invitations().at(-1).state==="Pending"');assert pg.evaluate('labEvaluate({user:invitations().at(-1).user,app:"Genesys Cloud",location:"Canada",method:"password",client:"Browser",password:"Correct"}).code==="LAB-GUEST-PENDING"')
 nav('Employee','Employee workspace');pg.locator('[name=actor]').select_option(uid);pg.locator('#ext-actor button').click();nav('Employee','Redeem guest invitation');pg.get_by_role('button',name='Accept invitation').click();assert pg.evaluate('invitations().at(-1).state==="Accepted"')
 nav('Entra','Administrator access test');pg.locator('[name=user]').select_option('u5');pg.locator('#lab-admincheck button').click();assert 'Denied' in pg.locator('#lab-result').inner_text();nav('Entra','Privileged access');pg.locator('[data-action="ext:pim:r2"]').click();nav('Entra','Administrator access test');pg.locator('[name=user]').select_option('u5');pg.locator('#lab-admincheck button').click();assert 'Allowed' in pg.locator('#lab-result').inner_text()
 nav('Entra','Workload identity test');pg.locator('#lab-workload button').click();assert 'Service principal not present' in pg.locator('#lab-result').inner_text();pg.evaluate('let a=ex().appsReg[0];a.consent="Granted";a.permission="Directory.Read.All";a.expiry="2099-12-31";a.service="test-sp";db.enterprise.push({id:"test-sp",name:"Test SP",sso:"OIDC",required:true,groups:[],users:[]})');pg.locator('#lab-workload button').click();assert 'access check passed' in pg.locator('#lab-result').inner_text();assert not errors,errors;print('PASS: B2B invitation + redemption; role denial then PIM activation; app consent, credential and service principal checks');b.close()
