from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js']:
 html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox']); pg=b.new_page(viewport={'width':1400,'height':900});errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.set_content(html)
 def nav(portal,page):
  pg.select_option('#portal-switch',portal);pg.locator('[data-page='+__import__('json').dumps(page)+']').click()
 def f(name):return pg.locator('[name='+__import__('json').dumps(name)+']')
 def submit(id):pg.locator('#lab-'+id+' button.primary').click()
 # UI: new CA policy, report-only, named location and selected user.
 nav('Entra','Conditional Access');pg.locator('[data-action="new:policies"]').click();f('name').fill('Require passkey for Alex');f('scope').select_option('Selected users');pg.locator('[name=includeUsers][value=u1]').check();f('control').select_option('Require phishing-resistant MFA');f('frequency').fill('1');submit('ca');assert pg.locator('#lab-ca').count()==0
 nav('Entra','Conditional Access | What If');f('user').select_option('u1');f('method').select_option('authenticator');submit('whatif');assert 'Report-only: Failure' in pg.locator('#lab-result').inner_text();assert pg.evaluate('db.logs.length===1') or pg.evaluate('!db.logs.some(l=>l.results)')
 # Turn policy on; sign-in fails until passkey registered.
 nav('Entra','Conditional Access');pg.get_by_role('button',name='Require passkey for Alex',exact=True).click();f('state').select_option('On');submit('ca')
 nav('Entra','Sign-in simulator');f('user').select_option('u1');submit('signin');assert 'Phishing-resistant authentication required' in pg.locator('#lab-result').inner_text()
 nav('Entra','Authentication registration');f('user').select_option('u1');f('method').select_option('fido');submit('register');assert 'Passkey (FIDO2)' in pg.locator('#main').inner_text()
 nav('Entra','Sign-in simulator');f('user').select_option('u1');f('method').select_option('fido');submit('signin');assert pg.evaluate('db.logs[0].status==="Success"');assert pg.evaluate('lab().sessions.at(-1).expires!==null')
 nav('Entra','Session management');f('user').select_option('u1');submit('revoke');assert pg.evaluate('lab().sessions.filter(s=>s.user==="u1").every(s=>s.revoked)')
 # TAP one time (Jamie, not targeted by new passkey policy).
 nav('Entra','Temporary Access Pass');f('user').select_option('u2');submit('tap');nav('Entra','Sign-in simulator');f('user').select_option('u2');f('method').select_option('tap');submit('signin');assert pg.evaluate('db.logs[0].status==="Success"&&lab().taps.at(-1).used');submit('signin');assert pg.evaluate('db.logs[0].status==="Failure"')
 # Risk control with a real stored risk and a named location.
 pg.evaluate('db.policies.push({id:"test-risk",name:"Risk test",scope:"All users",groups:[],exclude:[],app:"Microsoft 365",location:"Named: Canada",control:"Block access",state:"On",userRisk:"Medium"})');assert pg.evaluate('labEvaluate({user:"u1",app:"Microsoft 365",location:"Canada",method:"fido",client:"Browser",mfa:"yes"},true).results.some(r=>r.name==="Risk test"&&r.result==="Failure")');pg.evaluate('db.policies=db.policies.filter(p=>p.id!=="test-risk")')
 # Enrollment restriction enforcement via employee Company Portal.
 nav('Intune','Enrollment restrictions');f('personal').select_option('Block');submit('enrollsettings');nav('Employee','Employee workspace');f('actor').select_option('u3');pg.locator('#ext-actor button').click();nav('Employee','Company Portal');f('name').fill('LAB-FIN-01');f('ownership').select_option('Personal');submit('enroll');assert 'Personal devices blocked' in pg.locator('#lab-result').inner_text();f('ownership').select_option('Corporate');submit('enroll');assert pg.evaluate('db.devices.some(d=>d.name==="LAB-FIN-01"&&d.managed&&!d.compliant)');pg.evaluate('syncDevice(db.devices.find(d=>d.name==="LAB-FIN-01"))');assert pg.evaluate('!db.devices.find(d=>d.name==="LAB-FIN-01").compliant');pg.evaluate('let dd=db.devices.find(d=>d.name==="LAB-FIN-01");dd.updates=true;dd.encryption=true;syncDevice(dd)');assert pg.evaluate('db.devices.find(d=>d.name==="LAB-FIN-01").compliant')
 # Lockout and SSPR with two distinct verification methods.
 nav('Entra','SSPR configuration');f('scope').select_option('All');f('count').select_option('2');f('lockout').fill('2');submit('sspr');nav('Entra','Authentication registration');f('user').select_option('u3');f('method').select_option('email');submit('register');nav('Entra','Sign-in simulator');f('user').select_option('u3');f('password').select_option('Incorrect');submit('signin');submit('signin');assert pg.evaluate('db.logs[0].code==="50053"');nav('Employee','Password reset');pg.locator('[name=methods][value=authenticator]').check();submit('reset');assert 'Not enough' in pg.locator('#lab-result').inner_text();pg.locator('[name=methods][value=email]').check();submit('reset');assert 'lockout cleared' in pg.locator('#lab-result').inner_text();assert pg.evaluate('lab().attempts.u3.until===0')
 # Bulk onboarding provisions mailbox and rejects duplicate UPN.
 nav('Microsoft 365','Bulk user creation');f('lines').fill('Maya Brooks,maya,Finance,Microsoft 365 E3\nNoah Chen,noah,IT,Microsoft 365 E5');submit('bulk');assert 'Created 2 users' in pg.locator('#lab-result').inner_text();assert pg.evaluate('db.cloud.mailboxes.some(m=>m.address==="maya@northstar.example"&&m.available)');submit('bulk');assert 'duplicate UPN' in pg.locator('#lab-result').inner_text();assert not errors,errors;print('PASS: CA editor, report-only What If, enforcement, passkey registration, session revocation, one-use TAP, named location + risk, enrollment restriction, compliance sync, lockout, two-method SSPR, bulk onboarding and mailbox provisioning');b.close()
