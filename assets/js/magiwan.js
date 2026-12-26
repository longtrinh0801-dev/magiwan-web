(function(){
  var root=document.documentElement.getAttribute('data-root')||'';
  // Mobile menu
  var mb=document.querySelector('.menu-btn'),nav=document.querySelector('.nav');
  if(mb&&nav){mb.addEventListener('click',function(){var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
    nav.querySelectorAll('li.has>a').forEach(function(a){a.addEventListener('click',function(e){if(window.innerWidth<=1080){e.preventDefault();a.parentNode.classList.toggle('ex')}})});}
  // Audience tabs
  document.querySelectorAll('.aud-tabs button').forEach(function(b){b.addEventListener('click',function(){
    document.querySelectorAll('.aud-tabs button').forEach(function(x){x.setAttribute('aria-selected',x===b)});
    document.querySelectorAll('.aud-panel').forEach(function(p){p.classList.toggle('on',p.id===b.getAttribute('aria-controls'))});});});
  if(location.hash){var t=document.querySelector('.aud-tabs button[aria-controls="'+location.hash.slice(1)+'"]');if(t)t.click();}
  // Reveal
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});}else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})}
  // Back to top
  var tt=document.querySelector('.totop');
  if(tt){window.addEventListener('scroll',function(){tt.classList.toggle('on',scrollY>600)},{passive:true});tt.addEventListener('click',function(){scrollTo({top:0,behavior:'smooth'})});}
  // Search
  var ov=document.querySelector('.search-ov'),inp=ov&&ov.querySelector('input'),res=ov&&ov.querySelector('.search-res'),loaded=false,sel=-1;
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d')}
  function load(cb){if(loaded||window.MGW_IDX){loaded=true;return cb()}var s=document.createElement('script');s.src=root+'assets/js/search-index.js';s.onload=function(){loaded=true;cb()};document.head.appendChild(s)}
  function open(){ov.classList.add('on');inp.focus();load(run)}
  function close(){ov.classList.remove('on')}
  function run(){var q=norm(inp.value.trim());sel=-1;if(!q){res.innerHTML='<div class="empty">Nhập từ khóa: camera, nhiệt độ, Dragonfly, bản tin…</div>';return}
    var terms=q.split(/\s+/),out=[];
    (window.MGW_IDX||[]).forEach(function(it){var h=it.n||(it.n=norm(it.t+' '+it.c+' '+it.x));var sc=0;for(var i=0;i<terms.length;i++){if(h.indexOf(terms[i])<0)return;sc+=norm(it.t).indexOf(terms[i])>=0?3:1}out.push([sc,it])});
    out.sort(function(a,b){return b[0]-a[0]});
    res.innerHTML=out.length?out.slice(0,40).map(function(o){return '<a href="'+root+o[1].u+'">'+o[1].t+'<small>'+o[1].c+(o[1].d?' · '+o[1].d:'')+'</small></a>'}).join(''):'<div class="empty">Không tìm thấy kết quả phù hợp.</div>';}
  if(ov){document.querySelectorAll('[data-search]').forEach(function(b){b.addEventListener('click',open)});
    ov.addEventListener('click',function(e){if(e.target===ov)close()});inp.addEventListener('input',run);
    document.addEventListener('keydown',function(e){if(e.key==='Escape')close();if((e.ctrlKey||e.metaKey)&&e.key==='k'){e.preventDefault();open()}
      if(ov.classList.contains('on')&&(e.key==='ArrowDown'||e.key==='ArrowUp'||e.key==='Enter')){var l=res.querySelectorAll('a');if(!l.length)return;
        if(e.key==='Enter'){if(sel>=0)l[sel].click();return}e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+l.length)%l.length;l.forEach(function(a,i){a.classList.toggle('sel',i===sel)});l[sel].scrollIntoView({block:'nearest'})}});}
})();

