(function(){
  var b=document.querySelector('.burger'),m=document.getElementById('menu');
  if(b&&m){b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)});
    m.addEventListener('click',function(e){if(e.target.tagName==='A'){m.classList.remove('open');b.setAttribute('aria-expanded','false')}})}
  var EN=document.documentElement.lang==='en';
  document.querySelectorAll('[data-plan]').forEach(function(a){a.addEventListener('click',function(){
    var s=document.getElementById('servicio');if(s)s.value=a.getAttribute('data-plan')})});
  var f=document.getElementById('contacto'),msg=document.getElementById('msg');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();var bt=f.querySelector('button');bt.disabled=true;
    msg.className='msg';msg.textContent=EN?'Sending…':'Enviando…';
    fetch(f.action,{method:'POST',body:new FormData(f)}).then(function(r){return r.json()}).then(function(d){
      msg.className='msg '+(d.ok?'ok':'err');msg.textContent=d.ok?(EN?'Thank you! We will reply soon.':'¡Gracias! Te responderemos pronto.'):(d.error||(EN?'Could not send.':'No se pudo enviar.'));
      if(d.ok)f.reset()}).catch(function(){msg.className='msg err';msg.textContent=EN?'Could not send. Please call us.':'No se pudo enviar. Llámanos por teléfono.'})
    .finally(function(){bt.disabled=false})});
  var y=document.getElementById('y');if(y)y.textContent=new Date().getFullYear();
})();
