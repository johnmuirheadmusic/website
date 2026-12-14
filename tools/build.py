import re,sys
D=sys.argv[1]
TEST_SITE='--test' in sys.argv   # --test: hide from search engines (for preview copies like hqrecords.io/jmtest1)
V='43'  # stylesheet cache-buster
META_PIXEL='897198994093973'  # Meta Pixel / dataset ID (same pixel the Squarespace site used). Empty = no pixel.
# The pixel only runs on johnmuirhead.com, so test copies (github.io, previews) don't send fake leads.
def icon(n):
    s=open(f'{D}/icons/{n}.svg').read()
    s=re.sub(r'<title>.*?</title>','',s)
    return s.replace('<svg ','<svg aria-hidden="true" focusable="false" ')
SHOP='https://johnmuirhead.myshopify.com/collections/all'
LAYLO='https://laylo.com/johnmuirhead'
L={
 'spotify':'https://open.spotify.com/artist/5LbFyIkuT9CraXUmsARWX0',
 'spotify_album':'https://open.spotify.com/album/6AYwYMBY1dSlJPKGKA9pNv',
 'apple':'https://music.apple.com/ca/album/the-nomad-the-never-ending-road/6769673332',
 'youtube':'https://www.youtube.com/watch?v=0LYYtNB-fHs&amp;list=OLAK5uy_nViiC2gw8xYWdQPqIkBTFKnNDb2EpjHGA',
 'amazon':'https://music.amazon.ca/albums/B0H1WBNXWY',
 'bandcamp':'https://johnmuirhead.bandcamp.com/album/the-nomad-the-never-ending-road',
 'vinyl':'https://johnmuirhead.myshopify.com/products/the-nomad-the-never-ending-road-lp?variant=43940552507457',
 'instagram':'https://www.instagram.com/johnpmuirhead','tiktok':'https://www.tiktok.com/@johnwritessongs','facebook':'https://www.facebook.com/johnmuirheadmusic/'}
NAV=[('index.html','Home'),('tour.html','Tour'),('music.html','Music'),(SHOP,'Shop'),('contact.html','Contact'),('signup.html','Sign Up')]
SOC=[('instagram','instagram','Instagram'),('tiktok','tiktok','TikTok'),('facebook','facebook','Facebook'),('spotify','spotify','Spotify')]
SEATED='<div id="seated-55fdf2c0" data-artist-id="60f73c8d-c83c-4fd1-a459-59cefa91c179" data-css-version="4"></div>'

def socials(cls):
    return f'<div class="{cls}">'+''.join(f'<a href="{L[n]}" target="_blank" rel="noopener" aria-label="{lbl}">{icon(i)}</a>' for n,i,lbl in SOC)+'</div>'


def pixel_head():
    if not META_PIXEL: return ''
    return f"""
<script>
if(/(^|\\.)johnmuirhead\\.com$/.test(location.hostname)){{
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{META_PIXEL}');fbq('track','PageView');
/* Every click to a ticket seller or streaming service counts as a Meta "Lead". */
(function(){{var T=/(ticketmaster|eventbrite|seated\\.com|ticketweb|showclix|universe\\.com|dice\\.fm|bandsintown|songkick|tixr|eventim|showpass|ticketscene|tickettailor)/i,
S=/(open\\.spotify\\.com|spotify\\.link|music\\.apple\\.com|youtube\\.com|youtu\\.be|music\\.youtube|music\\.amazon|amazon\\.[a-z.]+\\/music|bandcamp\\.com|tidal\\.com|deezer\\.com)/i;
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a||!window.fbq)return;var h=a.href,c=T.test(h)?'tickets':S.test(h)?'streaming':null;if(!c)return;
var name=(a.getAttribute('aria-label')||a.textContent||'').replace(/\\s+/g,' ').trim().slice(0,80);
fbq('track','Lead',{{content_category:c,content_name:name,page:location.pathname,destination:a.hostname}});}},true);}})();
}}
</script>
"""

