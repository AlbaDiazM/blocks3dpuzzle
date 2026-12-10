import json
HEAD_EXTRA = """<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"></script>
<script>(adsbygoogle = window.adsbygoogle || []).push({google_ad_client: "ca-pub-6019224176030116", enable_page_level_ads: true});</script>
<script>(function(i,s,o,g,r,a,m){i['GoogleAnalyticsObject']=r;i[r]=i[r]||function(){(i[r].q=i[r].q||[]).push(arguments)},i[r].l=1*new Date();a=s.createElement(o),m=s.getElementsByTagName(o)[0];a.async=1;a.src=g;m.parentNode.insertBefore(a,m)})(window,document,'script','https://www.google-analytics.com/analytics.js','ga');ga('create','UA-151321131-1','auto');ga('send','pageview');</script>"""

GP = "https://play.google.com/store/apps/details?id=com.TrendMobGames.Blocks3DPuzzle"
AS = "https://apps.apple.com/app/blocks3dpuzzle/id1616312511"
SOC = [("Instagram", "https://www.instagram.com/blocks3dpuzzle/"),
       ("Facebook", "https://www.facebook.com/profile.php?id=105596411825389"),
       ("X / Twitter", "https://twitter.com/blocks_3dpuzzle"),
       ("YouTube", "https://www.youtube.com/channel/UCU9OYqmf9c__rUXFFxWg4NA"),
       ("Twitch", "https://www.twitch.tv/blocks3dpuzzle")]

