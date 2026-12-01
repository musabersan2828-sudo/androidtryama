# Kullanım: python olustur.py  -> index.html, oyun/*.html, sitemap.xml, robots.txt üretir
# Site adını, linkleri ve oyunları site.json / oyunlar.json dosyalarından değiştirirsin.
import json, os, html, datetime, hashlib
D = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(D, 'site.json'), encoding='utf-8'))
G = json.load(open(os.path.join(D, 'oyunlar.json'), encoding='utf-8'))
e = html.escape
base = ('https://' + S['alan_adi']) if S['alan_adi'] else ''
AD, YAP = S['ad'], S['yapimci']

CSS = """:root{--bg:#0b0c10;--card:#15171f;--line:#252938;--tx:#eceef4;--mut:#99a0b3;--ac:#ffb02e;--ac2:#ff6a3d}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:radial-gradient(1200px 500px at 50% -100px,#1d2133 0,#0b0c10 70%) no-repeat,var(--bg);color:var(--tx);font:16px/1.65 system-ui,Segoe UI,Roboto,sans-serif}
a{color:var(--ac);text-decoration:none}.w{max-width:960px;margin:0 auto;padding:18px}
header{position:sticky;top:0;z-index:5;background:rgba(11,12,16,.85);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header .w{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:12px 18px}
.logo{font-weight:800;font-size:19px;color:var(--tx)}.logo b{background:linear-gradient(90deg,var(--ac),var(--ac2));-webkit-background-clip:text;background-clip:text;color:transparent}
nav{display:flex;gap:8px}.hero{padding:44px 0 10px;text-align:center}
.hero h1{font-size:clamp(28px,6vw,44px);line-height:1.15;margin:0 0 10px;letter-spacing:-.5px}
.hero p{color:var(--mut);margin:0 auto;max-width:560px}.by{display:inline-block;margin-top:14px;font-size:13px;color:var(--mut);border:1px solid var(--line);padding:4px 12px;border-radius:99px}.by b{color:var(--ac)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:11px 20px;border-radius:12px;font-weight:700;border:1px solid var(--line);color:var(--tx);background:var(--card);cursor:pointer;font-size:15px}
.btn.p{background:linear-gradient(90deg,var(--ac),var(--ac2));color:#16100a;border:0}.btn.off{opacity:.55;pointer-events:none}.btn.sm{padding:7px 14px;font-size:13px}
.row{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0;justify-content:center}.left{justify-content:flex-start}
#q{width:100%;padding:13px 16px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--tx);font-size:16px;margin-top:22px}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));margin-top:18px}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;color:var(--tx);transition:.15s}
.card:hover{transform:translateY(-3px);border-color:#3a4060}.cv{position:relative;height:130px;display:flex;align-items:flex-end;padding:12px;font-weight:800;font-size:15px;color:#fff;text-shadow:0 1px 8px #0008}
.cb{padding:14px 16px 16px}.cb h2{font-size:17px;margin:0 0 6px}.cb p{color:var(--mut);margin:0 0 12px;font-size:14px}
.tag{display:inline-block;font-size:12px;padding:2px 10px;border-radius:99px;background:#20243200;border:1px solid var(--line);color:var(--mut);margin:0 6px 4px 0}.tag.a{color:var(--ac);border-color:#5a4318}
.pn{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:6px 20px 14px;margin-top:18px}
h2.s{margin:22px 0 6px;font-size:19px}li{margin:6px 0}.mut{color:var(--mut)}
.vid{position:relative;padding-top:56.25%;margin:18px 0}.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:14px}
details{border-top:1px solid var(--line);padding:10px 0}summary{cursor:pointer;font-weight:600}
/*x*/.shots{display:flex;gap:10px;overflow-x:auto;margin:16px 0;scroll-snap-type:x mandatory}.shots img{height:220px;border-radius:12px;border:1px solid var(--line);scroll-snap-align:start}
/*b*/.bar{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:14px;padding:10px 14px;background:var(--card);border:1px solid var(--line);border-radius:14px;font-size:13px}.bar b{color:var(--tx);font-size:18px}#sort{background:#0e1016;color:var(--tx);border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:15px;font-weight:700}\n/*m*/#mb{background:var(--card);border:1px solid var(--line);border-radius:10px;width:44px;height:40px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:5px;cursor:pointer}#mb span{width:20px;height:2px;background:var(--tx);border-radius:2px}#mp{display:none;border-top:1px solid var(--line);background:#0e1016}#mp.o{display:block}#mp a{display:block;padding:14px 20px;color:var(--tx);font-weight:600;border-bottom:1px solid var(--line)}\n/*f*/.db.hz{background:#2b2f3d;color:#fff;border:1px solid #4a5170}.db{position:absolute;top:12px;right:12px;background:linear-gradient(90deg,#ffb02e,#ff6a3d);color:#16100a;font-weight:800;font-size:13px;letter-spacing:.3px;padding:6px 12px;border-radius:10px;box-shadow:0 2px 10px #0009}.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.chip{background:var(--card);border:1px solid var(--line);color:var(--tx);border-radius:99px;padding:9px 16px;font-weight:700;font-size:14px;cursor:pointer}.chip.on{background:linear-gradient(90deg,#ffb02e,#ff6a3d);color:#16100a;border-color:transparent}\n/*w*/.warn{margin:18px auto 0;max-width:620px;padding:12px 16px;border-radius:12px;background:#2a2110;border:1px solid #6b4d12;color:#ffd58a;font-size:14px;text-align:left}.warn b{color:#ffb02e}\n.logo{display:inline-flex;align-items:center;gap:9px}.logo img{border-radius:50%;display:block}\n.fb{font-size:18px;font-weight:800;color:var(--tx)}.fb2{font-size:15px;font-weight:800;letter-spacing:2px;margin-top:2px;background:linear-gradient(90deg,var(--ac),var(--ac2));-webkit-background-clip:text;background-clip:text;color:transparent}.fr{margin-top:14px;font-size:12px}\n.warn.w2{margin-top:10px;background:#2a1414;border-color:#6b2222;color:#ffb4b4}.warn.w2 b{color:#ff7a7a}\n.ym{position:fixed;inset:0;background:#000b;z-index:50;display:flex;align-items:center;justify-content:center;padding:16px}.yb{position:relative;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;max-width:420px;width:100%;max-height:90vh;overflow:auto}.yx{position:absolute;top:8px;right:12px;background:none;border:0;color:var(--tx);font-size:28px;cursor:pointer}.yi{width:100%;background:#0e1016;color:var(--tx);border:1px solid var(--line);border-radius:10px;padding:12px;font-size:16px;margin:8px 0;font-family:inherit}.yf{display:block;margin:8px 0;font-size:14px;color:var(--mut)}.yf input{display:block;margin-top:6px;color:var(--tx)}.yrow{display:flex;align-items:center;gap:10px;margin:8px 0}.av{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;background:linear-gradient(135deg,#ffb02e,#ff6a3d);color:#16100a;font-weight:800;overflow:hidden;flex:none}.av img{width:100%;height:100%;object-fit:cover}.yer{color:#ff8a8a;font-size:14px;min-height:18px;margin:4px 0}.ycode{background:#0e1016;border:1px dashed #ffb02e;border-radius:10px;padding:12px;font-weight:800;letter-spacing:1px;text-align:center;margin:10px 0;word-break:break-all}.yk{margin-top:26px}.yk .btn.on{background:linear-gradient(90deg,#ffb02e,#ff6a3d);color:#16100a}.yform,.yc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0}.yc{display:flex;gap:10px}.ybody{min-width:0}.ytxt{white-space:pre-wrap;word-break:break-word;margin-top:4px}.btn.lock{opacity:.75}#dmsg{font-size:13px;color:var(--mut);margin-top:8px}
footer{margin-top:50px;border-top:1px solid var(--line);color:var(--mut);font-size:13px;text-align:center}footer .w{padding:22px 18px}"""

