
document.addEventListener("DOMContentLoaded",()=>{
 const toggle=document.querySelector(".menu-toggle"), nav=document.querySelector(".main-nav");
 if(toggle&&nav){toggle.addEventListener("click",()=>{const open=nav.classList.toggle("open");toggle.setAttribute("aria-expanded",String(open));toggle.setAttribute("aria-label",open?"Close navigation":"Open navigation")})}
 document.querySelectorAll("[data-year]").forEach(el=>el.textContent=new Date().getFullYear());
 const form=document.getElementById("enquiry-form");
 if(form){form.addEventListener("submit",e=>{e.preventDefault();const status=document.getElementById("form-status");if(!form.checkValidity()){form.reportValidity();status.textContent="Please complete the required fields and check the consent box.";return;}const email=form.elements.email.value.trim();if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){form.elements.email.setCustomValidity("Enter a valid email address.");form.elements.email.reportValidity();form.elements.email.setCustomValidity("");return;}status.textContent="Your details have passed the on-page checks. This demonstration form is not connected to an inbox or CRM, so your enquiry has not been sent.";})}
});
