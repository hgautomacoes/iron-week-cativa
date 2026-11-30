/* Iron Week · interações e animações (leve, sem dependências) */
(function(){
  var d=document, w=window;
  var reduce=(w.matchMedia&&w.matchMedia('(prefers-reduced-motion: reduce)').matches)||/[?&]shot/.test(location.search);
  if(/[?&]shot/.test(location.search)) d.documentElement.classList.add('shot');

  // cortina de entrada
  var cur=d.querySelector('.curtain'); if(cur) setTimeout(function(){cur.remove()},1300);

  // barra superior + progresso de leitura + parallax do hero
  var bar=d.querySelector('.bar'), prog=d.querySelector('.progress'), heroImg=d.querySelector('.hero .bg img'), sticky=d.querySelector('.sticky');
  function onScroll(){
    var y=w.scrollY, h=d.documentElement.scrollHeight-w.innerHeight;
    if(bar) bar.classList.toggle('solid',y>40);
    if(prog) prog.style.transform='scaleX('+(h>0?Math.min(1,y/h):0)+')';
    if(heroImg&&!reduce&&y<w.innerHeight*1.2) heroImg.parentNode.style.transform='translateY('+(y*0.25)+'px)';
    if(sticky) sticky.classList.toggle('on',y>w.innerHeight*0.7 && (h-y)>320);
  }
  w.addEventListener('scroll',onScroll,{passive:true}); onScroll();

  // títulos palavra por palavra
  d.querySelectorAll('.words').forEach(function(el){
    var i=0;
    (function wrap(node){
      Array.prototype.slice.call(node.childNodes).forEach(function(n){
        if(n.nodeType===3){
          var frag=d.createDocumentFragment();
          var txt=n.textContent, prev=n.previousSibling;
          var m=txt.match(/^[.,;:!?…)]+/);
          if(m&&prev&&prev.nodeType===1&&prev.className==='w'){prev.appendChild(d.createTextNode(m[0])); txt=txt.slice(m[0].length);}
          txt.split(/(\s+)/).forEach(function(p){
            if(!p) return;
            if(/^\s+$/.test(p)){frag.appendChild(d.createTextNode(p));return;}
            var s=d.createElement('span'); s.className='w'; s.style.transitionDelay=(i++*0.06)+'s'; s.textContent=p; frag.appendChild(s);
          });
          node.replaceChild(frag,n);
        } else if(n.nodeType===1 && n.tagName==='EM'){
          var s2=d.createElement('span'); s2.className='w'; s2.style.transitionDelay=(i++*0.06)+'s'; node.replaceChild(s2,n); s2.appendChild(n);
        } else if(n.nodeType===1 && n.tagName!=='BR') wrap(n);
      });
    })(el);
  });

  // revelar ao rolar
  var els=d.querySelectorAll('.rv,.rv-img,.stagger,.words');
  if('IntersectionObserver' in w && !reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.14,rootMargin:'0px 0px -6% 0px'});
    els.forEach(function(el){io.observe(el)});
  } else els.forEach(function(el){el.classList.add('in')});

  // contadores
  d.querySelectorAll('[data-count]').forEach(function(el){
    var end=parseFloat(el.getAttribute('data-count')), suf=el.getAttribute('data-suf')||'', done=false;
    function run(){ if(done) return; done=true; var t0=null;
      function step(t){ if(!t0) t0=t; var p=Math.min(1,(t-t0)/1400); el.textContent=Math.round(end*(1-Math.pow(1-p,3)))+suf; if(p<1) requestAnimationFrame(step); }
      reduce?el.textContent=end+suf:requestAnimationFrame(step); }
    if('IntersectionObserver' in w){ var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){run();o.disconnect();}},{threshold:.5}); o.observe(el);} else run();
  });

  // abas do cronograma
  d.querySelectorAll('[data-tabs]').forEach(function(box){
    var bs=box.querySelectorAll('.days button'), ps=box.querySelectorAll('.day');
    bs.forEach(function(b,i){ b.addEventListener('click',function(){ bs.forEach(function(x){x.classList.remove('on')}); ps.forEach(function(x){x.classList.remove('on')}); b.classList.add('on'); ps[i].classList.add('on'); }); });
  });

  // vídeos: carregam só ao clicar (página leve)
  d.querySelectorAll('.video[data-src]').forEach(function(v){
    v.addEventListener('click',function(){
      if(v.querySelector('iframe')) return;
      var f=d.createElement('iframe'); f.src=v.getAttribute('data-src'); f.allow='autoplay; fullscreen; picture-in-picture'; f.allowFullscreen=true; f.loading='lazy';
      v.appendChild(f); var p=v.querySelector('.play'); if(p) p.remove();
    });
  });

  // galeria com ampliação
  var lb=d.createElement('div'); lb.className='lb'; lb.innerHTML='<img alt="">'; d.body.appendChild(lb);
  lb.addEventListener('click',function(){lb.classList.remove('on')});
  d.querySelectorAll('.gal a').forEach(function(a){ a.addEventListener('click',function(e){ e.preventDefault(); lb.querySelector('img').src=a.getAttribute('href'); lb.classList.add('on'); }); });

  // transição de saída entre páginas internas
  d.querySelectorAll('a[href]').forEach(function(a){
    var href=a.getAttribute('href');
    if(!href||href.charAt(0)==='#'||a.target==='_blank'||/^(mailto|tel|https?:\/\/(wa\.me|api\.whatsapp))/.test(href)) return;
    var internal=href.charAt(0)==='/'||href.indexOf(location.host)>-1;
    if(!internal) return;
    a.addEventListener('click',function(e){ if(e.metaKey||e.ctrlKey||e.shiftKey) return; e.preventDefault(); d.body.classList.add('leaving'); setTimeout(function(){location.href=href},280); });
  });
  w.addEventListener('pageshow',function(e){ if(e.persisted) d.body.classList.remove('leaving'); });
})();