def page(file,title,desc,body,current=None,seated=False,home=False):
    ROBOTS='\n<meta name="robots" content="noindex, nofollow">' if TEST_SITE else ''
    nav=''.join(f'<li><a href="{h}"'+(' target="_blank" rel="noopener"' if h.startswith('http') else '')+(' aria-current="page"' if h==current else '')+f'>{t}</a></li>' for h,t in NAV)
    html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">{ROBOTS}
<meta name="theme-color" content="#31261d">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={V}">{pixel_head()}
</head>
<body{' class="home"' if home else ''}>
<header class="site-header">
  <a class="brand" href="index.html" aria-label="John Muirhead, home"><img class="brand-light" src="img/wordmark-stacked-beige.png" alt="John Muirhead"><img class="brand-dark" src="img/wordmark-stacked-brown.png" alt=""></a>
  <nav aria-label="Main"><ul class="nav" id="nav">{nav}</ul></nav>
  {socials('header-socials')}
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <img class="footer-mark" src="img/wordmark-stacked-beige.png" alt="John Muirhead">
  {socials('footer-socials')}
  <small>Management &middot; <a href="mailto:info@enlightenedmanagement.com">info@enlightenedmanagement.com</a><br>&copy; 2026 John Muirhead</small>
</footer>
<img class="grit" src="img/grit-warm.jpg" alt="" aria-hidden="true">
<script>
(function(){{var b=document.body,btn=document.querySelector('.menu-btn'),h=document.querySelector('.site-header');
btn.addEventListener('click',function(){{var o=b.classList.toggle('menu-open');btn.setAttribute('aria-expanded',o);btn.textContent=o?'Close':'Menu';}});
var f=function(){{h.classList.toggle('solid',window.scrollY>80)}};f();window.addEventListener('scroll',f,{{passive:true}});
}})();
</script>
{'<script src="https://widget.seated.com/app.js"></script>' if seated else ''}
{'<script src="tilt.js"></script>' if file=='music.html' else ''}
{'<script src="https://embed.laylo.com/laylo-sdk.js"></script>' if file in ('contact.html','signup.html') else ''}
</body>
</html>
'''
    open(f'{D}/{file}','w').write(html)

TORN='<div class="torn" aria-hidden="true"></div>'
TORN_TOP='<div class="torn torn-top" aria-hidden="true"></div>'
NOTE='<div class="dates-note"><p>Don&rsquo;t see your city?</p><a class="btn" href="signup.html">Join the Travellers</a></div>'

# ---------- HOME ----------
HERO_NAV=''.join(f'<li><a href="{h}"'+(' target="_blank" rel="noopener"' if h.startswith('http') else '')+f'>{t}</a></li>' for h,t in NAV if t!='Home')
page('index.html','John Muirhead','Toronto troubadour John Muirhead. Tour dates, music and more.',f'''<section class="hero">
  <img class="hero-photo" src="img/hero-uncropped.jpg" alt="John Muirhead leaning on a leather booth by a ferry window">
  <a class="scroll-cue" href="#dates" aria-label="Scroll to tour dates"><svg viewBox="0 0 24 48" aria-hidden="true"><path d="M12 2v42M3 35l9 9 9-9" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
  {TORN}
</section>
<script>
/* line John's nose up with the scroll arrow (centre of the screen) at any size */
(function(){{var img=document.querySelector('.hero-photo'),hero=img.parentNode,NOSE=0.53,R=1.5;
function place(){{var W=hero.clientWidth,H=hero.clientHeight;
  var Wi=Math.max(W*1.075,H*R),Hi=Wi/R,x=W/2-NOSE*Wi,EYES=0.47,y=Math.min(0,Math.max(H-Hi,H*0.40-EYES*Hi));
  img.style.cssText='object-fit:fill;inset:auto;left:'+x.toFixed(1)+'px;top:'+y.toFixed(1)+'px;width:'+Wi.toFixed(1)+'px;height:'+Hi.toFixed(1)+'px;max-width:none';}}
place();addEventListener('resize',place);}})();
</script>
<section id="dates" class="scene">
  <img class="scene-bg road" src="img/road.jpg" alt="">
  <div class="scene-inner">
    <h2 class="visually-hidden">The Never Ending Road Tour</h2>
    <img class="ner-mark" src="img/ner-tour-wordmark-beige.png" alt="">
    <div class="dates">{SEATED}</div>
    {NOTE}
  </div>
  {TORN}
