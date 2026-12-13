'use strict';
// V8.6: workflow-specific training views. Existing admin operations are reused.
(()=>{
const prefs={};
const mk=(tag,cls,label)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(label!==undefined)n.textContent=label;return n};
function button(label,icon,action){const n=mk('button','v86-action',label);n.type='button';const span=mk('span','v86-icon');span.innerHTML=uiIcon(icon);n.prepend(span);n.onclick=action;return n}
function picker(label,options,value,change){const w=mk('label','v86-picker');w.append(mk('span','v86-picker-label',label));const select=mk('select');select.setAttribute('aria-label',label);for(const [v,t] of options){select.add(new Option(t,v))}select.value=value;select.onchange=()=>change(select.value);w.append(select);return w}
function listEnhance(main){
if(wsObject)return;
const isUser=page==='Users'&&['Microsoft 365','Entra'].includes(portal), isDevice=portal==='Intune'&&page==='Managed devices';
if(!isUser&&!isDevice)return;
const wrap=main.querySelector('.tablewrap'),t=wrap?.querySelector('table'),body=t?.tBodies[0],toolbar=main.querySelector('.toolbar');
if(!body||!toolbar||main.querySelector('.v86-filters'))return;
const key=portal+'|'+page,p=prefs[key]||(prefs[key]={kind:'all',secondary:'all'});
const filters=mk('div','v86-filters'),count=mk('span','v86-results');count.setAttribute('aria-live','polite');
const tools=wrap.previousElementSibling;
const search=tools?.classList.contains('v8-table-tools')?tools.querySelector('input[type="search"]'):null;
const existingCount=tools?.querySelector('.v8-count');
function getRecord(row){
 const a=row.querySelector('button[data-action^="ws:user:"],button[data-action^="ws:device:"]');
 if(!a)return null;
 const uid=a.dataset.action.split(':')[2];
 return (isUser?db.users:db.devices).find(u=>u.id===uid);
}
function qualifies(r){
 if(!r)return true;
 if(isUser){
 const kind=p.kind,license=r.license&&r.license!=='None';
 if(kind==='licensed'&&!license||kind==='unlicensed'&&license||kind==='guest'&&r.type!=='Guest'||kind==='blocked'&&r.enabled||kind==='enabled'&&!r.enabled||kind==='global'&&!db.assignments.some(a=>a.user===r.id&&a.role==='Global Administrator'&&a.kind==='Active'))return false;
 return p.secondary==='all'||(r.dept||'Unassigned')===p.secondary;
 }
 return (p.kind==='all'||(r.os||'Unknown')===p.kind)&&(p.secondary==='all'||(p.secondary==='compliant'?!!r.compliant:!r.compliant));
}
function apply(){
 const q=(search?.value||'').trim().toLowerCase();
 let visible=0;for(const row of body.rows){const record=getRecord(row);row.hidden=!qualifies(record)||!(row.innerText.toLowerCase().includes(q)||JSON.stringify(record||{}).toLowerCase().includes(q));if(!row.hidden)visible++}
 count.textContent=visible+' of '+body.rows.length+(isUser?' users':' devices');
 if(existingCount)existingCount.textContent=count.textContent;
}
const kinds=isUser?[['all','All users'],['licensed','Licensed users'],['unlicensed','Unlicensed users'],['guest','Guest users'],['enabled','Sign-in allowed'],['blocked','Sign-in blocked'],['global','Global admins']]:[['all','All platforms'],...[...new Set(db.devices.filter(d=>d.managed).map(d=>d.os||'Unknown'))].sort().map(v=>[v,v])];
const secondary=isUser?[['all','All departments'],...[...new Set(db.users.map(u=>u.dept||'Unassigned'))].sort().map(v=>[v,v])]:[['all','All compliance states'],['compliant','Compliant'],['noncompliant','Not compliant']];
if(!kinds.some(x=>x[0]===p.kind))p.kind='all';
if(!secondary.some(x=>x[0]===p.secondary))p.secondary='all';
filters.append(picker(isUser?'Filter set':'Platform',kinds,p.kind,v=>{p.kind=v;apply()}),picker(isUser?'Department':'Compliance',secondary,p.secondary,v=>{p.secondary=v;apply()}));
filters.append(button('Clear filters','refresh',()=>{p.kind=p.secondary='all';if(search)search.value='';render()}),count);
toolbar.after(filters);
if(search)search.addEventListener('input',apply);
if(isUser){
 for(const row of body.rows){const r=getRecord(row),a=row.querySelector('button[data-action^="ws:user:"]');if(!r||!a||a.querySelector('.v86-person'))continue;const avatar=mk('span','v86-person',(r.name||'?').split(/\s+/).slice(0,2).map(s=>s[0]||'').join('').toUpperCase());avatar.setAttribute('aria-hidden','true');avatar.dataset.tone=String((r.name||'').split('').reduce((n,c)=>n+c.charCodeAt(0),0)%5);a.prepend(avatar)}
 if(portal==='Microsoft 365'&&!toolbar.querySelector('.v86-bulk')){const bulk=button('Add multiple users','group',()=>go('Bulk user creation'));bulk.classList.add('v86-bulk');toolbar.insertBefore(bulk,toolbar.querySelector('input')||null)}
}
const crumb=main.querySelector('.crumb'),h=main.querySelector('h1');
if(h&&crumb)crumb.textContent=isUser?(portal==='Microsoft 365'?'Home › Users › Active users':'Entra ID › Users › All users'):'Devices › All devices';
apply();
}
const priorDrawer=openDrawer;
openDrawer=function(title,body){priorDrawer(title,body);const drawer=document.querySelector('#modal .drawer'),form=drawer?.querySelector('#ws-wizard'),steps=drawer?.querySelector('.wizard-steps');if(!form||!steps)return;drawer.classList.add('v86-wizard');const progress=mk('div','v86-progress');const active=[...steps.children].findIndex(x=>x.classList.contains('current'));[...steps.children].forEach((item,i)=>{const row=mk('div','v86-step'+(i===active?' active':i<active?' done':''));if(i===active)row.setAttribute('aria-current','step');row.append(mk('span','v86-step-number',i<active?'✓':String(i+1)),mk('span','',item.textContent.replace(/^\d+\.\s*/,'')));progress.append(row)});const layout=mk('div','v86-wizard-layout');steps.replaceWith(layout);layout.append(progress,form);const lead=mk('p','v86-wizard-note','Fictional account only. This lab does not collect or generate real Microsoft credentials.');form.prepend(lead);};
const prior=render;render=function(){prior();const main=document.querySelector('#main');if(main)listEnhance(main)};render();
})();
