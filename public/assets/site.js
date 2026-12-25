(function(){var b=document.querySelector('.menu-toggle'),n=document.getElementById('mainnav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}
var f=document.getElementById('lead-form');if(!f)return;var st=document.getElementById('f-status');
f.addEventListener('submit',function(e){e.preventDefault();st.className='fstatus';
if(!f.checkValidity()){st.textContent='Please fill in your name, phone, a 5-digit ZIP code and the service, and tick the consent box.';st.className='fstatus err';var bad=f.querySelector(':invalid');if(bad)bad.focus();return;}
var btn=f.querySelector('button');btn.disabled=true;st.textContent='Sending...';
fetch(f.action,{method:'POST',body:new FormData(f),headers:{'Accept':'application/json'}}).then(function(r){return r.json().catch(function(){return{ok:r.ok};});})
.then(function(d){if(d&&d.ok){window.location.href='/thank-you/';}else{throw new Error((d&&d.error)||'x');}})
.catch(function(){btn.disabled=false;st.textContent='The request could not be sent. Please call instead.';st.className='fstatus err';});});})();
