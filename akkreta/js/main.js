document.addEventListener("DOMContentLoaded",()=>{
 const toggle=document.querySelector(".menu-toggle"),nav=document.querySelector(".main-nav");
 if(toggle&&nav){toggle.addEventListener("click",()=>{const open=nav.classList.toggle("open");toggle.setAttribute("aria-expanded",String(open));toggle.setAttribute("aria-label",open?"Close navigation":"Open navigation")})}
 document.querySelectorAll("[data-year]").forEach(el=>el.textContent=new Date().getFullYear());
 const form=document.getElementById("enquiry-form");if(!form)return;
 const steps=[...form.querySelectorAll(".form-step")],prev=form.querySelector("#prev-step"),next=form.querySelector("#next-step"),submit=form.querySelector("#review-submit");
 const label=form.querySelector("#progress-label"),percent=form.querySelector("#progress-percent"),fill=form.querySelector("#progress-fill"),summary=form.querySelector("#error-summary"),status=form.querySelector("#form-status");
 let current=0;const params=new URLSearchParams(location.search),journey=params.get("journey"),select=form.elements.journey;
 if(journey&&select){const match=[...select.options].find(o=>o.value===journey);if(match)select.value=match.value}
 const setHidden=(n,v)=>{if(form.elements[n])form.elements[n].value=v||""};setHidden("page_url",location.href);
 ["utm_source","utm_medium","utm_campaign","utm_term","gclid","fbclid"].forEach(k=>setHidden(k,params.get(k)));
 const jt=form.elements.journey_type;if(jt&&select)jt.value=select.value;select?.addEventListener("change",()=>{if(jt)jt.value=select.value});
 function render(){steps.forEach((s,i)=>s.hidden=i!==current);label.textContent=`Step ${current+1} of 4 · ${["Your plans","Timing","Your details","Your preferences"][current]}`;percent.textContent=`${(current+1)*25}%`;fill.style.width=`${(current+1)*25}%`;prev.disabled=current===0;next.hidden=current===3;submit.hidden=current!==3;summary.textContent="";status.textContent=""}
 function validate(){let first=null;for(const el of steps[current].querySelectorAll("input,select,textarea")){if(["partner_consent","website"].includes(el.name))continue;const old=el.parentElement.querySelector(".field-error");if(old)old.remove();if(!el.checkValidity()){el.setAttribute("aria-invalid","true");const msg=document.createElement("span");msg.className="field-error";msg.id=`error-${el.name}`;msg.textContent=el.validationMessage||"Please complete this field.";el.insertAdjacentElement("afterend",msg);el.setAttribute("aria-describedby",msg.id);first=first||el}else{el.removeAttribute("aria-invalid");el.removeAttribute("aria-describedby")}}if(first){summary.textContent="Please correct the highlighted fields in this step.";summary.focus();first.focus();return false}return true}
 next?.addEventListener("click",()=>{if(validate()){current=Math.min(3,current+1);render()}});
 prev?.addEventListener("click",()=>{current=Math.max(0,current-1);render()});
 form.addEventListener("submit",e=>{e.preventDefault();if(!validate())return;if(form.elements.website.value.trim()){status.textContent="Unable to process this form.";return}const email=form.elements.email.value.trim();if(email&&!/^[^\s@]+@[^\s@]+\\.[^\s@]+$/.test(email)){summary.textContent="Please enter a valid email address or leave it blank.";form.elements.email.focus();return}setHidden("consent_timestamp",new Date().toISOString());if(jt)jt.value=select.value;status.textContent="Your details have been checked in this prototype, but your enquiry has NOT been sent. A secure enquiry endpoint must be connected and tested before this form can accept submissions."});
 render();
});