/* ===== Theme (sáng/tối) + Language (VI/EN) toggles ===== */
(function(){
  var d=document.documentElement,root=d.getAttribute('data-root')||'';
  function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  var cta=document.querySelector('.hdr-cta');if(!cta)return;
  var tb=document.createElement('button');tb.className='icon-btn tg';tb.type='button';
  var lb=document.createElement('button');lb.className='icon-btn tg';lb.type='button';
  var tools=cta.querySelector('.tools');if(tools){tools.appendChild(tb);tools.appendChild(lb)}else{var first=cta.querySelector('.btn')||cta.firstChild;cta.insertBefore(lb,first);cta.insertBefore(tb,lb)}
  var lang='vi';
  function T(vi,en){return lang==='en'?en:vi}
  function paintTheme(){var w=d.getAttribute('data-mode')==='warm';var fl=document.querySelector('.ftr img.lg');if(fl)fl.src=fl.getAttribute('src').replace(/logo-(dark|light|white)\.png/,w?'logo-white.png':'logo-light.png');tb.innerHTML='<span class="sw '+(w?'white':'warm')+'"></span>';
    var l=w?T('Chuyển sang nền trắng','Switch to white background'):T('Chuyển sang nền cam ấm','Switch to warm orange background');tb.setAttribute('aria-label',l);tb.title=l}
  function setTheme(m){d.setAttribute('data-mode',m);set('mgw-mode',m);paintTheme()}
  tb.addEventListener('click',function(){setTheme(d.getAttribute('data-mode')==='warm'?'light':'warm')});
  d.setAttribute('data-mode',get('mgw-mode')==='warm'?'warm':'light');

  /* Language */
  var orig=[],origAttr=[],origTitle=document.title,dict=null,note=null;
  var NUM=[[/^(\d+) bài viết$/,'$1 articles'],[/^(\d+) sản phẩm & bài viết$/,'$1 products & articles'],
    [/^Xem (\d+) giải pháp$/,'View $1 solutions'],[/^Tất cả (\d+) bài viết$/,'All $1 articles'],
    [/^Thông tin [Ss]ản phẩm ?:/,'Product information:']];
  function tr(s){var k=s.normalize('NFC').replace(/\s+/g,' ').trim();if(!k)return null;
    if(dict[k])return s.replace(s.trim(),dict[k]);
    for(var i=0;i<NUM.length;i++)if(NUM[i][0].test(k))return s.replace(s.trim(),k.replace(NUM[i][0],NUM[i][1]));return null}
  function walk(n){if(n.nodeType===3){var t=tr(n.nodeValue);if(t!==null){orig.push([n,n.nodeValue]);n.nodeValue=t}return}
    if(n.nodeType!==1||/^(SCRIPT|STYLE)$/.test(n.tagName)||n.classList.contains('prose')||n.classList.contains('lang-vi')||n.classList.contains('lang-en')||n===tb||n===lb)return;
    ['placeholder','aria-label','title','alt'].forEach(function(a){var v=n.getAttribute(a);if(v){var t=tr(v);if(t!==null){origAttr.push([n,a,v]);n.setAttribute(a,t)}}});
    for(var c=n.firstChild;c;c=c.nextSibling)walk(c)}
  function both(){document.querySelectorAll('.lang-vi').forEach(function(e){e.hidden=lang==='en'});document.querySelectorAll('.lang-en').forEach(function(e){e.hidden=lang!=='en'})}
  function apply(){both();if(lang==='en'){walk(document.body);var t=tr(document.title);if(t)document.title=t;d.lang='en';
      var pr=document.querySelector('.prose');if(pr&&!note&&!pr.querySelector('.lang-en')){note=document.createElement('p');note.className='lang-note';
        note.textContent='This article is currently available in Vietnamese only. Navigation, headings and summaries are shown in English.';pr.insertBefore(note,pr.firstChild)}}
    else{orig.forEach(function(o){o[0].nodeValue=o[1]});origAttr.forEach(function(o){o[0].setAttribute(o[1],o[2])});orig=[];origAttr=[];
      document.title=origTitle;d.lang='vi';if(note){note.remove();note=null}}
    lb.innerHTML=lang==='en'?'<span class="off">VI</span><span class="on">EN</span>':'<span class="on">VI</span><span class="off">EN</span>';
    var l=lang==='en'?'Chuyển sang tiếng Việt':'Switch to English';lb.setAttribute('aria-label',l);lb.title=l;paintTheme()}
  function load(cb){if(dict)return cb();var s=document.createElement('script');s.src=root+'assets/js/i18n-en.js';
    s.onload=function(){dict=window.MGW_EN||{};cb()};s.onerror=function(){dict={};cb()};document.head.appendChild(s)}
  function setLang(l){lang=l;set('mgw-lang',l);if(l==='en')load(apply);else apply()}
  // Trang có URL tiếng Anh riêng (/en/...): nút VI|EN chuyển trang thay vì dịch tại chỗ
  var altEn=document.querySelector('link[rel=alternate][hreflang=en]'),altVi=document.querySelector('link[rel=alternate][hreflang=vi]');
  if(d.getAttribute('data-lang')==='en'){lang='en';
    lb.innerHTML='<span class="off">VI</span><span class="on">EN</span>';lb.setAttribute('aria-label','Chuyển sang tiếng Việt');lb.title='Chuyển sang tiếng Việt';paintTheme();
    try{localStorage.setItem('mgw-lang','en')}catch(e){}
    lb.addEventListener('click',function(){set('mgw-lang','vi');if(altVi)location.href=altVi.href});return}
  if(altEn){lb.addEventListener('click',function(){set('mgw-lang','en');location.href=altEn.href});
    if(get('mgw-lang')==='en'){location.replace(altEn.href);return}apply();return}
  lb.addEventListener('click',function(){setLang(lang==='en'?'vi':'en')});
  if(get('mgw-lang')==='en')setLang('en');else apply();
})();