def img(u, depth):
    return u if u.startswith('http') else ('../'*depth + u)

PAL = [('#3b2a6b','#a8452e'),('#12485b','#2b8a6e'),('#5b1e3a','#c2562f'),('#2a3f6b','#7a3fb0'),('#4b3a0e','#b8741a'),('#1d4d2e','#3a7ca5')]
def badge(g):
    if g.get('hazirlaniyor'): return '<span class="db hz">HAZIRLANIYOR</span>'
    return '<span class="db">TÜRKÇE DUBLAJ</span>' if 'd' in g.get('tur','') else ''

def cover(g, depth=0):
    c = PAL[int(hashlib.md5(g['slug'].encode()).hexdigest(), 16) % len(PAL)]
    if g.get('kapak'): return f'<div class="cv" role="img" aria-label="{e(g["ad"])} Türkçe yama kapağı" style="height:auto;aspect-ratio:3/4;padding:0;background:url(\'{e(img(g["kapak"],depth))}\') center/cover">{badge(g)}</div>'
    return f'<div class="cv" style="background:linear-gradient(135deg,{c[0]},{c[1]})">{e(g["ad"])}{badge(g)}</div>'

def social():
    o = []
    if S['telegram']: o.append(f'<a class="btn" href="{e(S["telegram"])}" rel="noopener">Telegram kanalı</a>')
    if S['discord']: o.append(f'<a class="btn" href="{e(S["discord"])}" rel="noopener">Discord</a>')
    for k,t in (('youtube','YouTube'),('tiktok','TikTok'),('instagram','Instagram'),('x','X')):
        if S.get(k): o.append(f'<a class="btn" href="{e(S[k])}" rel="noopener">{t}</a>')
    return o

