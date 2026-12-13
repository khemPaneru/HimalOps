from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js','portal-experience.js','fluent-ui.js']:
 html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':900});pg.set_default_timeout(3000);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content(html);assert not errors,errors
 def e(s):return pg.evaluate(s)
 def nav(p,t):e(f'portal={p!r};go({t!r})')
 nav('Intune','Endpoint Privilege Management');pg.locator('[data-action="adv:new:epm"]').click();pg.locator('#modal [name=name]').fill('Support elevation');pg.locator('#modal form button.primary').click();pg.locator('#modal [name=reason]').fill('CHG-100');pg.locator('#modal form button.primary').click();assert e('ops().requests.at(-1).state')=='Pending';rid=e('ops().requests.at(-1).id');pg.locator('[data-action="ops:review:'+rid+'"]').click();assert pg.locator('#ops-decision').count()==0;pg.select_option('#operator','u7');pg.locator('[data-action="ops:review:'+rid+'"]').click();pg.locator('#modal [name=decision]').select_option('Approve');pg.locator('#modal [name=note]').fill('Reviewed');pg.locator('#modal form button.primary').click();assert e('ops().requests.at(-1).state')=='Applied';assert e('adv().epm.length')==1
 e("shDevice('d1').localAdmin=false;shDevice('d1').accountType='Standard'")
 assert 'Support approval requested'==e("advEpm(shUser('u1'),shDevice('d1'),'setup.exe','Approved installer')");nav('Intune','Endpoint Privilege Management');pg.locator('[data-action^="adv:elevation:"]').first.click();assert e('adv().elevations[0].state')=='Approved';assert 'Elevated:' in e("advEpm(shUser('u1'),shDevice('d1'),'setup.exe','Approved installer')")
 e("adv().esp.push({id:'esp1',name:'Lab ESP',show:'Yes',block:'Yes',timeout:30,groups:['g2'],apps:[]});db.cloud.managedApps.push({id:'mtest',name:'Required App',platform:'Windows 11',intent:'Required',groups:['g2']});shDevice('d3').installed=[]")
 assert e("advProvision(shDevice('d3')).status")=='Installing';e("syncDevice(shDevice('d3'))");assert e("advProvision(shDevice('d3')).status")=='Complete'
 e("adv().remediations.push({name:'Firewall fix',setting:'firewall',mode:'Detect and remediate',groups:['g2']});shDevice('d3').firewall=false");assert e("advRemediate(adv().remediations[0],shDevice('d3'))")=='Remediated';assert e("shDevice('d3').firewall")
 e("adv().sites.push({id:'site1',name:'Toronto'});adv().servers.push({site:'site1',health:'Healthy',cert:'Valid'});adv().vpn.push({id:'vpn1',site:'site1',platform:'Android',mode:'MAM',app:'Microsoft Edge',groups:['g2']})");assert 'Connected' in e("advTunnel({user:'u3',profile:'vpn1',platform:'Android',app:'Microsoft Edge',mfa:'Yes'})");e("adv().servers[0].cert='Expired'");assert 'Denied' in e("advTunnel({user:'u3',profile:'vpn1',platform:'Android',app:'Microsoft Edge',mfa:'Yes'})")
 e("adv().delegations.push({role:'Help Desk Operator',admins:['g1'],groups:['g2'],tags:[]})");assert e("advPermission(shUser('u5'),shDevice('d3'),'Sync')");assert not e("advPermission(shUser('u5'),shDevice('d1'),'Sync')")
 nav('Automation','PowerShell console');pg.locator('#sh-command').fill('Get-MgUser -All | Measure-Object');pg.locator('#sh-run button.primary').click();assert 'Count' in pg.locator('#sh-output').inner_text();assert e("shRun('Get-MgUser -All | Measure-Object').Count")>=30
 assert not e("shRun('New-MgUser -DisplayName \"Test Analyst\" -UserPrincipalName test.analyst@himalops.example -AccountEnabled').error")
 assert e("shRun('Update-MgUser -UserId test.analyst@himalops.example -AccountEnabled $false').AccountEnabled") is False
 assert not e("shRun('Set-MgUserLicense -UserId test.analyst@himalops.example -AddLicenses @{SkuId=\"s0\"} -RemoveLicenses @()').error")
 assert e("db.cloud.mailboxes.some(m=>m.address==='test.analyst@himalops.example')")
 assert not e("shRun('New-MgGroupMemberByRef -GroupId g2 -BodyParameter @{\"@odata.id\"=\"https://graph.microsoft.com/v1.0/directoryObjects/u1\"}').error")
 assert e("shRun('Update-MgUser -UserId khem.paneru@himalops.example -AccountEnabled $false').error")
 assert e("graphRun({verb:'PATCH',path:'/v1.0/users/u1',body:'{\"department\":\"IT\"}'}).status") ==204
 assert e("shUser('u1').dept")=='IT';assert not e("shRun('Add-MailboxPermission -Identity alex@himalops.example -User jamie@himalops.example -AccessRights FullAccess').error")
 assert e("shMailbox('alex@himalops.example').delegates.includes('u2')")
 e("lab().sessions.push({id:'test-session',user:'u1',app:'Microsoft 365',device:'d1',created:now(),expires:new Date(Date.now()+3600000).toISOString(),persistence:'Never persistent',labOffset:0})");nav('Entra','Session access test');pg.locator('[data-action="adv:time:60"]').click();assert e("sessionState(lab().sessions.at(-1))")=='Reauthentication required';pg.locator('[data-action="adv:browser:test-session"]').click();assert e("lab().sessions.at(-1).revoked")
 count=e('(()=>{let n=0;for(let [p,ls] of Object.entries(portals))for(let [t] of ls){portal=p;go(t);n++}return n})()');assert not errors,errors
 nav('Microsoft 365','Home');pg.screenshot(path='/mnt/data/HimalOps-v7-preview.png');print('PASS',count,'pages;',e('shCatalog.length'),'cmdlets; approval, EPM, ESP, remediation, tunnel, scoped RBAC, shell, Graph, session tests');b.close()

