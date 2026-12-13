'use strict';
// Clean only the ChatGPT referral parameter; leave all other URL parameters intact.
function v8CleanReferral(href){const u=new URL(href);if(u.searchParams.get('utm_source')==='chatgpt.com')u.searchParams.delete('utm_source');return u.href}
try{const clean=v8CleanReferral(location.href);if(clean!==location.href)history.replaceState(history.state,'',clean)}catch(e){/* Restricted preview: the clean URL can still be opened directly. */}
// V8 preview: presentation and inventory tools. No policy-engine changes.
Object.assign(wsSections, {
 'SharePoint':[['Home',['SharePoint home']],['Sites',['Active sites']],['Policies',['Sharing settings']],['User profiles',['OneDrive accounts']],['Training tools',['Site access test']]],
 'Teams':[['Home',['Teams home']],['Teams',['Manage teams']],['Policies',['Teams policies']],['Training tools',['Teams access test']]],
 'Azure':[['Home',['Azure home']],['Resources',['Resource groups','Virtual machines']],['Access control (IAM)',['Azure role assignments']],['Training tools',['VM access test']]],
 'Active Directory':[['Home',['AD home']],['Directory',['Organizational units','AD users']],['Group Policy',['Group Policy']],['Hybrid identity',['Entra Connect']]],
 'Automation':[['PowerShell',['PowerShell console']],['Microsoft Graph',['Graph explorer']]],
 'Employee':[['Home',['Employee workspace']],['Applications and access',['My applications','My access']]]
});
// Preserve all previous entries, including advanced lab tools.
const v8Solutions={
 'Microsoft 365':[['Users and groups',['Users','Groups','Deleted users']],['Billing',['Licenses','Subscriptions']],['Health and support',['Service health','Tenant diagnostics']]],
 'Entra':[['Identity administration',['Users','Groups','Roles & administrators','Devices']],['Protection',['Conditional Access','Authentication method targeting','Risky users']],['Identity governance',['Privileged access','Access packages','Access reviews']],['Monitoring',['Sign-in logs','Audit logs']]],
 'Intune':[['Manage devices',['Managed devices','Configuration profiles','Windows compliance policies']],['Enrollment',['Windows enrollment','Enrollment restrictions','Autopilot devices']],['Apps',['Managed apps','Enrollment Status Page']],['Endpoint security',['Endpoint security','Settings catalog','Endpoint Privilege Management']],['Reports',['Device compliance report','Device posture & reports']]],
 'Exchange':[['Recipients',['Mailboxes','Email aliases']],['Mail flow',['Mail flow rules','Mail connectors','Message trace']],['Troubleshooting',['Mail simulator']]],
 'Defender':[['Incidents and alerts',['Incidents']],['Assets',['Device inventory']],['Email and collaboration',['Quarantine']],['Hunting and investigation',['Advanced hunting','Security audit']]],
 'Purview':[['Information protection',['Sensitivity labels']],['Data loss prevention',['DLP policies']],['Data lifecycle management',['Retention policies']],['eDiscovery',['eDiscovery cases']],['Audit and activity',['Activity explorer']],['Training tools',['Data simulator']]],
 'SharePoint':[['Sites',['Active sites','OneDrive accounts']],['Policies',['Sharing settings']],['Access testing',['Site access test']]],
 'Teams':[['Teams and membership',['Manage teams']],['Policies',['Teams policies']],['Access testing',['Teams access test']]],
 'Azure':[['Resources',['Resource groups','Virtual machines']],['Access control',['Azure role assignments']],['Access testing',['VM access test']]],
 'Active Directory':[['Directory',['Organizational units','AD users']],['Group Policy',['Group Policy']],['Synchronization',['Entra Connect']]],
 'Employee':[['My access',['My applications','My access']]]
};
function v8Csv(t){return [...t.rows].filter(r=>!r.hidden).map(r=>[...r.cells].map(c=>'"'+c.innerText.trim().replace(/"/g,'""').replace(/^[=+@-]/,"'$&")+'"').join(',')).join('\r\n')}
function v8Tools(main){for(const wrap of main.querySelectorAll('.tablewrap')){const t=wrap.querySelector('table'), body=t?.tBodies[0];if(!body||!t.tHead?.rows[0]||wrap.previousElementSibling?.classList.contains('v8-table-tools'))continue;
 const tools=document.createElement('div');tools.className='v8-table-tools';tools.innerHTML='<label class="v8-filter">Filter rows <input type="search" placeholder="Filter this table" aria-label="Filter this table"></label><span class="v8-count" aria-live="polite"></span><button type="button" class="button v8-export">Export CSV</button>';wrap.before(tools);
 const count=()=>{tools.querySelector('.v8-count').textContent=[...body.rows].filter(r=>!r.hidden).length+' of '+body.rows.length+' rows'};count();
 tools.querySelector('input').addEventListener('input',e=>{let q=e.target.value.toLowerCase();for(const r of body.rows)r.hidden=!r.innerText.toLowerCase().includes(q);count()});
 tools.querySelector('.v8-export').addEventListener('click',()=>{let blob=new Blob(['\ufeff',v8Csv(t)],{type:'text/csv;charset=utf-8'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='himalops-'+page.toLowerCase().replace(/[^a-z0-9]+/g,'-')+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)});
 [...t.tHead.rows[0].cells].forEach((th,i)=>{if(!th.textContent.trim()||/^(actions?|select)$/i.test(th.textContent.trim()))return;const label=th.textContent,button=document.createElement('button');button.type='button';button.className='v8-sort';button.textContent=label+' ↕';th.replaceChildren(button);let dir=1;button.addEventListener('click',()=>{const rows=[...body.rows];rows.sort((a,b)=>dir*(a.cells[i]?.innerText||'').localeCompare(b.cells[i]?.innerText||'',undefined,{numeric:true,sensitivity:'base'}));rows.forEach(r=>body.append(r));for(const x of t.tHead.rows[0].cells)x.removeAttribute('aria-sort');th.setAttribute('aria-sort',dir===1?'ascending':'descending');dir*=-1})});
 }}
const v8Before=render;render=function(){v8Before();const main=$('#main');document.body.dataset.center=portal;
 if(!wsObject&&page===first(portal)&&v8Solutions[portal]){let groups=v8Solutions[portal].map(([title,pages])=>[title,pages.filter(x=>portals[portal].some(r=>r[0]===x))]).filter(x=>x[1].length);const sec=document.createElement('section');sec.className='v8-workspaces';sec.innerHTML='<h2>'+(portal==='Purview'?'Solutions':portal==='Intune'?'Manage endpoints':'Administration workspaces')+'</h2><p class="muted">Open a working administration area in this simulated tenant.</p><div class="v8-solutions">'+groups.map(([title,pages])=>'<article><h3>'+esc(title)+'</h3>'+pages.map(p=>'<button type="button" class="link" data-v8-page="'+esc(p)+'">'+esc(labelFor(portal,p))+' <span aria-hidden="true">›</span></button>').join('')+'</article>').join('')+'</div>';const footer=main.querySelector('.smallprint');if(footer)main.insertBefore(sec,footer);else main.append(sec);
 }v8Tools(main)};
$('#main').addEventListener('click',e=>{let a=e.target.closest('[data-v8-page]');if(a)go(a.dataset.v8Page)});
render();
