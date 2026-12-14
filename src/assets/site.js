(function(){
var t=document.querySelector('.nav-tog'),n=document.getElementById('nav');
if(t&&n){t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o?'true':'false');t.setAttribute('aria-label',o?'Close menu':'Open menu');});}
var f=document.getElementById('lead-form');
if(f){f.addEventListener('submit',function(e){e.preventDefault();var m=f.querySelector('.form-msg'),b=f.querySelector('button[type=submit]');
if(!f.checkValidity()){f.reportValidity();return;}
b.disabled=true;m.textContent='Sending…';
fetch('/api/lead',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(f)))})
.then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j};});})
.then(function(x){if(x.ok){f.reset();if(window.gtag)gtag('event','generate_lead',{form_id:'lead-form'});m.textContent='Thanks — your request was received. We will contact you using the details you provided.';}else{m.textContent=(x.j&&x.j.error)||'Sorry, something went wrong. Please try again.';}})
.catch(function(){m.textContent='Sorry, the request could not be sent. Please check your connection and try again.';})
.finally(function(){b.disabled=false;});});}
})();