MJS = """<script>var mb=document.getElementById('mb'),mp=document.getElementById('mp');mb.onclick=function(){var o=mp.classList.toggle('o');mb.setAttribute('aria-expanded',o)};mp.onclick=function(ev){if(ev.target.tagName=='A')mp.classList.remove('o')}</script>"""

def warn():
    a = f'<div class="warn"><b>Uyarı:</b> {e(S["uyari"])}</div>' if S.get('uyari') else ''
    b = f'<div class="warn w2"><b>Uyarı:</b> {e(S["uyari2"])}</div>' if S.get('uyari2') else ''
    return a + b

def page(title, desc, path, body, depth, extra=''):
    pre = '../' * depth
    canon = f'<link rel="canonical" href="{base}{path}">' if base else ''
    if S.get('google_dogrulama'): canon += '<meta name="google-site-verification" content="' + S['google_dogrulama'] + '">'
    chat = S.get('telegram_sohbet') or S['telegram']
    items = [('Ana sayfa', pre or './'), ('🎮 Oyun isteği', pre+'istek.html')]
    if chat: items.append(('💬 Yorum yap (Telegram sohbet)', chat))
    for t_, k_ in (('Telegram kanalı','telegram'),('Discord','discord'),('YouTube','youtube'),('TikTok','tiktok'),('Instagram','instagram'),('X','x')):
        if S.get(k_): items.append((t_, S[k_]))
    menu = ''.join(f'<a href="{e(h)}"' + ('' if h.startswith('.') else ' rel="noopener"') + f'>{e(t)}</a>' for t, h in items)
    nav = '<button id="mb" aria-label="Menü" aria-expanded="false"><span></span><span></span><span></span></button>'
    return f"""<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0b0c10"><link rel="icon" type="image/png" href="{pre}img/bayrak.png">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{canon}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<style>{CSS}</style></head><body>
<header><div class="w"><a class="logo" href="{pre or './'}"><img src="{pre}img/bayrak.png" alt="" width="30" height="30"><span>Android <b>Türkçe Yama</b></span></a>{nav}</div><div id="mp">{menu}</div></header>
<main class="w">{body}</main>
<footer><div class="w"><div class="fb">Android Türkçe Yama Merkezi</div><div class="fb2">MUSAB ÇEVİRİ</div><div class="fr">© {datetime.date.today().year} · Oyunların tüm hakları sahiplerine aittir.</div></div></footer>{MJS}{extra}<script src="{pre}yorum.js?v={int(__import__("time").time())}" defer></script>
</body></html>"""