T = {
 'en': dict(
   lang='en', title='Blocks 3D Puzzle – 350 levels in 7 worlds | Puzzle game for Android',
   desc='Blocks 3D Puzzle: rebuild the goal figure by dragging 3D blocks onto the board. 350 levels in 7 worlds, a new daily puzzle, hints, chests and achievements.',
   hero_alt='Blocks 3D Puzzle – 350 levels, 7 worlds',
   h1='The real 3D puzzle game', sub='Look at the figure, drag the blocks, rotate the board… and rebuild it exactly. 350 levels across 7 worlds to train your mind.',
   cta='Get it on Google Play', ios='Also on the App Store',
   how_t='How to play',
   how=[('Look at the goal','The goal card shows the figure you have to build.','w0'),
        ('Drag the blocks','Pick a piece from the panel on the right and drop it on the board.','w3'),
        ('Rotate the board','Swipe to turn the figure and check every side.','w4')],
   feat_t='What you will find',
   feat=[('🌍','7 worlds','Forest, desert, ocean, ice, Japan, space and lava. Each one with its own scenery.'),
         ('🧩','350 levels','From Beginner to Maniac, with difficulty that grows step by step.'),
         ('📅','Daily puzzle','A brand-new puzzle every day, generated just for that day.'),
         ('💡','Hints','Stuck? Tap the bulb and it shows you where a piece goes.'),
         ('⭐','Stars and chests','Finish fast to earn 3 stars. Every 10 levels a chest opens.'),
         ('🏆','Achievements','Collect achievements as you master the game.')],
   worlds_t='7 worlds to explore', worlds=['Forest','Desert','Ocean','Ice','Japan','Space','Lava'],
   shots_t='Screenshots', shots='en', vid_t='See it in action', vid_s='Three expert levels solved at full speed.', rew_t='Stars, coins and chests', rew_s='Finish fast to earn 3 stars and coins. Every 10 new levels a chest opens with coins and hints.',
   dl_t='Are you smart enough to solve them all?', dl_s='Free download. Works offline.',
   follow='Follow us', privacy='Privacy Policy', cookies='Cookies policy', contact='Contact',
   other=('Español','blocks-puzzle-3d/index.html'), base='', hero='hero_en.jpg'),
 'es': dict(
   lang='es', title='Blocks 3D Puzzle – 350 niveles en 7 mundos | Juego de puzles para Android',
   desc='Blocks 3D Puzzle: reconstruye la figura objetivo arrastrando bloques 3D al tablero. 350 niveles en 7 mundos, un puzle nuevo cada día, pistas, cofres y logros.',
   hero_alt='Blocks 3D Puzzle – 350 niveles, 7 mundos',
   h1='El auténtico puzle en 3D', sub='Mira la figura, arrastra los bloques, gira el tablero… y reconstrúyela exacta. 350 niveles en 7 mundos para entrenar tu mente.',
   cta='Descárgalo en Google Play', ios='También en App Store',
   how_t='Cómo se juega',
   how=[('Mira el objetivo','La tarjeta del objetivo te enseña la figura que tienes que construir.','w0'),
        ('Arrastra los bloques','Coge una pieza del panel de la derecha y suéltala en el tablero.','w3'),
        ('Gira el tablero','Desliza para dar la vuelta a la figura y verla por todos lados.','w4')],
   feat_t='Qué vas a encontrar',
   feat=[('🌍','7 mundos','Bosque, desierto, océano, hielo, Japón, espacio y lava. Cada uno con su propio escenario.'),
         ('🧩','350 niveles','De Principiante a Maníaco, con una dificultad que sube poco a poco.'),
         ('📅','Reto diario','Un puzle nuevo cada día, generado solo para ese día.'),
         ('💡','Pistas','¿Atascado? Toca la bombilla y te enseña dónde va una pieza.'),
         ('⭐','Estrellas y cofres','Termina rápido para ganar 3 estrellas. Cada 10 niveles se abre un cofre.'),
         ('🏆','Logros','Consigue logros a medida que dominas el juego.')],
   worlds_t='7 mundos para explorar', worlds=['Bosque','Desierto','Océano','Hielo','Japón','Espacio','Lava'],
   shots_t='Capturas', shots='es', vid_t='Míralo en acción', vid_s='Tres niveles de experto resueltos a toda velocidad.', rew_t='Estrellas, monedas y cofres', rew_s='Termina rápido para ganar 3 estrellas y monedas. Cada 10 niveles nuevos se abre un cofre con monedas y pistas.',
   dl_t='¿Eres lo bastante listo para resolverlos todos?', dl_s='Descarga gratuita. Funciona sin conexión.',
   follow='Síguenos', privacy='Política de privacidad', cookies='Política de cookies', contact='Contacto',
   other=('English','../index.html'), base='../', hero='hero_es.jpg'),
}

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:Montserrat,system-ui,sans-serif;color:#2e2466;background:#eef6ff;line-height:1.5}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.85);backdrop-filter:blur(10px);border-bottom:1px solid #dfe7ff}
header .wrap{display:flex;align-items:center;justify-content:space-between;height:64px}
header img{height:44px;display:block}
header nav a{font-weight:700;text-decoration:none;margin-left:18px;font-size:14px}
header nav a.lang{background:#6b4de6;color:#fff;padding:7px 14px;border-radius:999px}
.hero{background:linear-gradient(180deg,#bfe4ff,#eef6ff);padding:28px 0 36px}
.hero img.banner{width:100%;display:block;border-radius:24px;box-shadow:0 18px 40px rgba(40,30,120,.25)}
.hero h1{font-size:clamp(28px,4vw,46px);margin:28px 0 8px;font-weight:900;text-align:center}
.hero p{font-size:clamp(16px,1.6vw,19px);max-width:760px;margin:0 auto 22px;text-align:center}
.btns{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:10px;padding:14px 26px;border-radius:999px;font-weight:800;text-decoration:none;font-size:17px}
.btn.gp{background:linear-gradient(180deg,#8fd85a,#55b63a);color:#fff;box-shadow:0 6px 0 #3f8f2a}
.btn.as{background:#fff;color:#2e2466;border:2px solid #cfd8ff}
section{padding:56px 0}
h2{font-size:clamp(24px,3vw,34px);font-weight:900;text-align:center;margin:0 0 30px}
.how{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.how h3 span{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#6b4de6;color:#fff;font-size:16px;margin-right:8px}.lead{text-align:center;margin:-18px 0 24px}.vid{border-radius:24px;overflow:hidden;box-shadow:0 18px 40px rgba(40,30,120,.25);background:#000}.vid video{width:100%;display:block}section.alt{background:#e2ecff}.split{display:grid;grid-template-columns:1.4fr 1fr;gap:32px;align-items:center}.split img{width:100%;border-radius:20px;box-shadow:0 8px 20px rgba(40,30,120,.15)}.split h2{text-align:left}.split p{font-size:17px}
.how .c{background:#fff;border-radius:22px;padding:16px;text-align:center;box-shadow:0 8px 24px rgba(40,30,120,.08)}
.how img{width:100%;border-radius:14px;display:block;margin:0 auto 12px;aspect-ratio:16/9;object-fit:cover}
.how h3{margin:4px 0;font-size:20px}.how p{margin:0;font-size:15px}
.feat{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.feat .c{background:#fff;border-radius:20px;padding:22px;box-shadow:0 8px 24px rgba(40,30,120,.08)}
.feat .i{font-size:34px}.feat h3{margin:6px 0 4px;font-size:19px}.feat p{margin:0;font-size:15px}
.worlds{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.worlds figure:first-child{grid-column:1/-1}
.worlds figure{margin:0;position:relative;border-radius:18px;overflow:hidden;box-shadow:0 8px 20px rgba(40,30,120,.15)}
.worlds img{width:100%;display:block;aspect-ratio:16/9;object-fit:cover}
.worlds figcaption{position:absolute;left:10px;bottom:10px;background:rgba(255,255,255,.92);padding:4px 12px;border-radius:999px;font-weight:800;font-size:14px}
.gal{display:flex;gap:16px;overflow-x:auto;padding:6px 4px 18px;scroll-snap-type:x mandatory}
.gal img{height:440px;border-radius:18px;scroll-snap-align:start;box-shadow:0 8px 20px rgba(40,30,120,.15)}
.dl{background:linear-gradient(135deg,#6b4de6,#9a5cf0);color:#fff;text-align:center;border-radius:28px;padding:44px 20px}
.dl h2{margin-bottom:8px}.dl p{margin:0 0 22px}
footer{padding:36px 0 48px;text-align:center;font-size:14px}
footer .soc a{display:inline-block;margin:4px 8px;font-weight:700}
footer .legal a{margin:0 10px}
@media (max-width:820px){.how,.feat,.split{grid-template-columns:1fr}.split h2{text-align:center}.worlds{grid-template-columns:1fr}.gal img{height:360px}header nav a:not(.lang){display:none}}
"""

def page(k):
    t = T[k]; b = t['base']; a = b + 'assets/'; L = t['shots']
    how = ''.join(f'<div class="c"><img loading="lazy" src="{a}g_{L}_{n}.jpg" alt="{h}"><h3><span>{i+1}</span>{h}</h3><p>{p}</p></div>' for i,(h, p, n) in enumerate(t['how']))
    feat = ''.join(f'<div class="c"><div class="i">{i}</div><h3>{h}</h3><p>{p}</p></div>' for i, h, p in t['feat'])
    worlds = ''.join(f'<figure><img loading="lazy" src="{a}g_{L}_w{i}.jpg" alt="{w}"><figcaption>{i+1}. {w}</figcaption></figure>' for i, w in enumerate(t['worlds']))
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in SOC)
    alt_lang = 'es' if k == 'en' else 'en'
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="alternate" hreflang="{alt_lang}" href="{t['other'][1]}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://albadiazmartin.com/blocks3dpuzzle/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{b}wp-content/uploads/2021/06/cropped-iconPuzzle5-32x32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{b}wp-content/uploads/2021/06/cropped-iconPuzzle5-180x180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800;900&display=swap" rel="stylesheet">
{HEAD_EXTRA}
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap"><a href="#top"><img src="{a}logo.png" alt="Blocks 3D Puzzle"></a>
<nav><a href="#video">{t['vid_t']}</a><a href="#how">{t['how_t']}</a><a href="#worlds">{t['worlds_t']}</a><a class="lang" href="{t['other'][1]}">{t['other'][0]}</a></nav></div></header>
<div class="hero" id="top"><div class="wrap">
<img class="banner" src="{a}{t['hero']}" alt="{t['hero_alt']}">
<h1>{t['h1']}</h1><p>{t['sub']}</p>
<div class="btns"><a class="btn gp" href="{GP}" target="_blank" rel="noopener">▶ {t['cta']}</a><a class="btn as" href="{AS}" target="_blank" rel="noopener"> {t['ios']}</a></div>
</div></div>
<section id="video"><div class="wrap"><h2>{t['vid_t']}</h2><p class="lead">{t['vid_s']}</p>
<div class="vid"><video src="{a}gameplay.mp4" poster="{a}poster.jpg" autoplay muted loop playsinline preload="metadata"></video></div></div></section>
<section id="how" class="alt"><div class="wrap"><h2>{t['how_t']}</h2><div class="how">{how}</div></div></section>
<section><div class="wrap"><h2>{t['feat_t']}</h2><div class="feat">{feat}</div></div></section>
<section id="worlds" class="alt"><div class="wrap"><h2>{t['worlds_t']}</h2><div class="worlds">{worlds}</div></div></section>
<section><div class="wrap"><div class="split"><img loading="lazy" src="{a}g_{L}_win.jpg" alt="{t['rew_t']}"><div><h2>{t['rew_t']}</h2><p>{t['rew_s']}</p></div></div></div></section>
<section><div class="wrap"><div class="dl"><h2>{t['dl_t']}</h2><p>{t['dl_s']}</p><div class="btns"><a class="btn gp" href="{GP}" target="_blank" rel="noopener">▶ {t['cta']}</a><a class="btn as" href="{AS}" target="_blank" rel="noopener"> {t['ios']}</a></div></div></div></section>
<footer><div class="wrap">
<div><strong>{t['follow']}</strong></div><div class="soc">{soc}</div>
<p class="legal"><a href="{b}privacy-policy/index.html">{t['privacy']}</a><a href="{b}politica-de-cookies/index.html">{t['cookies']}</a></p>
<p>{t['contact']}: <a href="mailto:trendmobgames@gmail.com">trendmobgames@gmail.com</a> · © TrendMob Games</p>
</div></footer>
</body>
</html>
"""

open('index.html', 'w').write(page('en'))
open('blocks-puzzle-3d/index.html', 'w').write(page('es'))
print('ok')
