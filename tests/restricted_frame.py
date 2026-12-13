from pathlib import Path
from playwright.sync_api import sync_playwright
from html import escape
import os
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<link rel="stylesheet" href="styles.css">','<style>'+(root/'styles.css').read_text()+'</style>')
for n in ['app.js','cloud.js','enterprise.js','himalops.js','operations.js','branding.js','workspace.js','advanced.js','shell.js']:
    html=html.replace(f'<script src="{n}"></script>', '<script>'+(root/n).read_text()+'</script>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':700,'height':810}); errors=[]; blocked=[]
    pg.on('pageerror',lambda e: errors.append(str(e)))
    pg.on('console',lambda m: blocked.append(m.text) if 'Blocked form submission' in m.text else None)
    pg.set_content('<iframe sandbox="allow-scripts" style="width:680px;height:790px" srcdoc="'+escape(html,quote=True)+'"></iframe>')
    f=pg.frame_locator('iframe');f.locator('[data-page="Users"]').click();f.locator('[data-action="new:users"]').click();f.locator('[name=name]').fill('DSS Test');f.locator('[name=upn]').fill('dss');f.locator('[name=license]').select_option('Microsoft 365 Business Basic');f.locator('[name=mfa]').select_option('Yes');f.locator('#editor button.primary').click();assert f.locator('#editor').count()==0;assert f.get_by_text('dss@northstar.example',exact=True).is_visible();assert f.locator('#storage-warning').is_visible();f.locator('#portal-switch').select_option('Exchange');f.locator('[data-page="Mailboxes"]').click();assert f.get_by_text('dss@northstar.example',exact=True).is_visible();assert not errors,errors;assert not blocked,blocked;print('PASS: restricted frame, shorthand UPN, Business Basic mailbox, MFA, visible storage warning; no blocked submissions or JS errors');b.close()