</section>''',seated=True,home=True)

# ---------- TOUR ----------
page('tour.html','Tour | John Muirhead','The Never Ending Road Tour: upcoming John Muirhead dates and tickets.',f'''<section class="title-scene">
  <img class="scene-bg toned" src="img/tour.jpg" alt="" style="object-position:50% 72%">
  <div class="title-lockup">
    <h1 class="visually-hidden">The Never Ending Road Tour</h1>
    <img class="title-logo" src="img/ner-tour-wordmark-beige.png" alt="">
  </div>
  {TORN}
</section>
<section class="scene">
  <img class="scene-bg road" src="img/road.jpg" alt="">
  <div class="scene-inner">
    <div class="dates">{SEATED}</div>
    {NOTE}
  </div>
  {TORN}
</section>''',current='tour.html',seated=True)

# ---------- MUSIC ----------
CARD_IMGS=[('lp-1.jpg','The Nomad &amp; The Never Ending Road album cover','The LP'),('lp-2.webp','The Nomad &amp; The Never Ending Road vinyl, jacket and inner sleeve','Jacket &amp; inner sleeve'),('lp-3.webp','Brown vinyl record with John Muirhead centre label','On brown vinyl')]
CARDS='\n    '.join(f'''<a class="tilt{' cutout' if img.endswith('.webp') else ''}" style="--mask:url(img/{img})" href="{L['vinyl']}" target="_blank" rel="noopener" aria-label="{cap}: get the vinyl in John's store"><div class="tilt-shadow" aria-hidden="true"></div><div class="tilt-body"><img src="img/{img}" alt="{alt}" loading="lazy"><span class="tilt-glare" aria-hidden="true"></span></div><span class="tilt-caption" aria-hidden="true">{cap}</span></a>''' for img,alt,cap in CARD_IMGS)
plats=[('spotify','spotify','Spotify'),('apple','applemusic','Apple Music'),('youtube','youtube','YouTube'),('amazon','amazonmusic','Amazon Music'),('bandcamp','bandcamp','Bandcamp')]
pl=''.join(f'<a class="platform" href="{L[k]}" target="_blank" rel="noopener" aria-label="Listen on {n}">{icon(i)}<span>{n}</span></a>' for k,i,n in plats)
page('music.html','Music | John Muirhead','The new album The Nomad & The Never Ending Road, out now.',f'''<section class="title-scene short">
  <img class="scene-bg toned" src="img/music-bg.jpg" alt="" style="object-position:50% 30%">
  <div class="title-lockup">
    <span class="kicker">New album</span>
    <h1 class="visually-hidden">The Nomad &amp; The Never Ending Road</h1>
    <img class="album-mark" src="img/nomad-ner-logo-beige.png" alt="">
    <span class="kicker light">Out now</span>
    <nav class="platforms" aria-label="Listen on">{pl}</nav>
  </div>
  {TORN}
</section>
<section class="plain"><div class="wrap">
  <div class="lp-cards">
    {CARDS}
  </div>
  <div class="album-links">
    <a class="btn" href="{L['vinyl']}" target="_blank" rel="noopener">Get the vinyl</a>
  </div>
