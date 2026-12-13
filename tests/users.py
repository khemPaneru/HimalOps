from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js']:
 html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox']);pg=b.new_page();errors=[];pg.on('pageerror',lambda e: errors.append(str(e)));pg.set_content(html)
 pg.locator('[data-page="Users"]').click();pg.locator('[data-action="new:users"]').click();pg.locator('#editor button.primary').click();assert pg.locator('#editor-error').is_visible()
 pg.locator('[name=name]').fill('Test Person');pg.locator('[name=upn]').fill('test');pg.locator('[name=license]').select_option('Microsoft 365 E3');pg.locator('#editor button.primary').click();assert pg.locator('#editor').count()==0;assert pg.get_by_text('test@northstar.example',exact=True).is_visible();assert pg.evaluate('db.cloud.mailboxes.some(m=>m.address==="test@northstar.example"&&m.available)')
 pg.locator('[data-action="new:users"]').click();pg.locator('[name=name]').fill('Duplicate');pg.locator('[name=upn]').fill('test@northstar.example');pg.locator('#editor button.primary').click();assert 'already exists' in pg.locator('#editor-error').inner_text();pg.locator('[name=upn]').fill('bad@');pg.locator('#editor button.primary').click();assert 'valid username' in pg.locator('#editor-error').inner_text();pg.locator('[name=upn]').fill('another@northstar.example');pg.locator('#editor button.primary').click();assert pg.locator('#editor').count()==0
 pg.select_option('#portal-switch','Entra');pg.locator('[data-page="Users"]').click();assert pg.get_by_text('test@northstar.example',exact=True).is_visible();pg.select_option('#portal-switch','Exchange');pg.locator('[data-page="Mailboxes"]').click();assert pg.get_by_text('test@northstar.example',exact=True).is_visible();assert not errors,errors;print('PASS: required fields, shorthand UPN, full UPN, duplicate and invalid UPN, Entra visibility, Exchange mailbox provisioning; no JS errors');b.close()
