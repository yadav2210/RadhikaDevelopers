(function(){
  var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};

  // sticky header
  var hdr=$('#hdr');
  function onScroll(){hdr&&hdr.classList.toggle('solid',window.scrollY>60)}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();

  // mobile nav
  var burger=$('#burger'),nav=$('#nav');
  if(burger)burger.addEventListener('click',function(){nav.classList.toggle('open')});
  $$('#nav a').forEach(function(a){a.addEventListener('click',function(){nav.classList.remove('open')})});

  // enquiry modal
  var modal=$('#enqModal');
  function openM(){modal.classList.add('open');modal.setAttribute('aria-hidden','false')}
  function closeM(){modal.classList.remove('open');modal.setAttribute('aria-hidden','true')}
  $$('.enq-open').forEach(function(b){b.addEventListener('click',openM)});
  var x=$('#enqClose');if(x)x.addEventListener('click',closeM);
  modal.addEventListener('click',function(e){if(e.target===modal)closeM()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeM()});

  // forms -> WhatsApp (static site fallback). Replace with your backend / Formspree etc. if desired.
  $$('.enq-form').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var d=new FormData(f),t='New enquiry - Radhika Developers%0A'
        +'Name: '+encodeURIComponent(d.get('name')||'')+'%0APhone: '+encodeURIComponent(d.get('phone')||'')
        +(d.get('email')?'%0AEmail: '+encodeURIComponent(d.get('email')):'')
        +(d.get('project')?'%0AProject: '+encodeURIComponent(d.get('project')):'')
        +(d.get('message')?'%0AMessage: '+encodeURIComponent(d.get('message')):'');
      window.open('https://wa.me/'+f.dataset.wa+'?text='+t,'_blank');
      f.reset();closeM();
    });
  });

  // hero video sound toggle
  var v=$('#heroVid'),sb=$('#sndBtn');
  if(v){
    var p=v.play&&v.play();if(p&&p.catch)p.catch(function(){});
    if(sb)sb.addEventListener('click',function(){
      v.muted=!v.muted;
      $('#sndOff').style.display=v.muted?'':'none';
      $('#sndOn').style.display=v.muted?'none':'';
      if(v.paused)v.play();
    });
  }

  // reveal on scroll
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){
    es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}});
  },{threshold:.12}):null;
  $$('.reveal').forEach(function(el){io?io.observe(el):el.classList.add('in')});

  // counters
  function count(el){
    var end=parseFloat(el.dataset.count),suf=el.dataset.suffix||'',dec=(el.dataset.count.indexOf('.')>-1)?1:0,t0=null;
    function step(t){t0=t0||t;var k=Math.min((t-t0)/1800,1),e=1-Math.pow(1-k,3);
      el.textContent=(end*e).toFixed(dec).replace(/\B(?=(\d{3})+(?!\d))/g,dec?'':',')+suf;
      if(k<1)requestAnimationFrame(step)}
    requestAnimationFrame(step);
  }
  var cs=$$('[data-count]');
  if(cs.length&&io){var co=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){count(en.target);co.unobserve(en.target)}})},{threshold:.5});cs.forEach(function(c){co.observe(c)})}
  else cs.forEach(function(c){c.textContent=c.dataset.count+(c.dataset.suffix||'')});

  var yr=$('#yr');if(yr)yr.textContent=new Date().getFullYear();

  // project filters
  var fl=$('#filters');
  if(fl){
    var st='all',kd='';
    function apply(){$$('#pgrid .pcard').forEach(function(c){
      var ok=(st==='all'||c.dataset.status===st)&&(!kd||c.dataset.kind===kd);c.style.display=ok?'':'none'})}
    $$('.chip',fl).forEach(function(c){c.addEventListener('click',function(){
      if(c.dataset.f){st=c.dataset.f}else{kd=(kd===c.dataset.k)?'':c.dataset.k}
      $$('.chip',fl).forEach(function(x){x.classList.toggle('on',(x.dataset.f&&x.dataset.f===st)||(x.dataset.k&&x.dataset.k===kd))});
      apply()})});
    var q=location.hash.slice(1);
    if(q){var b=$('.chip[data-f="'+q+'"]');if(b)b.click()}
  }

  // project detail page
  if(window.PROJECTS&&$('#pdName')){
    var slug=location.hash.slice(1),p=window.PROJECTS[slug]||window.PROJECTS[Object.keys(window.PROJECTS)[0]];
    document.title=p.name+' | Radhika Developers';
    $('#pdName').textContent=p.name;$('#pdCrumb').textContent=p.name;$('#pdTag').textContent=p.tag+' - '+p.loc;
    $('#pdBlurb').textContent=p.blurb;$('#pdMeta').textContent=p.meta;
    var im=$('#pdImg');im.src='assets/projects/'+p.slug+'.svg';im.alt=p.name;
    $$('.enq-form select').forEach(function(s){if(s.closest('.pd-side'))s.value=p.name});
  }
})();