</div></section>''',current='music.html')

# ---------- CONTACT ----------
page('contact.html','Contact | John Muirhead','Management contact for John Muirhead.',f'''<section class="title-scene full contact">
  <img class="scene-bg" src="img/contact-gas.jpg" alt="" style="object-position:58% 50%">
  <div class="title-lockup">
    <h1 class="title-text">Management</h1>
    <a class="big-email" href="mailto:info@enlightenedmanagement.com">info@enlightenedmanagement.com</a>
    <span class="rule" aria-hidden="true"></span>
    <div class="laylo-embed"><iframe id="laylo-drop-0407d842-5476-435c-bd1f-8ded41a663d9" title="Join the Travellers: sign up for updates from John Muirhead" frameborder="0" scrolling="no" allow="web-share" allowtransparency="true" style="width: 1px; min-width: 100%; max-width: 1000px" src="https://embed.laylo.com?dropId=0407d842-5476-435c-bd1f-8ded41a663d9&amp;color=c19b6f&amp;minimal=false&amp;theme=light"></iframe></div>
  </div>
</section>''',current='contact.html')

# ---------- SIGN UP ----------
page('signup.html','Join the Travellers | John Muirhead','Join the Travellers: tour announcements and new music from John Muirhead.',f'''<section class="title-scene full signup">
  <img class="scene-bg" src="img/signup.jpg" alt="" style="object-position:50% 40%">
  <div class="title-lockup">
    <span class="kicker">Join the Travellers</span>
    <h1 class="title-text">Let&rsquo;s keep in touch.</h1>
    <div class="laylo-embed"><iframe id="laylo-drop-0407d842-5476-435c-bd1f-8ded41a663d9" title="Join the Travellers: sign up for updates from John Muirhead" frameborder="0" scrolling="no" allow="web-share" allowtransparency="true" style="width: 1px; min-width: 100%; max-width: 1000px" src="https://embed.laylo.com?dropId=0407d842-5476-435c-bd1f-8ded41a663d9&amp;color=c19b6f&amp;minimal=false&amp;theme=light"></iframe></div>
  </div>
</section>''',current='signup.html')

# =====================================================================
# Short links carried over from the old Squarespace site (Dec 2026).
# These keep johnmuirhead.com/<slug> working after the domain moves.
# Each is <slug>.html at the root; GitHub Pages serves /slug from it.
# Retired slugs are redirected by 404.html (see REDIRECTS below).
# =====================================================================

# ---------- CITY PAGES ----------
CITIES=[
 ('toronto','Toronto','December 12, 2026','Toronto tickets','https://www.ticketmaster.ca/john-muirhead-the-never-ending-tour-toronto-ontario-12-12-2026/event/100064A7B2A42B42'),
 ('georgetown','Georgetown','December 11, 2026','Georgetown tickets','https://www.eventbrite.ca/e/john-muirhead-and-friends-concert-tickets-2002546518544'),
]
for slug,city,date,btn,url in CITIES:
    page(f'{slug}.html',f'{city} | John Muirhead',f'John Muirhead live in {city}, {date}. Tickets on sale now.',f'''<section class="title-scene full">
  <img class="scene-bg toned" src="img/tour.jpg" alt="" style="object-position:50% 72%">
  <div class="title-lockup">
    <img class="title-logo" src="img/ner-tour-wordmark-beige.png" alt="The Never Ending Road Tour">
    <h1 class="title-text">{city}</h1>
    <span class="kicker light">{date}</span>
    <a class="btn" href="{url}" target="_blank" rel="noopener">{btn}</a>
    <a class="text-link" href="tour.html">See all tour dates</a>
  </div>
