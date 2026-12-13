'use strict';
// V8.5: original training UI, informed by documented portal workflows.
// Presentation only. Never change db, storage key, authentication or policy engine.
(()=>{
const prefsKey='himalops.inventory.columns.v85';
let preferences={};
try{preferences=JSON.parse(localStorage.getItem(prefsKey)||'{}')||{}}catch{}
if(typeof preferences!=='object'||Array.isArray(preferences))preferences={};
const keepPrefs=()=>{try{localStorage.setItem(prefsKey,JSON.stringify(preferences))}catch{}};
const make=(tag,cls,content)=>{const e=document.createElement(tag);e.className=cls;if(content!==undefined)e.textContent=content;return e};
const header=document.querySelector('header');
const badge=header.querySelector('.pill');
if(badge){badge.textContent='HimalOps lab';badge.title='Independent simulation — not a Microsoft tenant';badge.setAttribute('aria-label',badge.title);}
function identify(){
const title=document.querySelector('#center-title');
if(title){const name=title.textContent.replace(/^HimalOps lab · /,'');title.textContent='HimalOps lab · '+name;title.title=title.textContent;}
}
function objectLayout(main){
const tabs=main.querySelector('.object-tabs');
if(!wsObject||!tabs||!['Entra','Intune'].includes(portal))return;
const device=wsObject.kind==='devices';
const items=[...tabs.querySelectorAll('button[data-action^="ws:tab:"]')];
if(!items.length)return;
const outer=make('div','v85-object-layout'), rail=make('nav','v85-object-rail'), content=make('section','v85-object-content');
rail.setAttribute('aria-label',device?'Device administration':'User administration');
const groups=device?[['Overview',['Overview']],['Manage',['Device compliance','Managed apps']],['Tools',['Recovery keys']],['Monitor',['Device actions']]]:[['Overview',['Overview']],['Manage',['Properties','Groups','Licenses','Authentication methods','Devices','Assigned roles','Mail']],['Monitoring',['Sign-in logs']]];
const used=new Set();
for(const [heading,labels] of groups){
const section=make('div','v85-rail-group');
if(heading!=='Overview')section.append(make('div','v85-rail-label',heading));
for(const label of labels){const item=items.find(x=>x.textContent.trim()===label);if(!item)continue;used.add(item);item.prepend(make('span','v85-rail-icon'));item.firstChild.innerHTML=uiIcon(uiKind(label));if(item.classList.contains('selected'))item.setAttribute('aria-current','page');section.append(item);}
if(section.querySelector('button'))rail.append(section);
}
for(const item of items)if(!used.has(item))rail.append(item);
while(tabs.nextSibling)content.append(tabs.nextSibling);
outer.append(rail,content);tabs.replaceWith(outer);
if(wsTab==='Overview'){
 const grid=content.querySelector('.profile-grid');
 if(grid){const label=make('h2','v85-section-title',device?'Essentials':'User details');grid.before(label);}
}
}
function columns(main){
for(const [index,wrap] of [...main.querySelectorAll('.tablewrap')].entries()){
const t=wrap.querySelector('table'),head=t?.tHead?.rows[0];if(!head||head.cells.length<3||wrap.dataset.v85)continue;
const names=[...head.cells].map((cell,i)=>cell.textContent.replace(/\s*[↕↑↓]\s*$/,'').trim()||'Column '+(i+1));
if([...t.rows].some(row=>row.cells.length!==names.length||[...row.cells].some(c=>c.colSpan!==1)))continue;
const key=JSON.stringify([portal,page,wsObject?.kind||'',wsObject?wsTab:'',index,names]);
const hidden=new Set(Array.isArray(preferences[key])?preferences[key].filter(i=>Number.isInteger(i)&&i>0&&i<names.length-1):[]);
let tools=wrap.previousElementSibling;
if(!tools?.classList.contains('v8-table-tools')){tools=make('div','v85-table-command');wrap.before(tools);}
const details=make('details','v85-column-menu'), summary=make('summary','v85-column-trigger','Columns'), panel=make('div','v85-column-panel');
summary.prepend(make('span','v85-column-icon'));summary.firstChild.innerHTML=uiIcon('settings');details.append(summary,panel);
panel.append(make('strong','v85-column-title','Choose columns'));
const checks=[];
function apply(){for(const row of t.rows)for(const [i,cell] of [...row.cells].entries())cell.classList.toggle('v85-col-hidden',hidden.has(i));preferences[key]=[...hidden];keepPrefs();for(const [i,box] of checks)box.checked=!hidden.has(i);}
names.forEach((name,i)=>{const label=make('label','v85-column-option'),input=make('input','');input.type='checkbox';input.checked=!hidden.has(i);input.disabled=i===0||i===names.length-1;label.append(input,document.createTextNode(name));panel.append(label);checks.push([i,input]);input.onchange=()=>{input.checked?hidden.delete(i):hidden.add(i);apply()};});
const reset=make('button','button','Restore all columns');reset.type='button';reset.onclick=()=>{hidden.clear();apply()};panel.append(reset);
tools.append(details);wrap.dataset.v85='1';apply();
}
}
function decorate(){
identify();
const main=document.querySelector('#main');if(!main)return;
if(wsObject)objectLayout(main);
columns(main);
const tools=main.querySelector('.toolbar');
if(tools){for(const btn of tools.querySelectorAll('button.button')){if(btn.querySelector('svg'))continue;const label=btn.textContent.trim();let kind=/refresh|sync/i.test(label)?'refresh':/delete|remove|wipe|retire/i.test(label)?'shield':/password|session/i.test(label)?'key':/edit|properties|settings/i.test(label)?'settings':/export|download/i.test(label)?'log':null;if(!kind)continue;const icon=make('span','v85-command-icon');icon.innerHTML=uiIcon(kind);btn.prepend(icon);}}
}
const previous=render;render=function(){previous();decorate()};decorate();
})();
