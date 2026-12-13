'use strict';
// V8.7: HimalOps independent policy training workspace.
// Reuses the actual form controls and submit handlers (including change approval).
(() => {
 const make=(tag,cls,label)=>{const el=document.createElement(tag);if(cls)el.className=cls;if(label!==undefined)el.textContent=label;return el};
 const specs={
  'lab-ca':[
   {title:'Basics',keys:['name'],desc:'Name this policy.'},
   {title:'Users or workload identities',keys:['scope','groups','includeUsers','exclude','excludeUsers'],desc:'Choose the simulated users and groups in scope. Workload identity policies are not modeled here.'},
   {title:'Target resources',keys:['app'],desc:'Select the resource this policy protects.'},
   {title:'Conditions',keys:['location','platform','clientFilter','signRisk','userRisk'],desc:'Specify the signals that must match.'},
   {title:'Grant',keys:['control'],desc:'Choose the modeled access requirement.'},
   {title:'Session',keys:['frequency','persistence'],desc:'Configure supported session controls.'},
   {title:'Enable policy',keys:['state'],desc:'Use Report-only to assess impact before enforcement.'}
  ],
  'ops-catalog':[
   {title:'Basics',keys:['name'],desc:'Name the Windows settings catalog profile.'},
   {title:'Configuration settings',keys:['setting','value'],desc:'Choose one supported setting and its value.'},
   {title:'Assignments',keys:['scope','groups','exclude'],desc:'Choose the devices or user groups that receive the profile.'}
  ],
  'ops-rules':[
   {title:'Basics',keys:['name','enabled'],desc:'Name and enable the Windows compliance policy.'},
   {title:'Compliance settings',keys:['minBuild','risk'],desc:'Select the posture requirements evaluated by the training engine.',fallback:true},
   {title:'Assignments',keys:['scope','groups','exclude'],desc:'Choose the target groups.'}
  ]
 };
 const fieldKey=el=>el.querySelector('input[name],select[name],textarea[name]')?.name;
 function decorate(form){
  if(form.dataset.v87)return;
  const config=specs[form.id];if(!config)return;
  const fields=[...form.querySelectorAll(':scope > .field')];
  if(!fields.length)return;
  const mapped=fields.map(el=>[el,config.find(c=>c.keys.includes(fieldKey(el)))||config.find(c=>c.fallback)]);
  // Do not restructure unknown fields: preserve the entire original form.
  if(mapped.some(x=>!x[1]))return;
  form.dataset.v87='1';
  const drawer=form.closest('.drawer');if(drawer)drawer.classList.add('v87-policy-drawer');
  const foot=form.querySelector(':scope > .foot');
  if(!foot)return;
  const layout=make('div','v87-policy-layout'),nav=make('nav','v87-policy-nav'),stack=make('div','v87-policy-stack');
  nav.setAttribute('aria-label','Policy configuration sections');
  const panels=[];
  const review=make('section','v87-policy-section v87-review');
  const reviewTitle=make('h3','','Review configuration');
  review.append(reviewTitle,make('p','v87-description','Review the current selections before submitting the existing change request.'),make('dl','v87-review-list'));
  function updateReview(){
   const list=review.querySelector('dl');list.replaceChildren();
   for(const [field] of mapped){
    const inputs=[...field.querySelectorAll('input[name],select[name],textarea[name]')];
    if(!inputs.length)continue;
    const label=field.querySelector(':scope > label')?.textContent?.trim()||fieldKey(field);
    const values=inputs.filter(x=>x.type!=='checkbox'&&x.type!=='radio'||x.checked).map(x=>x.tagName==='SELECT'?x.selectedOptions[0]?.textContent||'':x.type==='checkbox'||x.type==='radio'?x.parentElement.textContent.trim():x.value);
    list.append(make('dt','',label),make('dd','',values.join(', ')||'Not selected'));
   }
  }
  function focusSection(panel,btn){for(const x of nav.querySelectorAll('button'))x.removeAttribute('aria-current');btn.setAttribute('aria-current','location');panel.scrollIntoView({block:'nearest',behavior:'smooth'});}
  for(const [i,c] of config.entries()){
   const section=make('section','v87-policy-section'),heading=make('h3','',c.title);
   section.append(heading,make('p','v87-description',c.desc));
   for(const [field,group] of mapped)if(group===c)section.append(field);
   if(!section.querySelector('.field'))continue;
   stack.append(section);panels.push(section);
   const btn=make('button','v87-policy-jump');btn.type='button';btn.append(make('span','v87-index',String(i+1)),make('span','',c.title));btn.onclick=()=>focusSection(section,btn);nav.append(btn);
  }
  stack.append(review);
  const reviewBtn=make('button','v87-policy-jump','Review configuration');reviewBtn.type='button';reviewBtn.onclick=()=>{updateReview();focusSection(review,reviewBtn)};nav.append(reviewBtn);
  nav.querySelector('button')?.setAttribute('aria-current','location');
  // Only remove the known decorative section labels. Never delete input fields.
  for(const child of [...form.children]){
   if(child===foot||child.id==='lab-result'||child.classList.contains('notice'))continue;
   if(!child.querySelector('input,select,textarea,button')&&!child.matches('input,select,textarea,button')&&/^(Assignments|Conditions|Access controls)$/.test(child.textContent.trim()))child.remove();
  }
  layout.append(nav,stack);form.insertBefore(layout,foot);
  const note=make('p','v87-lab-note','HimalOps training policy · only supported simulated settings are available.');
  layout.before(note);form.addEventListener('input',updateReview);form.addEventListener('change',updateReview);updateReview();
 }
 const previous=openDrawer;
 openDrawer=function(title,body){previous(title,body);const form=document.querySelector('#modal #lab-ca,#modal #ops-catalog,#modal #ops-rules');if(form)decorate(form)};
})();