// Đo chuyển đổi + form báo giá (12/2026): đẩy sự kiện vào dataLayer cho GTM/GA4
(function(){
  var dl=window.dataLayer=window.dataLayer||[],en=(document.documentElement.getAttribute('data-lang')||document.documentElement.lang)==='en';
  // Brevo: form đăng ký danh sách "Magiwan - Ban tin website" (chỉ gửi khi khách tick đồng ý nhận tin)
  var BV='https://c1480e66.sibforms.com/serve/MUIFAC428h99t0-FWQcO7X1j08n-jGCIKWfE_zbrgArnDLV0F0ny29HPBYJm9hE3m8RhKZPMF0cQKsdLatgHZjDH1SBOuu22EB_G11lEjcQKOfrPu1xAvZkfTn3y8Hop7d_JLdAQyjo2-1gKpgbzNiKLtAgFMWJxDIlqhuDkp-8o3nWUxh8ITNS9pnEEdzfx_o3HS1QGgm74N7BhGA==';
  function bv(em){try{fetch(BV,{method:'POST',mode:'no-cors',body:new URLSearchParams({EMAIL:em,email_address_check:'',locale:'en',html_type:'simple'})}).catch(function(){})}catch(e){}}
  function ev(name,extra){var o={event:name,page_path:location.pathname};for(var k in extra||{})o[k]=extra[k];dl.push(o);
    // gửi thẳng sang GA4 (G-KBYTMQ364K) qua Google tag đã nạp trong GTM
    try{if(typeof window.gtag==='function'){var q={};for(var j in extra||{})q[j]=extra[j];window.gtag('event',name,q)}}catch(e){}}
  // Gửi form tới Apps Script và ĐỌC phản hồi: chỉ coi là thành công khi máy chủ trả đúng chữ "ok" (đã ghi vào Google Sheet).
  // Lỗi: 'invalid' (máy chủ từ chối dữ liệu), 'timeout' (quá 30 giây), 'server' (Apps Script lỗi/hết quota), 'network'. (12/2026)
  function send(ep,d){var c=window.AbortController?new AbortController():null,late=false,t=setTimeout(function(){late=true;if(c)c.abort()},30000);
    return fetch(ep,{method:'POST',body:new URLSearchParams(d),signal:c?c.signal:undefined})
      .then(function(r){return r.text().then(function(x){x=x.trim();if(r.ok&&x==='ok')return;throw new Error(x==='invalid'?'invalid':'server')})})
      .then(function(){clearTimeout(t)},function(e){clearTimeout(t);var k=e&&e.message;throw new Error(late?'timeout':(k==='invalid'||k==='server')?k:'network')})}
  // Báo lỗi thật kèm link gọi và Zalo; giữ nguyên dữ liệu khách đã nhập để gửi lại
  function fail(msg,fid,e){var k=e&&e.message||'network';msg.innerHTML=k==='invalid'?T.inv:(k==='timeout'?T.slow:T.err);msg.classList.add('bad');ev('form_error',{form_id:fid,error_type:k})}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';
    if(a.dataset.ev)ev(a.dataset.ev,{link_url:h});
    else if(h.indexOf('tel:')===0)ev('click_call',{link_url:h});
    else if(/zalo\.me\/\d/.test(h))ev('click_zalo',{link_url:h});
    else if(h.indexOf('mailto:')===0)ev('click_email',{link_url:h});},true);
  var T=en?{req:'Please enter a valid phone number.',ok:'Please tick the consent box.',sending:'Sending…',done:'Thank you! Magiwan will contact you soon. Urgent? Call 1900 6061.',mail:'Your email app will open with the request filled in – just press Send. No email app? Call 1900 6061 or message Magiwan on Zalo.',err:'Your request has not been sent. Please try again, call <a href="tel:19006061"><b>1900 6061</b></a> or <a href="https://zalo.me/302560515695659712" target="_blank" rel="noopener"><b>message us on Zalo</b></a>.',slow:'We could not confirm that your request arrived. Please try again, call <a href="tel:19006061"><b>1900 6061</b></a> or <a href="https://zalo.me/302560515695659712" target="_blank" rel="noopener"><b>message us on Zalo</b></a>.',inv:'The system did not accept this information. Please check your details and send again.',em:'Please enter a valid email address.',nl:'Please tick the box to agree to receive the newsletter.',nlok:'Almost done! Please open the email from Magiwan and click the confirmation link.'}
    :{req:'Vui lòng nhập số điện thoại hợp lệ.',ok:'Vui lòng đánh dấu đồng ý để Magiwan liên hệ.',sending:'Đang gửi…',done:'Cảm ơn quý khách! Magiwan sẽ liên hệ lại sớm. Cần gấp, vui lòng gọi 1900 6061.',mail:'Ứng dụng email sẽ mở sẵn nội dung yêu cầu, quý khách chỉ cần bấm Gửi. Nếu không mở được, vui lòng gọi 1900 6061 hoặc nhắn Zalo OA Magiwan.',err:'Yêu cầu chưa được gửi. Vui lòng bấm gửi lại, gọi <a href="tel:19006061"><b>1900 6061</b></a> hoặc <a href="https://zalo.me/302560515695659712" target="_blank" rel="noopener"><b>nhắn Zalo OA Magiwan</b></a>.',slow:'Chưa xác nhận được yêu cầu đã tới Magiwan. Vui lòng bấm gửi lại, gọi <a href="tel:19006061"><b>1900 6061</b></a> hoặc <a href="https://zalo.me/302560515695659712" target="_blank" rel="noopener"><b>nhắn Zalo OA Magiwan</b></a>.',inv:'Hệ thống chưa nhận thông tin này. Vui lòng kiểm tra lại thông tin đã nhập rồi gửi lại.',em:'Vui lòng nhập email hợp lệ.',nl:'Vui lòng đánh dấu đồng ý nhận bản tin.',nlok:'Sắp xong! Bạn vui lòng mở email từ Magiwan và bấm link xác nhận để hoàn tất đăng ký.'};
  document.querySelectorAll('form.lead-form:not(.nl-form):not(.rq-form)').forEach(function(f){
    var msg=f.querySelector('.lf-msg'),started=false;
    var fid=f.dataset.fid||'bao-gia',dl=f.dataset.dl;
    f.addEventListener('focusin',function(){if(!started){started=true;ev('form_start',{form_id:fid})}});
    f.addEventListener('submit',function(e){e.preventDefault();
      var g=function(n){var x=f.elements[n];return x?(x.type==='checkbox'?x.checked:x.value.trim()):''};
      if(g('website'))return;
      var ph=g('phone').replace(/[^\d+]/g,'');msg.className='lf-msg';
      if(ph.replace('+84','0').length<9){msg.textContent=T.req;msg.classList.add('bad');f.elements.phone.focus();return}
      if(!g('consent')){msg.textContent=T.ok;msg.classList.add('bad');return}
      var em=g('email');if(em&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)){msg.textContent=T.em;msg.classList.add('bad');f.elements.email.focus();return}
      var d={name:g('name'),phone:g('phone'),company:g('company'),province:g('province'),vehicle:g('vehicle'),qty:g('qty'),need:g('need'),note:g('note'),email:em,newsletter:(em&&g('newsletter'))?'on':'',fid:fid,page:location.href,lang:en?'en':'vi',time:new Date().toISOString()};
      var lead=function(){ev('generate_lead',{form_id:fid,vehicle_type:d.vehicle,fleet_size:d.qty,need:d.need})};
      var showDl=function(){if(!dl)return;msg.innerHTML=(en?'Thank you! Your checklist is ready: ':'Cảm ơn quý khách! Checklist đã sẵn sàng: ')+'<a href="'+dl+'" target="_blank" rel="noopener"><b>'+(en?'Download PDF (Vietnamese)':'Tải Checklist NĐ 319 (PDF)')+'</b></a>';msg.classList.add('good');ev('file_download',{form_id:fid,file_name:'checklist-nghi-dinh-319-2026.pdf'});try{window.open(dl,'_blank')}catch(e){}};
      var btn=f.querySelector('button[type=submit]'),ep=f.dataset.endpoint;
      if(ep){btn.disabled=true;msg.textContent=T.sending;
        send(ep,d).then(function(){if(d.newsletter==='on')bv(d.email);lead();msg.textContent=T.done;msg.classList.add('good');f.reset();showDl()},
          function(e){fail(msg,fid,e)}).then(function(){btn.disabled=false});return}
      lead();
      var body=['Họ tên: '+d.name,'Điện thoại: '+d.phone,'Công ty: '+d.company,'Tỉnh/TP: '+d.province,'Loại xe: '+d.vehicle,'Số lượng: '+d.qty,'Nhu cầu: '+d.need,'Ghi chú: '+d.note,'Trang: '+d.page].join('\n');
      location.href='mailto:contact@magiwan.com?subject='+encodeURIComponent('Yêu cầu báo giá – '+d.vehicle+' – '+d.qty)+'&body='+encodeURIComponent(body);
      msg.textContent=T.mail;msg.classList.add('good');showDl()});
  });
  // Form tư vấn / báo giá 5 trường (23/12/2026), cùng Google Sheet với form cũ: needs -> need, mã yêu cầu ghi đầu cột note
  document.querySelectorAll('form.rq-form').forEach(function(f){
    var box=f.parentNode,done=box.querySelector('.rq-done'),msg=f.querySelector('.lf-msg'),sel=f.querySelector('.rq-sel'),pop=f.querySelector('.rq-pop'),
      st=sel.querySelector('span'),hint=st.textContent,E=f.elements,started=false,code='',
      nb=[].slice.call(f.querySelectorAll('[name=needs]')),nw=f.querySelector('.rq-needs'),ow=f.querySelector('.rq-ok');
    function open(v){pop.hidden=!v;sel.setAttribute('aria-expanded',v?'true':'false')}
    function picked(){return nb.filter(function(x){return x.checked})}
    function draw(){var p=picked();st.textContent=p.length?p.map(function(x){return x.parentNode.textContent.trim()}).join(', '):hint;sel.classList.toggle('none',!p.length);if(p.length)bad(nw,false)}
    function bad(w,v){w.classList.toggle('bad',v);var x=w.querySelector('input,.rq-sel');if(x&&w!==nw)x.setAttribute('aria-invalid',v?'true':'false');return v}
    function digits(){return E.phone.value.replace(/[^\d+]/g,'').replace(/^(\+84|0084)0?/,'0')}
    function phoneOk(){return /^0\d{8,10}$/.test(digits())||(/^\+\d{8,15}$/.test(digits()))}
    sel.addEventListener('click',function(){open(pop.hidden)});
    f.querySelector('.rq-x').addEventListener('click',function(){open(false);sel.focus()});
    document.addEventListener('click',function(e){if(!pop.hidden&&!sel.parentNode.contains(e.target))open(false)});
    sel.parentNode.addEventListener('keydown',function(e){if(e.key==='Escape'&&!pop.hidden){open(false);sel.focus()}});
    sel.parentNode.addEventListener('focusout',function(e){if(e.relatedTarget&&!sel.parentNode.contains(e.relatedTarget))open(false)});
    nb.forEach(function(x){x.addEventListener('change',draw)});
    E.name.addEventListener('input',function(){if(E.name.value.trim())bad(E.name.parentNode,false)});
    E.phone.addEventListener('input',function(){if(phoneOk())bad(E.phone.parentNode,false)});
    E.consent.addEventListener('change',function(){if(E.consent.checked)bad(ow,false)});
    f.addEventListener('focusin',function(){if(!started){started=true;ev('form_start',{form_id:'bao-gia'})}});
    f.addEventListener('submit',function(e){e.preventDefault();if(E.website.value)return;open(false);msg.className='lf-msg';msg.textContent='';
      var p=picked(),er=[[E.name.parentNode,!E.name.value.trim(),E.name],[E.phone.parentNode,!phoneOk(),E.phone],[nw,!p.length,sel],[ow,!E.consent.checked,E.consent]].filter(function(x){return bad(x[0],x[1])});
      if(er.length){er[0][2].focus();return}
      var n=new Date(),z=function(v){return('0'+v).slice(-2)};
      // gửi lại sau lỗi thì giữ nguyên mã yêu cầu để nhận ra dòng trùng trong Sheet
      code=code||'MGW-'+String(n.getFullYear()).slice(-2)+z(n.getMonth()+1)+z(n.getDate())+'-'+Math.random().toString(36).slice(2,6).toUpperCase().padEnd(4,'0');
      var need=p.map(function(x){return x.value}).join('; '),name=E.name.value.trim(),tel=E.phone.value.trim(),btn=f.querySelector('.rq-cta');
      var d={name:name,phone:tel,company:'',province:'',vehicle:'',qty:E.qty.value,need:need,note:'['+code+'] '+E.note.value.trim(),email:'',newsletter:'',fid:'bao-gia',page:location.href,lang:en?'en':'vi',time:n.toISOString()};
      btn.disabled=true;msg.textContent=T.sending;
      send(f.dataset.endpoint,d).then(function(){
        ev('generate_lead',{form_id:'bao-gia',fleet_size:d.qty,need:need});
        msg.textContent='';f.reset();draw();done.querySelector('.rq-who').textContent=name;done.querySelector('.rq-tel').textContent=tel;done.querySelector('code').textContent=code;code='';
        f.hidden=true;done.hidden=false;done.focus({preventScroll:true});done.scrollIntoView({block:'center'})},
      function(e){fail(msg,'bao-gia',e)}).then(function(){btn.disabled=false})});
    done.querySelector('.rq-again').addEventListener('click',function(){done.hidden=true;f.hidden=false;E.name.focus()});
    done.querySelector('.rq-copy').addEventListener('click',function(){var b=this,t=b.textContent;try{navigator.clipboard.writeText(done.querySelector('code').textContent).then(function(){b.textContent='✓';setTimeout(function(){b.textContent=t},1500)})}catch(e){}});
  });
  // Form nhận bản tin (chỉ email + đồng ý)
  document.querySelectorAll('form.nl-form').forEach(function(f){
    var msg=f.querySelector('.lf-msg');
    f.addEventListener('submit',function(e){e.preventDefault();
      if(f.elements.website&&f.elements.website.value)return;
      var em=(f.elements.email.value||'').trim();msg.className='lf-msg';
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)){msg.textContent=T.em;msg.classList.add('bad');f.elements.email.focus();return}
      if(!f.elements.newsletter.checked){msg.textContent=T.nl;msg.classList.add('bad');return}
      var nt=(f.querySelector('.lf-ok span')||{}).textContent||'';
      var btn=f.querySelector('button[type=submit]');btn.disabled=true;msg.textContent=T.sending;
      send(f.dataset.endpoint,{form:'newsletter',email:em,newsletter:'on',nl_text:nt,fid:'newsletter',page:location.href,lang:en?'en':'vi'})
        .then(function(){bv(em);msg.textContent=T.nlok;msg.classList.add('good');f.reset();ev('sign_up',{method:'newsletter'})},
          function(e){fail(msg,'newsletter',e)}).then(function(){btn.disabled=false});});
  });
  // Khung chat Zalo OA (12/2026): chỉ máy tính, nạp khi khách bắt đầu thao tác để không làm chậm trang.
  // Điện thoại dùng nút Zalo ở thanh dưới (mở thẳng ứng dụng Zalo).
  (function(){
    var OA='302560515695659712',on=false,sent=false,E=['scroll','pointermove','pointerdown','keydown'];
    if(window.top!==window||!window.matchMedia||!matchMedia('(min-width:769px)').matches)return;
    function load(){if(on)return;on=true;E.forEach(function(n){window.removeEventListener(n,load)});
      var w=document.createElement('div'),a={oaid:OA,'welcome-message':en?'Hello! How can Magiwan help you?':'Magiwan xin chào! Quý khách cần tư vấn gì ạ?',autopopup:'0',width:'350',height:'420'};
      w.className='zalo-chat-widget';for(var k in a)w.setAttribute('data-'+k,a[k]);document.body.appendChild(w);
      var s=document.createElement('script');s.src='https://sp.zalo.me/plugins/sdk.js';s.async=true;s.onerror=function(){w.remove()};document.body.appendChild(s);}
    E.forEach(function(n){window.addEventListener(n,load,{passive:true})});
    // Đo khi khách bấm thật vào khung (tín hiệu của Zalo phát cả lúc nạp nên không dùng để đếm)
    window.addEventListener('blur',function(){setTimeout(function(){var f=document.activeElement;
      if(!sent&&f&&f.closest&&f.closest('.zalo-chat-widget')){sent=true;ev('click_zalo',{link_url:'https://zalo.me/'+OA,method:'chat_widget'})}},0)});
  })();
  // OneSignal (thông báo trình duyệt): chỉ nạp sau khi khách bấm "Đồng ý" ở banner cookie (12/2026)
  function push1(){if(window.OneSignalDeferred||window.top!==window)return;
    window.OneSignalDeferred=[function(O){return O.init({appId:'e830287f-5fca-4809-9ddd-03ad839c29c8'})}];
    var s=document.createElement('script');s.src='https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js';s.defer=true;document.head.appendChild(s)}
  // Banner cookie: chỉ bật cookie thống kê khi khách đồng ý (Consent Mode)
  var cb=document.querySelector('.ck-bar'),cv=null;try{cv=localStorage.getItem('mgw-consent')}catch(e){}
  if(cv==='granted')push1();
  if(cb&&!cv){cb.hidden=false;
    // Chiều cao banner: chừa chỗ cuối trang và đẩy nút nổi lên trên, không che nút nào
    var ckh=function(){document.documentElement.style.setProperty('--ckh',cb.hidden?'0px':cb.offsetHeight+'px')};ckh();window.addEventListener('resize',ckh);
    cb.querySelectorAll('[data-ck]').forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-ck');
    try{localStorage.setItem('mgw-consent',v)}catch(e){}
    try{if(typeof window.gtag==='function')window.gtag('consent','update',{analytics_storage:v})}catch(e){}
    if(v==='granted')push1();
    cb.hidden=true;ckh();})})}
})();