</section>''')

# ---------- SONG / RELEASE LINK PAGES ----------
PI={'spotify':('spotify','Spotify'),'apple':('applemusic','Apple Music'),'youtube':('youtube','YouTube'),'amazon':('amazonmusic','Amazon Music'),'bandcamp':('bandcamp','Bandcamp')}
AM_NOMAD='https://music.amazon.ca/albums/B0FP9QXZPQ'
SONGS=[
 # slug, title, kicker, note, background, logo?, links, extra button
 ('colours','Colours In My Head','Listen now','',  'music-bg.jpg',None,
   [('spotify','https://open.spotify.com/playlist/0ySAQS5yYDsGp7dzodZN0I?si=1f948ec7152a4a60'),('apple','https://music.apple.com/ca/album/colours-in-my-head-single/1823943193'),('youtube','https://www.youtube.com/watch?v=baPkBZoklPg')],None),
 ('colours-alt','Colours In My Head','Reimagined','',  'music-bg.jpg',None,
   [('spotify','https://open.spotify.com/playlist/4jwDpzeyxPmpuM6kJxWuam?si=a599d164c4f94a20&amp;pt=46670126216bde801c08c4290bb06af6'),('apple','https://music.apple.com/ca/album/colours-in-my-head-reimagined-single/1851496729'),('youtube','https://www.youtube.com/watch?v=baPkBZoklPg')],None),
 ('littlebitlonely','Little Bit Lonely','Listen now','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/playlist/6sMMCKwG4zapwot2yYJRJa?si=d77a79d0b3784212'),('apple','https://music.apple.com/ca/album/little-bit-lonely-single/1790086981'),('youtube','https://www.youtube.com/watch?v=7CqGNLy_9ko')],None),
 ('dontmind','Don&rsquo;t Mind','Listen now','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/playlist/13dJHIAcCo415hoJr6Rx7i?si=e9113094cda04bbe'),('apple','https://music.apple.com/us/album/dont-mind-single/1817806171'),('youtube','https://www.youtube.com/watch?v=0LYYtNB-fHs')],None),
 ('itriedlove','I Tried Love','Listen now','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/track/2gM8rzhLZ1SqynK7dQEiTk?si=26124ecaf2ff4233'),('apple','https://music.apple.com/ca/album/i-tried-love-single/1892149967'),('youtube','https://www.youtube.com/playlist?list=OLAK5uy_nLN6ATRd8-L_d4_EKE7E5ffokZO3WYVf8')],None),
 ('purpleheart','Purple Heart','Listen now','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/track/497W9gvxcTUyXuCDtx4mdu?si=f11e2f7c0a58448a'),('apple','https://music.apple.com/us/song/purple-heart/1885764287'),('youtube','https://www.youtube.com/watch?v=83iY5KX-Fmc'),('amazon','https://music.amazon.ca/albums/B0GSSQY19H?trackAsin=B0GSSKBHWW')],None),
 ('lovedyouwell','Loved You Well','Listen now','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/album/3yGEUH53gDIEIpTfRDpU1N?si=d_Fc0ptaStWdPnmiGseA7A'),('apple','https://music.apple.com/us/album/loved-you-well-single/1867603616'),('amazon','https://music.amazon.ca/albums/B0GFPP9LSV')],None),
 ('everything-everywhere-reimagined','Everything, Everywhere','Reimagined, ft. Abigail Lapell','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/playlist/6sMMCKwG4zapwot2yYJRJa?si=d9dcfc5051564a94'),('apple','https://music.apple.com/us/album/everything-everywhere-reimagined-single/1862567712'),('youtube','https://www.youtube.com/watch?v=3-4vQs1UK_g'),('amazon',AM_NOMAD),('bandcamp','https://johnmuirhead.bandcamp.com/music')],None),
 ('thenomad','The Nomad','Listen now','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/album/6OSGtvY63VG5S2s444EkBo?si=D-rRyTgsTU64KRkVcr_n3w'),('apple','https://music.apple.com/ca/album/the-nomad/1836822008'),('youtube','https://www.youtube.com/c/JohnMuirheadmusic'),('amazon',AM_NOMAD)],None),
 ('thenomad-1','The Nomad','Listen now','','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/playlist/6WJg6xZdiPiq52NymS6kHq?si=f0688a508b7f41ed'),('apple','https://music.apple.com/ca/album/the-nomad/1836822008'),('youtube','https://www.youtube.com/watch?v=_iRX_ymHlig'),('amazon',AM_NOMAD)],None),
 ('theneverendingroad','The Nomad &amp; The Never Ending Road','New album','','music-bg.jpg','img/nomad-ner-logo-beige.png',
   [('spotify',L['spotify_album']),('apple',L['apple']),('youtube',L['youtube']),('amazon',L['amazon']),('bandcamp',L['bandcamp'])],('Get the vinyl',L['vinyl'])),
 ('sideroads','Side Roads','New EP','Reimagined tracks from <em>The Nomad &amp; The Never Ending Road</em>','music-bg.jpg',None,
   [('spotify','https://open.spotify.com/album/13J7HQoQDij9BOdTDkEXh3?si=3YF5QWoMRviSqOSF9uzTKg'),('apple','https://music.apple.com/ca/album/side-roads-ep/6815000628'),('youtube','https://www.youtube.com/watch?v=tiB-F7nvwfk&amp;list=OLAK5uy_nEweW2amzxZzkb3vV2f3dTYoi6Jb9cuF8'),('bandcamp','https://johnmuirhead.bandcamp.com/album/side-roads')],None),
]
for slug,title,kick,note,bg,logo,links,extra in SONGS:
    pl=''.join(f'<a class="platform" href="{u}" target="_blank" rel="noopener" aria-label="Listen on {PI[k][1]}">{icon(PI[k][0])}<span>{PI[k][1]}</span></a>' for k,u in links)
    head=(f'<h1 class="visually-hidden">{title}</h1><img class="album-mark" src="{logo}" alt="">' if logo else f'<h1 class="title-text">{title}</h1>')
    plain=re.sub('<[^>]+>','',title).replace('&amp;','&').replace('&rsquo;',"'")
    page(f'{slug}.html',f'{title} | John Muirhead',f'Listen to {plain} by John Muirhead.',f'''<section class="title-scene full">
  <img class="scene-bg toned" src="img/{bg}" alt="" style="object-position:50% 30%">
  <div class="title-lockup">
    <span class="kicker">{kick}</span>
    {head}
    {f'<p class="lede">{note}</p>' if note else ''}
    <nav class="platforms" aria-label="Listen on">{pl}</nav>
    {f'<a class="btn" href="{extra[1]}" target="_blank" rel="noopener">{extra[0]}</a>' if extra else ''}
  </div>