# ana sayfa
cards = ''
for g in G:
    cards += (f'<a class="card" data-t="{g.get("tur","")}" data-d="{g.get("tarih","")}" data-p="{g.get("populer",0)}" data-n="{e(g["ad"].lower())}" data-s="{e((g["ad"]+" "+g["ozet"]+" "+g["slug"].replace("-"," ")).lower())}" href="oyun/{g["slug"]}.html">{cover(g)}'
              f'<div class="cb"><h2>{e(g["ad"])} Türkçe Yama</h2><p>{e(g["ozet"])}</p>'
              f'{('<span class="tag a">'+e(g["surum"])+'</span>') if g["surum"] else ''}<span class="tag">{e(g["platform"])}</span>{('<span class="tag">'+e(g["boyut"])+'</span>') if g.get("boyut") else ''}<span class="tag">{e(YAP)}</span></div></a>')
btns = ''.join(social()) + '<a class="btn p" href="istek.html">🎮 Oyun isteği</a>'
body = (f'<section class="hero"><h1>{e(AD)}</h1><p>{e(S["slogan"])}</p>'
        f'<span class="by">Çeviri ve dublaj: <b>{e(YAP)}</b></span>'
        f'<div class="row">{btns}</div></section>'
        f'{warn()}<input id="q" type="search" placeholder="Oyun ara... (örnek: fnaf)">'
        f'<div class="chips"><button class="chip" data-f="a">Türkçe Altyazılı</button><button class="chip" data-f="d">Türkçe Dublaj</button><button class="chip" data-f="h">Hazırlanan Yamalar</button></div>'
        f'<div class="bar"><span class="mut">BULUNAN: <b id="cnt">{len(G)}</b> İÇERİK</span>'
        f'<select id="sort" aria-label="Sırala"><option value="d">En Yeniler</option><option value="p">Popülerlik</option><option value="n">İsim (A-Z)</option></select></div>'
        f'<div class="grid" id="g">{cards}</div>')
js = """<script>var q=document.getElementById('q'),sel=document.getElementById('sort'),gr=document.getElementById('g'),cnt=document.getElementById('cnt');
var fl='';document.querySelectorAll('.chip').forEach(function(b){b.onclick=function(){var on=b.classList.contains('on');document.querySelectorAll('.chip').forEach(function(x){x.classList.remove('on')});if(!on){b.classList.add('on');fl=b.dataset.f}else fl='';run()}});
function run(){var v=q.value.toLowerCase(),k=sel.value,c=[].slice.call(gr.children);
c.sort(function(a,b){if(k=='n')return a.dataset.n.localeCompare(b.dataset.n,'tr');if(k=='p')return b.dataset.p-a.dataset.p;return b.dataset.d.localeCompare(a.dataset.d)});
var n=0;c.forEach(function(x){var ok=x.dataset.s.indexOf(v)>-1&&(!fl||x.dataset.t.indexOf(fl)>-1);x.style.display=ok?'':'none';if(ok)n++;gr.appendChild(x)});cnt.textContent=n}
q.addEventListener('input',run);sel.addEventListener('change',run);run()</script>"""
os.makedirs(os.path.join(D, 'oyun'), exist_ok=True)
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(
    page(f'{AD} | {YAP}', S['slogan'] + ': ' + ', '.join(g['ad'] for g in G), '/', body, 0, js))

