import re,sys
D=sys.argv[1]
TEST_SITE='--test' in sys.argv   # --test: hide from search engines (for preview copies like hqrecords.io/jmtest1)
V='42'  # stylesheet cache-buster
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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={V}">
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