</section>''')

# ---------- LINKS (link-in-bio) ----------
LINKS_LIST=[('Stream The Nomad &amp; The Never Ending Road','theneverendingroad.html'),('Get the vinyl',L['vinyl']),('Tour tickets','tour.html'),('Join the Travellers','signup.html'),('Merch store',SHOP),('Join the community on Discord','https://discord.gg/CAjuP5R5sQ'),('Sign up to DistroKid (my referral link)','https://distrokid.com/vip/seven/1122035')]
lk=''.join(f'<a class="btn" href="{h}"'+(' target="_blank" rel="noopener"' if h.startswith('http') else '')+f'>{t}</a>' for t,h in LINKS_LIST)
page('links.html','Links | John Muirhead','Music, tour tickets, vinyl and more from John Muirhead.',f'''<section class="title-scene full">
  <img class="scene-bg toned" src="img/road.jpg" alt="">
  <div class="title-lockup">
    <span class="kicker">John Muirhead</span>
    <div class="link-stack">{lk}</div>
    {socials('link-socials')}
  </div>
</section>''')

# ---------- EPK ----------
AWARDS=['Ontario Folk Awards, Album of the Year, <em>Traveller</em> (2022)','Forest City London Music Awards, Folk/Roots Artist of the Year (2020)','Folk Roots Radio International Song of the Year, Top 5 finalist (2019)','Canadian Folk Music Awards, Young Performer of the Year nominee (2017)','Canadian Songwriting Competition, Best Lyrics, Top 5 finalist (2017)','Western University Composition Competition, winner (2017)','Folk Music Ontario, Taylor Mitchell Bursary (2016)']
STATS=[('8M+','streams'),('15M+','TikTok views'),('300K+','followers'),('37','sold-out dates, 2025 Canadian headline tour')]
st=''.join(f'<div class="stat"><b>{n}</b><span>{t}</span></div>' for n,t in STATS)
aw=''.join(f'<li>{a}</li>' for a in AWARDS)
page('electronic-press-kit.html','EPK | John Muirhead','Electronic press kit for Toronto indie-folk singer-songwriter John Muirhead.',f'''<section class="title-scene short">
  <img class="scene-bg toned" src="img/music-bg.jpg" alt="" style="object-position:50% 30%">
  <div class="title-lockup">
    <span class="kicker">Electronic press kit</span>
    <h1 class="title-text">John Muirhead</h1>
    <span class="kicker light">Indie-folk singer-songwriter &middot; Toronto</span>
  </div>
  {TORN}
