'use strict';
// Presentation only: decorate existing pages without modifying tenant data or sign-in.
(()=>{
const accents=[
 [/teams|collaboration/i,'group','#eeedfa','#5558a5'],[/billing|license|subscription/i,'log','#f0eafa','#7746aa'],[/security|protection|risk|compliance|quarantine/i,'shield','#e4f4eb','#107c41'],[/device|endpoint|virtual machine/i,'device','#e0efff','#0067b8'],[/user|identity|directory|account/i,'user','#e5f1fc','#0067b8'],[/health|report|monitor|activity/i,'chart','#e2f5f2','#007f83'],[/app|solution|configuration/i,'apps','#e9e7ff','#5b55a5'],[/mail|recipient|exchange/i,'mail','#e4f1fb','#0078d4'],[/share|site|data|retention/i,'folder','#e3f4f1','#007c83']
];
function symbol(label){const a=accents.find(x=>x[0].test(label))||[null,'settings','#e9f1fb','#0067b8'];const span=document.createElement('span');span.className='v84-symbol';span.setAttribute('aria-hidden','true');span.style.setProperty('--symbol-bg',a[2]);span.style.setProperty('--symbol-fg',a[3]);span.innerHTML=uiIcon(a[1]);return span;}
function decorate(){const main=document.querySelector('#main');if(!main)return;
 for(const h of main.querySelectorAll('.fl-panel>h2'))if(!h.querySelector('.v84-symbol'))h.prepend(symbol(h.textContent));
 for(const tile of main.querySelectorAll('.fl-solution-tile')){const old=tile.querySelector(':scope > .fl-icon');if(old)old.replaceWith(symbol(tile.textContent));}
 if(wsObject||page!==first(portal))return;
 if(portal==='Purview'&&!main.querySelector('.v84-purview-hero')){const h=main.querySelector('h1');if(h){const hero=document.createElement('section');hero.className='v84-purview-hero';hero.innerHTML='<div><h2>Protect and govern your organization’s data</h2><p>Explore information protection, data loss prevention and data lifecycle policies in your HimalOps training tenant.</p></div><div class="v84-hero-action"><strong>Information protection</strong><p>Review and manage sensitivity labels.</p>'+uiJump('Purview','Sensitivity labels','Manage labels','key')+'</div>';hero.querySelector('.v84-hero-action').prepend(symbol('Information protection'));const lead=h.nextElementSibling; (lead?.classList.contains('lead')?lead:h).after(hero);}}
 if(portal==='Intune'&&!main.querySelector('.v84-shortcuts')){const bar=main.querySelector('.fl-home-command');if(bar){const shortcuts=document.createElement('div');shortcuts.className='v84-shortcuts';shortcuts.innerHTML=uiJump('Intune','Managed devices','All devices','device')+uiJump('Intune','Managed apps','All apps','apps')+uiJump('Intune','Configuration profiles','Configuration','settings')+uiJump('Intune','Windows compliance policies','Compliance','shield')+uiJump('Intune','Windows enrollment','Enrollment','device');bar.after(shortcuts);}}
}
const previous=render;render=function(){previous();decorate()};decorate();
})();
