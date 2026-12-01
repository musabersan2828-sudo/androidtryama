(function(){
var U='https://wswpketgyjcpklgliasm.supabase.co',K='sb_publishable_XlfmTJVyA3iybbjKEMJJAA_RzJS28dC';
var ERR={istek_isim:'Oyun adı 2-60 karakter olmalı.',istek_not:'Not en fazla 300 karakter olabilir.',istek_limit:'Günde en fazla 3 istek gönderebilirsin.',istek_var:'Bu oyun zaten istenmiş, onu beğenebilirsin.',istek_yok:'İstek bulunamadı.',isim_uzunluk:'İsim 2-20 karakter olmalı.',isim_gecersiz:'Bu isim kullanılamaz.',isim_dolu:'Bu isim alınmış, başka bir isim dene.',kod_gecersiz:'Kod hatalı.',giris_gerekli:'Önce hesap oluştur.',yorum_uzunluk:'Yorum 5-500 karakter olmalı.',yorum_link:'Yorumda bağlantı olamaz.',yorum_spam:'Yorum geçersiz görünüyor.',cok_hizli:'Çok hızlı yazıyorsun, 30 saniye bekle.',ayni_yorum:'Bu yorumu zaten yazdın.',oyun_yok:'Oyun bulunamadı.',yorum_gerekli:'İndirmek için önce bir yorum yaz.',begeni_gerekli:'İndirmek için önce beğen.',link_yok:'İndirme bağlantısı yakında eklenecek.'};
function rpc(fn,args){return fetch(U+'/rest/v1/rpc/'+fn,{method:'POST',headers:{'apikey':K,'Content-Type':'application/json'},body:JSON.stringify(args||{})}).then(function(r){return r.json().then(function(j){if(!r.ok){var m=(j&&j.message)||'';throw new Error(ERR[m]||('Hata: '+(m||r.status)))}return j})})}
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){}return null}
var me=null;function load(){var t=ls('yk_t');if(t){me={t:t,name:ls('yk_n')||'',avatar:ls('yk_a')||''}}}load();
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function av(a,n,s){var d=el('span','av');d.style.width=d.style.height=(s||36)+'px';if(a){var i=document.createElement('img');i.src=a;i.alt='';d.appendChild(i)}else{d.textContent=(n||'?').charAt(0).toUpperCase();d.style.fontSize=((s||36)*.5)+'px'}return d}
function ago(s){var d=(Date.now()-new Date(s))/1000;if(d<60)return 'az önce';if(d<3600)return Math.floor(d/60)+' dk önce';if(d<86400)return Math.floor(d/3600)+' sa önce';return Math.floor(d/86400)+' gün önce'}
/* modal */
var mo;function close(){if(mo){mo.remove();mo=null}}
function modal(){close();mo=el('div','ym');var b=el('div','yb');var x=el('button','yx','×');x.onclick=close;b.appendChild(x);mo.appendChild(b);mo.addEventListener('click',function(e){if(e.target===mo)close()});document.body.appendChild(mo);return b}
function resize(file,cb){var r=new FileReader();r.onload=function(){var im=new Image();im.onload=function(){var c=document.createElement('canvas');c.width=c.height=96;var g=c.getContext('2d'),s=Math.min(im.width,im.height);g.drawImage(im,(im.width-s)/2,(im.height-s)/2,s,s,0,0,96,96);cb(c.toDataURL('image/jpeg',.8))};im.onerror=function(){cb('')};im.src=r.result};r.readAsDataURL(file)}
function account(after){var b=modal();
if(me){b.appendChild(el('h3',null,'Hesabın'));var row=el('div','yrow');row.appendChild(av(me.avatar,me.name,48));row.appendChild(el('b',null,me.name));b.appendChild(row);
var o=el('button','btn',' Çıkış yap');o.textContent='Çıkış yap';o.onclick=function(){ls('yk_t',null);ls('yk_n',null);ls('yk_a',null);me=null;close();location.reload()};b.appendChild(o);return}
b.appendChild(el('h3',null,'Hesap oluştur'));b.appendChild(el('p','mut','E-posta gerekmez. Sadece isim ve profil fotoğrafı.'));
var nm=el('input','yi');nm.placeholder='İsmin (2-20 karakter)';nm.maxLength=20;b.appendChild(nm);
var fl=el('label','yf');var fi=document.createElement('input');fi.type='file';fi.accept='image/*';fl.appendChild(el('span',null,'Profil fotoğrafı seç (isteğe bağlı)'));fl.appendChild(fi);b.appendChild(fl);
var pv=el('div','yrow');b.appendChild(pv);var avd='';
fi.onchange=function(){if(fi.files[0])resize(fi.files[0],function(d){avd=d;pv.innerHTML='';if(d)pv.appendChild(av(d,'',56))})};
var msg=el('p','yer');var go=el('button','btn p','Hesabı oluştur');
go.onclick=function(){msg.textContent='';go.disabled=true;rpc('create_profile',{p_name:nm.value,p_avatar:avd||null}).then(function(r){ls('yk_t',r.token);ls('yk_n',r.name);ls('yk_a',r.avatar||'');me={t:r.token,name:r.name,avatar:r.avatar||''};
b.innerHTML='';var x=el('button','yx','×');x.onclick=function(){close();if(after)after()};b.appendChild(x);b.appendChild(el('h3',null,'Hesabın hazır ✔'));
b.appendChild(el('p',null,'Bu kodu kaydet. Başka telefonda ya da tarayıcıyı temizlersen bununla giriş yaparsın:'));var cd=el('div','ycode',r.token);b.appendChild(cd);
var cp=el('button','btn','Kodu kopyala');cp.onclick=function(){try{navigator.clipboard.writeText(r.token);cp.textContent='Kopyalandı'}catch(e){}};b.appendChild(cp);
var ok=el('button','btn p','Tamam');ok.onclick=function(){close();if(after)after();else location.reload()};b.appendChild(ok)}).catch(function(e){msg.textContent=e.message;go.disabled=false})};
b.appendChild(msg);b.appendChild(go);
b.appendChild(el('hr'));b.appendChild(el('p','mut','Zaten hesabın var mı? Kurtarma kodunu gir:'));
var kd=el('input','yi');kd.placeholder='XXXX-XXXX-XXXX-XXXX-XXXX-XXXX';b.appendChild(kd);var m2=el('p','yer');var g2=el('button','btn','Kodla giriş yap');
g2.onclick=function(){m2.textContent='';var c=kd.value.trim().toUpperCase();rpc('login',{p_token:c}).then(function(r){ls('yk_t',c);ls('yk_n',r.name);ls('yk_a',r.avatar||'');me={t:c,name:r.name,avatar:r.avatar||''};close();if(after)after();else location.reload()}).catch(function(e){m2.textContent=e.message})};
b.appendChild(m2);b.appendChild(g2)}
window.ykAccount=account;
/* menu button */
var mp=document.getElementById('mp');if(mp){var a=document.createElement('a');a.href='#';a.id='hesapBtn';a.textContent=me?'👤 '+me.name:'👤 Hesap oluştur';a.onclick=function(e){e.preventDefault();account()};mp.insertBefore(a,mp.children[1]||null)}
/* home like counts */
var gr=document.getElementById('g');if(gr){rpc('get_all_likes').then(function(l){[].forEach.call(gr.children,function(c){var s=(c.getAttribute('href')||'').replace(/^.*\//,'').replace('.html','');if(l[s]){var t=el('span','tag','❤ '+l[s]);c.querySelector('.cb').appendChild(t)}})}).catch(function(){})}
/* oyun isteği */
var ist=document.getElementById('ist');if(ist){(function(){var f=el('div','yform'),l=el('div','ylist');ist.appendChild(f);ist.appendChild(l);
function dF(){f.innerHTML='';if(!me){var b=el('button','btn p','İstek göndermek için hesap oluştur');b.onclick=function(){account(iI)};f.appendChild(b);return}
var n=el('input','yi');n.placeholder='Oyunun adı (örnek: Granny)';n.maxLength=60;var t=document.createElement('textarea');t.className='yi';t.rows=2;t.maxLength=300;t.placeholder='Not (isteğe bağlı): sürüm, neden istiyorsun...';
var m=el('p','yer');var s=el('button','btn p','İsteği gönder');s.onclick=function(){m.textContent='';s.disabled=true;rpc('post_request',{p_token:me.t,p_name:n.value,p_note:t.value}).then(function(){n.value='';t.value='';s.disabled=false;iI()}).catch(function(e){m.textContent=e.message;s.disabled=false})};
f.appendChild(n);f.appendChild(t);f.appendChild(m);f.appendChild(s)}
function dL(){rpc('get_requests',{p_token:me?me.t:null}).then(function(rows){l.innerHTML='';if(!rows.length)l.appendChild(el('p','mut','Henüz istek yok. İlk isteği sen gönder!'));
rows.forEach(function(r,i){var d=el('div','yc');d.appendChild(av(r.avatar,r.name,36));var b=el('div','ybody');var h=el('div','yh');h.appendChild(el('b',null,(i+1)+'. '+r.game_name));h.appendChild(el('span','mut',' · '+r.name+' · '+ago(r.created_at)));b.appendChild(h);if(r.note)b.appendChild(el('div',null,r.note));
var k=el('button','btn'+(r.my_like?' on':''),'❤ '+(r.my_like?'Beğendin':'Beğen')+' · '+r.likes);k.onclick=function(){if(!me){account(iI);return}rpc('toggle_request_like',{p_token:me.t,p_id:r.id}).then(dL).catch(function(e){alert(e.message)})};b.appendChild(k);d.appendChild(b);l.appendChild(d)})}).catch(function(){})}
function iI(){load();var h=document.getElementById('hesapBtn');if(h)h.textContent=me?'👤 '+me.name:'👤 Hesap oluştur';dF();dL()}
iI()})();return}
/* game page */
var root=document.getElementById('yk');if(!root)return;var slug=root.dataset.slug,st={likes:0,comments:0,my_like:false,my_comment:false};
var dl=document.getElementById('dl'),dmsg=document.getElementById('dmsg');
function paintDl(){var ready=me&&st.my_like&&st.my_comment;dl.textContent=ready?'⬇ İndir':'🔒 İndir';dl.className='btn p'+(ready?'':' lock');
var steps=[(me?'✔':'☐')+' Hesap oluştur',(st.my_comment?'✔':'☐')+' Yorum yaz',(st.my_like?'✔':'☐')+' Beğen'];dmsg.textContent='İndirmek için: '+steps.join('  ·  ')}
dl.onclick=function(e){e.preventDefault();if(!me){account(init);return}if(!st.my_comment||!st.my_like){dmsg.scrollIntoView({behavior:'smooth',block:'center'});alert(!st.my_comment?'İndirmek için önce aşağıya bir yorum yaz.':'İndirmek için önce oyunu beğen.');return}
dl.textContent='Bekle...';rpc('get_download',{p_token:me.t,p_slug:slug}).then(function(r){paintDl();var vs=[];try{vs=JSON.parse(dl.dataset.v||'[]')}catch(x){}
if(r.url2){var b=modal();b.appendChild(el('h3',null,'Sürüm seç'));[r.url,r.url2].forEach(function(u,i){var p=(vs[i]||('Sürüm '+(i+1))).split(' · ');var a=el('a','btn p',p[0]);a.href=u;a.target='_blank';a.rel='noopener';a.style.display='block';a.style.margin='10px 0 2px';b.appendChild(a);if(p[1])b.appendChild(el('p','mut',p[1]))});return}
var w=window.open(r.url,'_blank','noopener');if(!w)location.href=r.url}).catch(function(e){paintDl();alert(e.message)})};
function stats(){return rpc('get_stats',{p_slug:slug,p_token:me?me.t:null}).then(function(s){st=s;lk.textContent='❤ '+(st.my_like?'Beğendin':'Beğen')+' · '+st.likes;lk.className='btn'+(st.my_like?' on':'');cc.textContent='Yorumlar ('+st.comments+')';paintDl()})}
var box=el('div','yk');var lk=el('button','btn','❤ Beğen');var cc=el('h2','s','Yorumlar');
lk.onclick=function(){if(!me){account(init);return}rpc('toggle_like',{p_token:me.t,p_slug:slug}).then(function(){return stats()}).catch(function(e){alert(e.message)})};
var form=el('div','yform'),list=el('div','ylist');
function drawForm(){form.innerHTML='';if(!me){var b=el('button','btn p','Yorum yazmak için hesap oluştur');b.onclick=function(){account(init)};form.appendChild(b);return}
var r=el('div','yrow');r.appendChild(av(me.avatar,me.name,32));r.appendChild(el('b',null,me.name));form.appendChild(r);
var t=document.createElement('textarea');t.className='yi';t.rows=3;t.maxLength=500;t.placeholder='Yorumunu yaz (en az 5 karakter)...';form.appendChild(t);
var m=el('p','yer');var s=el('button','btn p','Yorumu gönder');s.onclick=function(){m.textContent='';s.disabled=true;rpc('post_comment',{p_token:me.t,p_slug:slug,p_body:t.value}).then(function(){t.value='';s.disabled=false;init()}).catch(function(e){m.textContent=e.message;s.disabled=false})};form.appendChild(m);form.appendChild(s)}
function drawList(){rpc('get_comments',{p_slug:slug,p_limit:50}).then(function(rows){list.innerHTML='';if(!rows.length)list.appendChild(el('p','mut','Henüz yorum yok. İlk yorumu sen yaz!'));rows.forEach(function(c){var d=el('div','yc');d.appendChild(av(c.avatar,c.name,36));var r=el('div','ybody');var h=el('div','yh');h.appendChild(el('b',null,c.name));h.appendChild(el('span','mut',' · '+ago(c.created_at)));r.appendChild(h);r.appendChild(el('div','ytxt',c.body));d.appendChild(r);list.appendChild(d)})}).catch(function(){})}
box.appendChild(lk);box.appendChild(cc);box.appendChild(form);box.appendChild(list);root.appendChild(box);
function init(){load();var h=document.getElementById('hesapBtn');if(h)h.textContent=me?'👤 '+me.name:'👤 Hesap oluştur';drawForm();drawList();stats().catch(function(){paintDl()})}
init()})();