# oyun sayfaları
urls = ['/']
for g in G:
    path = f'/oyun/{g["slug"]}.html'; urls.append(path)
    link_ = g['indirme'] or S['telegram']
    dl = ('<span class="btn p off">Hazırlanıyor, yakında</span>' if g.get('hazirlaniyor') else '<a class="btn p lock" id="dl" href="#" rel="noopener"' + (' data-v="' + e(json.dumps([x['ad'] + ' · ' + x['not'] for x in g['surumler']], ensure_ascii=False)) + '"' if g.get('surumler') else '') + '>🔒 İndir</a>')
    shots = ''.join(f'<img src="{e(img(u,1))}" alt="{e(g["ad"])} Türkçe yama ekran görüntüsü" loading="lazy">' for u in g.get('ekran', []))
    shots = f'<div class="shots">{shots}</div>' if shots else ''
    vid = f'<div class="vid"><iframe src="{e(g["video"])}" title="{e(g["ad"])} Türkçe yama tanıtımı" allowfullscreen loading="lazy"></iframe></div>' if g['video'] else ''
    ul = lambda xs: '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'
    ol = '<ol>' + ''.join(f'<li>{e(x)}</li>' for x in g['kurulum']) + '</ol>'
    body = (f'<section class="hero"><h1>{e(g["ad"])} Türkçe Yama</h1><p>{e(g["ozet"])}</p>'
            f'<span class="by">Çeviri: <b>{e(YAP)}</b> · {e(g["platform"])} · {e(g["surum"])}'+(' · '+e(g["boyut"]) if g.get("boyut") else '')+'</span>'
            + ('<div style="margin-top:12px"><span class="db" style="position:static;display:inline-block">TÜRKÇE DUBLAJ</span></div>' if 'd' in g.get('tur','') else '')
            + f'<div class="row">{dl}{"".join(social())}</div>'+('' if g.get('hazirlaniyor') else '<div id="dmsg"></div>')+f'{warn()}</section>{vid}{shots}'
            + '<div class="pn"><h2 class="s">Çeviri kapsamı</h2>' + ul(g["kapsam"])
            + (f'<h2 class="s">Kurulum</h2>{ol}' if g['kurulum'] else '')
            +(f'<h2 class="s">Notlar</h2><p class="mut">{e(g["notlar"])}</p>' if g['notlar'] else '')+'</div>'
            +('' if g.get('hazirlaniyor') else f'<div id="yk" data-slug="{g["slug"]}"></div>')+f'<p style="margin-top:20px"><a href="../">← Tüm yamalar</a></p>')
    t = f'{g["ad"]} Türkçe Yama ({g["platform"]}) | {AD}'
    open(os.path.join(D, 'oyun', g['slug'] + '.html'), 'w', encoding='utf-8').write(page(t, f'{g["ad"]} Türkçe yama indir. {g["ozet"]}', path, body, 1))

# oyun isteği sayfası
body = ('<section class="hero"><h1>Oyun isteği</h1><p>Hangi oyunun Türkçe yaması yapılsın? İste, beğen; en çok beğenilen sıraya girer.</p></section>'
        '<div id="ist"></div><p style="margin-top:20px"><a href="./">← Tüm yamalar</a></p>')
open(os.path.join(D, 'istek.html'), 'w', encoding='utf-8').write(page(f'Oyun isteği | {AD}', 'Türkçe yaması yapılmasını istediğin Android oyununu öner, en çok beğenilenler sıraya girer.', '/istek.html', body, 0))
urls.append('/istek.html')

# panelden eklenen oyunlar için ortak sayfa (içerik yorum.js ile yüklenir)
body = '<div id="dg"><p class="mut">Yükleniyor...</p></div><p style="margin-top:20px"><a href="./">← Tüm yamalar</a></p>'
open(os.path.join(D, 'oyun.html'), 'w', encoding='utf-8').write(page(f'Oyun | {AD}', 'Android Türkçe yama', '/oyun.html', body, 0))

if base:
    sm = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{base}{u}</loc></url>' for u in urls) + '</urlset>'
    open(os.path.join(D, 'sitemap.xml'), 'w').write(sm)
    open(os.path.join(D, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
print('Tamam:', len(G), 'oyun,', len(urls), 'sayfa')