</section>
<section class="plain"><div class="wrap narrow epk">
  <div class="stats">{st}</div>
  <h2>Bio</h2>
  <p>John Muirhead is an indie-folk singer-songwriter based in Toronto. He has toured across Canada and Europe, played festivals including Winnipeg Folk Festival and CityFolk, and opened for Arkells and Whitehorse. He has written with Simon Ward of The Strumbellas, among others.</p>
  <p>His new album, <em>The Nomad &amp; The Never Ending Road</em>, produced by Ryan Worsley, came out in July 2026.</p>
  <h2>Press</h2>
  <blockquote>&ldquo;A real talent for writing, a true sense of melody, and a voice that sets him apart from other artists.&rdquo;<cite>Music for Your Heart</cite></blockquote>
  <blockquote>&ldquo;John Muirhead is the next Joel Plaskett.&rdquo;<cite>Muskoka Music Festival</cite></blockquote>
  <h2>Awards &amp; recognition</h2>
  <ul class="awards">{aw}</ul>
  <h2>Listen</h2>
  <iframe class="spotify-embed" title="John Muirhead on Spotify" src="https://open.spotify.com/embed/playlist/6sMMCKwG4zapwot2yYJRJa?utm_source=generator&amp;theme=0" height="380" frameborder="0" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe>
  <h2>Contact</h2>
  <p>For all inquiries: <a href="mailto:info@enlightenedmanagement.com">info@enlightenedmanagement.com</a></p>
  <p class="funders">With support from the Ontario Arts Council, FACTOR and Fondation SOCAN.</p>
</div></section>''')

# ---------- 404 + REDIRECTS for retired Squarespace links ----------
TOUR_SLUGS='home:index tour:tour contact:contact cart:SHOP traveller-credits:music edmonton-november2025:tour edmonton:tour victoriabc:tour vancouver:tour lakecountry:tour penticton:tour regina:tour saskatoon:tour winnipeg:tour thunderbay:tour sault:tour ottawa:tour kingston:tour parrysound:tour owensound:tour harrisonhotsprings:tour london-uk1:tour germany:tour epk:electronic-press-kit'
KEEP=[s for s,*_ in CITIES]+[s[0] for s in SONGS]+['links','electronic-press-kit','music','signup','index']
import json
RMAP={k:v for k,v in (p.split(':') for p in TOUR_SLUGS.split())}
for k in KEEP: RMAP.setdefault(k,k)
NF=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | John Muirhead</title><meta name="robots" content="noindex">
<script>
(function(){{var M={json.dumps(RMAP)},SHOP="{SHOP}";
var gh=/\\.github\\.io$/.test(location.hostname),base=gh?"/"+location.pathname.split("/")[1]+"/":"/";
document.write('<base href="'+base+'">');
var slug=location.pathname.slice(base.length).replace(/\\/+$/,"").replace(/\\.html$/,"").toLowerCase();
var t=M[slug];if(t){{location.replace(t==="SHOP"?SHOP:base+(t==="index"?"":t));}}
}})();
</script>
<meta name="theme-color" content="#31261d">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={V}">
</head><body>
<main><section class="title-scene full">
  <img class="scene-bg toned" src="img/road.jpg" alt="">
  <div class="title-lockup">
    <span class="kicker">Wrong turn</span>
    <h1 class="title-text">This road doesn&rsquo;t go anywhere.</h1>
    <a class="btn" href="./">Back home</a>
    <a class="text-link" href="tour.html">See tour dates</a>
  </div>
</section></main>
<img class="grit" src="img/grit-warm.jpg" alt="" aria-hidden="true">
</body></html>
'''
open(f'{D}/404.html','w').write(NF)
