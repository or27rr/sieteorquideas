#!/usr/bin/env python3
"""Genera el sitio estático de Siete Orquídeas en ./dist"""
import json, os, html
from urllib.parse import quote

D = 'https://sieteorquideas.com'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist')
HOY = '2026-12-03'
TEL = '573005207255'
TEL_TXT = '+57 300 520 7255'
EMAIL = 'sieteorquideasco@gmail.com'
IG = 'https://www.instagram.com/sieteorquideas/'
CSSV = '5'

def wa(msg):
    return 'https://wa.me/' + TEL + '?text=' + quote(msg, safe='')

WA_GENERAL = wa('Hola, Siete Orquídeas. Quisiera asesoría para elegir una orquídea.')
WA_ZONA = wa('Hola, Siete Orquídeas. Quisiera confirmar si hacen entregas en mi dirección: ')
WA_PREGUNTA = wa('Hola, Siete Orquídeas. Tengo una pregunta: ')

# ---------------------------------------------------------------- productos
DESC = {
'peregrina': 'Una composición de delicados tonos durazno, rosa y fucsia que aporta calidez, vitalidad y una sutil elegancia a cualquier espacio. Sus pétalos, de textura aterciopelada y matices envolventes, evocan la belleza serena de la naturaleza. De floración expresiva y porte estilizado, Peregrina combina la delicadeza de sus flores con la presencia arquitectónica de sus varas y hojas. Una pieza de arte natural que transforma el entorno sin imponerse, invitando a contemplar la belleza en sus formas más auténticas.',
'astucia': 'Una expresión extraordinaria de la naturaleza, donde el magenta intenso se funde con delicados matices rosados y blancos, creando un contraste de carácter y sofisticación. Sus patrones singulares convierten cada flor en una pequeña obra de arte, llena de movimiento, profundidad y personalidad. Su floración abundante, distribuida en elegantes varas, aporta dinamismo y presencia visual. Astucia es una pieza que atrae la mirada sin perder delicadeza; una composición natural que imprime carácter a los espacios y celebra la belleza en sus formas más inesperadas.',
'aurelia': 'Una composición de suaves tonos amarillos, luminosos en sus pétalos y cálidos en el centro, que aporta claridad, serenidad y una elegancia silenciosa a cualquier espacio. Sus flores, de textura delicada y matices envolventes, evocan la luz tenue de una mañana tranquila. De floración armoniosa y porte estilizado, Aurelia combina la gracia de sus flores con la presencia arquitectónica de sus dos varas y la firmeza de sus hojas amplias. Una pieza de arte natural, una joya de la naturaleza que ilumina el entorno sin imponerse, e invita a contemplar la belleza en sus formas más auténticas.',
'feliciana': 'Una composición de intensos tonos magenta y púrpura, moteados con delicadeza, que aporta carácter, vitalidad y una elegancia vibrante a cualquier espacio. Sus pétalos, de textura aterciopelada y trazos luminosos, evocan la riqueza de un jardín en plena floración. De floración abundante y porte estilizado, Feliciana combina la expresividad de sus flores con la presencia arquitectónica de sus varas y el verde profundo de sus hojas. Una pieza de arte natural, una joya de la naturaleza que da vida al entorno con distinción y invita a contemplar la belleza en sus formas más singulares.',
'grazia': 'Una composición de suaves tonos lila y rosado, con delicadas venas que dibujan sus pétalos y un corazón magenta que aporta profundidad, serenidad y una elegancia luminosa a cualquier espacio. Sus flores, de textura sedosa y matices envolventes, evocan la calma de un atardecer sereno. De floración armoniosa y porte estilizado, Grazia combina la gracia de sus flores con la presencia arquitectónica de sus dos varas, que se elevan en una curva elegante, y el verde intenso de sus hojas. Una pieza de arte natural, una joya de la naturaleza que armoniza el entorno sin imponerse e invita a contemplar la belleza en sus formas más delicadas.',
'ikigai': 'Una composición de blanco puro con un corazón magenta intenso, que aporta pureza, claridad y una elegancia contenida a cualquier espacio. Sus pétalos, de textura sedosa y trazos luminosos, evocan la quietud de un amanecer sereno, con un centro vibrante que concentra la mirada. De floración delicada y porte esbelto, Ikigai combina la ligereza de sus flores con la presencia arquitectónica de sus dos varas, que ascienden con gracia, y el verde profundo de sus hojas. Una pieza de arte natural, una joya de la naturaleza que aquieta el entorno sin imponerse e invita a contemplar la belleza en su expresión más esencial.',
'marciana': 'Una composición de blanco luminoso salpicado de púrpura profundo, con trazos libres y expresivos que aportan carácter, dinamismo y una elegancia singular a cualquier espacio. Sus pétalos, de textura delicada y manchas únicas en cada flor, evocan la obra de un pincel inspirado. De floración vivaz y porte estilizado, Marciana combina la originalidad de sus flores con la presencia arquitectónica de sus dos varas y el verde intenso de sus hojas. Una pieza de arte natural, una joya de la naturaleza que da personalidad al entorno sin imponerse e invita a contemplar la belleza en sus formas más singulares.',
'serena': 'El blanco puro de sus pétalos aporta calma, claridad y una elegancia silenciosa a cualquier espacio. Sus flores, de textura sedosa y presencia luminosa, evocan la quietud de un amanecer sereno. De floración delicada y porte estilizado, Serena combina la suavidad de sus flores con la presencia arquitectónica de sus dos varas, cargadas de botones por abrir, y el verde fresco de sus hojas. Una pieza de arte natural, una joya de la naturaleza que aquieta el entorno sin imponerse e invita a contemplar la belleza en su expresión más serena.',
'sixtina': 'Una composición de profundos tonos magenta y violeta, de intensidad aterciopelada, que aporta presencia, vitalidad y una elegancia dramática a cualquier espacio. Sus pétalos, de textura sedosa y color pleno, evocan la riqueza de un lienzo de maestro. De floración generosa y porte estilizado, Sixtina combina la fuerza de sus flores con la presencia arquitectónica de sus dos varas, que se elevan en una línea elegante, y el verde profundo de sus hojas. Una pieza de arte natural, una joya de la naturaleza que da carácter al entorno con distinción e invita a contemplar la belleza en su expresión más intensa.',
'vittoria': 'Una composición de delicados tonos rosa pálido y lila, con un suave degradado hacia el centro, que aporta ternura, ligereza y una elegancia luminosa a cualquier espacio. Sus pétalos, de textura sedosa y matices acuarelados, evocan la primera luz de un amanecer en calma. De floración armoniosa y porte estilizado, Vittoria combina la suavidad de sus flores con la presencia arquitectónica de sus dos varas, que se abren en una composición equilibrada, y el verde profundo de sus hojas. Una pieza de arte natural, una joya de la naturaleza que suaviza el entorno sin imponerse e invita a contemplar la belleza en sus formas más delicadas.',
}
ROWS = [
('peregrina','Peregrina','G-28','Durazno, rosa y fucsia','55 a 75 cm','rosa',1),
('astucia','Astucia','Z-70','Magenta y blanco','60 a 80 cm','magenta',None),
('aurelia','Aurelia','Q-63','Amarilla','55 a 75 cm','amarilla',None),
('feliciana','Feliciana','M-14','Magenta y fucsia','60 a 80 cm','magenta',None),
('grazia','Grazia','M-56','Lila y rosado','60 a 80 cm','rosa',None),
('ikigai','Ikigai','H-35','Blanco y magenta','65 a 85 cm','blanca',None),
('marciana','Marciana','C-77','Blanco y púrpura','60 a 80 cm','blanca',None),
('serena','Serena','H-42','Blanco','70 a 90 cm','blanca',None),
('sixtina','Sixtina','D-49','Magenta y violeta','65 a 85 cm','magenta',None),
('vittoria','Vittoria','A-21','Rosa pálido y lila','60 a 80 cm','rosa',None),
]
P = []
for slug, name, sku, color, h, tone, stock in ROWS:
    P.append(dict(slug=slug, name=name, sku=sku, color=color, h=h, tone=tone, stock=stock,
        url=f'/orquideas/{slug}/', img=f'/assets/img/orquidea-phalaenopsis-{slug}',
        og=f'/assets/img/og/orquidea-phalaenopsis-{slug}.jpg',
        alt=f'Orquídea Phalaenopsis {name} en tonos {color.lower()}, en bombona de vidrio',
        wa=wa(f'Hola, Siete Orquídeas. Me interesa {name} (Ref. {sku}). ¿Está disponible para entrega en Bogotá?')))
BYSLUG = {p['slug']: p for p in P}

# ---------------------------------------------------------------- piezas
ICON_WA = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.5-4.1A8 8 0 1 1 20 11.5z"/></svg>'
ICON_IG = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.8"/></svg>'
I_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="#232323" stroke-width="1.3" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="#232323" stroke-width="1.3" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>'
I_CARD = '<svg viewBox="0 0 24 24" fill="none" stroke="#232323" stroke-width="1.3" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="1"/><path d="M3 10h18"/></svg>'
I_CHAT = '<svg viewBox="0 0 24 24" fill="none" stroke="#232323" stroke-width="1.3" aria-hidden="true"><path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.5-4.1A8 8 0 1 1 20 11.5z"/></svg>'

NAV = [('orquideas','Orquídeas','/orquideas/'),('nosotros','Nosotros','/nosotros/'),
       ('entregas','Entregas y pagos','/entregas-y-pagos/'),('preguntas','Preguntas frecuentes','/preguntas-frecuentes/'),
       ('contacto','Contacto','/contacto/')]

ORG_ID = D + '/#negocio'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'

def crumbs_ld(items):
    return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[
        {'@type':'ListItem','position':i+1,'name':n,'item':D+u} for i,(n,u) in enumerate(items)]}

def crumbs_html(items):
    out = ['<nav class="crumbs" aria-label="Ruta de navegación"><ol>']
    for i,(n,u) in enumerate(items):
        if i: out.append('<li aria-hidden="true">/</li>')
        if i == len(items)-1: out.append(f'<li aria-current="page">{n}</li>')
        else: out.append(f'<li><a href="{u}">{n}</a></li>')
    out.append('</ol></nav>')
    return ''.join(out)

def head(title, desc, path, og_img=D+'/assets/img/og/siete-orquideas.jpg', og_w=1200, og_h=630, og_type='website', lds=(), extra='', robots='index, follow, max-image-preview:large'):
    e = html.escape
    canon = D + path
    return f'''<!doctype html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="author" content="Siete Orquídeas">
<meta name="theme-color" content="#000000">
<meta name="format-detection" content="telephone=no">
<meta property="og:locale" content="es_CO">
<meta property="og:site_name" content="Siete Orquídeas">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og_img}">
{extra}<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600&amp;display=swap">
<link rel="stylesheet" href="/assets/css/styles.css?v={CSSV}">
{''.join(ld(x) for x in lds)}
</head>
<body>
'''

def header(active):
    cur = ' aria-current="page"'
    items = ''.join('<li><a href="' + u + '"' + (cur if k == active else '') + '>' + n + '</a></li>' for k,n,u in NAV)
    return f'''<a class="skip" href="#contenido">Saltar al contenido</a>
<p class="topbar">Entrega en Bogotá en 1 día hábil · Envío $10.000 · Pedidos por WhatsApp</p>
<header class="site-header">
<div class="wrap header-row">
<a class="header-side" href="{IG}" target="_blank" rel="noopener" aria-label="Instagram de Siete Orquídeas">{ICON_IG}</a>
<a class="brand" href="/" aria-label="Siete Orquídeas, ir al inicio"><img src="/assets/img/logo-siete-orquideas.png" alt="Siete Orquídeas" width="640" height="202"></a>
<a class="header-side" href="{WA_GENERAL}" target="_blank" rel="noopener" data-wa="cabecera">{ICON_WA}<span class="label">WhatsApp</span></a>
</div>
<nav class="nav wrap" aria-label="Navegación principal"><ul>{items}</ul></nav>
</header>
<main id="contenido">
'''

def footer():
    return f'''</main>
<footer class="site-footer">
<div class="wrap">
<div class="footer-top">
<a href="/" aria-label="Siete Orquídeas, ir al inicio"><img src="/assets/img/logo-siete-orquideas-negro.png" alt="Siete Orquídeas" width="640" height="202" loading="lazy"></a>
<p class="eyebrow" style="color:#8C8C8C">Habita con arte natural</p>
</div>
<div class="footer-cols">
<nav aria-label="Tienda"><p class="eyebrow">Tienda</p>
<a href="/orquideas/">Todas las orquídeas</a><a href="/orquideas/?tono=blanca">Orquídeas blancas</a><a href="/orquideas/?tono=rosa">Rosas y lilas</a><a href="/orquideas/?tono=magenta">Magentas y violetas</a><a href="/orquideas/?tono=amarilla">Amarillas</a></nav>
<nav aria-label="Información"><p class="eyebrow">Información</p>
<a href="/nosotros/">Nosotros</a><a href="/entregas-y-pagos/">Entregas y pagos</a><a href="/preguntas-frecuentes/">Preguntas frecuentes</a><a href="/contacto/">Contacto</a></nav>
<div><p class="eyebrow">Contacto</p>
<a href="{WA_GENERAL}" target="_blank" rel="noopener" data-wa="pie">WhatsApp {TEL_TXT}</a>
<a href="mailto:{EMAIL}">{EMAIL}</a>
<a href="{IG}" target="_blank" rel="noopener">Instagram @sieteorquideas</a>
<address>Calle 118 #11C–16<br>Santa Bárbara, Bogotá, Colombia</address></div>
</div>
<div class="footer-bottom"><p>Pagos: transferencia Bancolombia · Bre-B · Nequi · Daviplata</p><p>© 2026 Siete Orquídeas · Bogotá, Colombia</p></div>
</div>
</footer>
<a class="wa-float" href="{WA_GENERAL}" target="_blank" rel="noopener" aria-label="Escribir a Siete Orquídeas por WhatsApp" data-wa="flotante">{ICON_WA}</a>
<script src="/assets/js/main.js?v={CSSV}" defer></script>
</body>
</html>
'''

def card(p, lazy=True, tone_attr=False):
    t = f' data-tono="{p["tone"]}"' if tone_attr else ''
    ld_ = ' loading="lazy"' if lazy else ''
    return f'''<article class="card"{t}>
<a class="card-media" href="{p["url"]}" aria-label="Ver {p["name"]}"><img class="photo" src="{p["img"]}.webp" srcset="{p["img"]}-485.webp 485w, {p["img"]}.webp 970w" sizes="(max-width:600px) 50vw, 300px" alt="{p["alt"]}" width="970" height="1280"{ld_} decoding="async"></a>
<div class="card-body"><h3 class="card-title"><a href="{p["url"]}">{p["name"]}</a></h3><p class="card-color">{p["color"]}</p><p class="card-price">$110.000 <span>· Ref. {p["sku"]}</span></p></div>
<a class="btn" href="{p["wa"]}" target="_blank" rel="noopener" data-wa="tarjeta" data-producto="{p["name"]}" data-ref="{p["sku"]}" aria-label="Elegir {p["name"]} por WhatsApp">{ICON_WA}Elegir esta orquídea</a>
</article>'''

def write(path, content):
    fp = os.path.join(OUT, path.lstrip('/'), 'index.html') if path.endswith('/') else os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, 'w', encoding='utf-8') as f:
        f.write(content)

FLORIST = {'@context':'https://schema.org','@type':'Florist','@id':ORG_ID,'name':'Siete Orquídeas','url':D+'/',
    'logo':D+'/assets/img/logo-siete-orquideas.png','image':D+'/assets/img/og/orquidea-phalaenopsis-peregrina.jpg',
    'description':'Orquídeas Phalaenopsis seleccionadas una a una, con entrega en Bogotá en un día hábil.',
    'slogan':'Habita con arte natural','telephone':TEL_TXT,'email':EMAIL,
    'address':{'@type':'PostalAddress','streetAddress':'Calle 118 #11C-16, Santa Bárbara','addressLocality':'Bogotá','addressRegion':'Bogotá D.C.','addressCountry':'CO'},
    'areaServed':{'@type':'City','name':'Bogotá'},'priceRange':'$110.000 - $140.000','currenciesAccepted':'COP',
    'paymentAccepted':'Transferencia Bancolombia, Bre-B, Nequi, Daviplata','sameAs':[IG]}
WEBSITE = {'@context':'https://schema.org','@type':'WebSite','@id':D+'/#web','name':'Siete Orquídeas','url':D+'/','inLanguage':'es-CO','publisher':{'@id':ORG_ID}}

FAQ = [
('pedidos','Pedidos',[
('¿Cómo puedo realizar un pedido?','Consulta el catálogo y pulsa “Elegir esta orquídea” en la que te guste. Se abrirá WhatsApp con el nombre y la referencia ya escritos; allí te acompañamos para confirmar disponibilidad, dirección y pago.'),
('¿Puedo elegir el color de mi orquídea?','Sí. Puedes seleccionar el color de tu preferencia entre las opciones disponibles al momento de realizar el pedido.'),
('¿Qué sucede si no está disponible el color que elegí?','Cada orquídea es seleccionada cuidadosamente y la disponibilidad puede variar. Si no es posible entregar el ejemplar solicitado, nos pondremos en contacto contigo para que elijas otro color antes de continuar con el pedido.'),
('¿Las orquídeas del catálogo son exactamente las que recibiré?','Las fotografías son una referencia de los ejemplares ofrecidos. Al tratarse de plantas naturales, cada orquídea es única y puede presentar variaciones propias de su floración y desarrollo.')]),
('precios','Precios y presentación',[
('¿Cuánto cuesta una orquídea?','Cada orquídea Phalaenopsis cuesta $110.000 en maceta plástica transparente de cultivo. Con bombona de vidrio el total es $140.000. El envío en Bogotá cuesta $10.000 adicionales.'),
('¿Qué es la bombona de vidrio?','Es un recipiente de vidrio a la medida de la maceta de cultivo, que realza la presentación de la orquídea. Es opcional y cuesta $30.000.')]),
('entregas','Entregas',[
('¿En qué zonas realizan entregas?','Realizamos entregas en Bogotá, entre la calle 6 y la calle 193, y entre la carrera 0 y la Avenida Boyacá. Si tienes dudas sobre tu dirección, escríbenos por WhatsApp antes de pedir.'),
('¿Cuánto tiempo tarda la entrega?','El tiempo estimado de entrega es de un (1) día hábil, sujeto a la disponibilidad del ejemplar seleccionado y a la confirmación del pedido.'),
('¿Cuánto cuesta el envío?','El envío dentro de la zona de cobertura en Bogotá cuesta $10.000.')]),
('pagos','Pagos',[
('¿Qué medios de pago aceptan?','Puedes pagar mediante transferencia a Bancolombia, Bre-B, Nequi o Daviplata. Compartimos los datos por WhatsApp al confirmar tu pedido.')]),
('cuidados','Cuidados',[
('¿Cómo cuido mi orquídea Phalaenopsis?','Ubícala con luz abundante pero indirecta, lejos del sol directo y de corrientes de aire. Riégala cuando las raíces se vean plateadas y el sustrato seco, por lo general cada 7 a 10 días, y no dejes agua acumulada en el fondo de la bombona.')]),
]

def acc(items, open_first=False, heading='h3'):
    out = ['<div class="acc">']
    for i,(q,a) in enumerate(items):
        op = ' open' if (open_first and i == 0) else ''
        out.append(f'<details{op}><summary><{heading}>{q}</{heading}></summary><p class="answer">{a}</p></details>')
    out.append('</div>')
    return ''.join(out)

# ---------------------------------------------------------------- INICIO
def page_home():
    t = 'Orquídeas Phalaenopsis en Bogotá | Siete Orquídeas'
    d = 'Orquídeas Phalaenopsis seleccionadas una a una. Desde $110.000, bombona de vidrio opcional y entrega en Bogotá en 1 día hábil. Pide por WhatsApp.'
    pre = '<link rel="preload" as="image" href="/assets/img/orquidea-phalaenopsis-en-sala-con-gato.webp" imagesrcset="/assets/img/orquidea-phalaenopsis-en-sala-con-gato-720.webp 720w, /assets/img/orquidea-phalaenopsis-en-sala-con-gato.webp 1200w" imagesizes="(max-width:900px) 100vw, 520px" fetchpriority="high">\n'
    cards = ''.join(card(p) for p in P)
    faqs = acc([FAQ[1][2][0], FAQ[2][2][0], FAQ[2][2][1], FAQ[0][2][0]], open_first=True)
    body = f'''<section class="wrap split hero" aria-labelledby="titulo">
<div class="col stack">
<p class="eyebrow eyebrow--dark">Habita con arte natural</p>
<h1 id="titulo" class="h1">Orquídeas Phalaenopsis seleccionadas una a una, entregadas en Bogotá en un día hábil</h1>
<p class="lead">En Siete Orquídeas celebramos la belleza natural a través del arte vivo de las orquídeas. Una selección excepcional que eleva los espacios y revela la elegancia de la naturaleza.</p>
<div class="actions"><a class="btn" href="/orquideas/">Ver la colección</a><a class="link" href="{WA_GENERAL}" target="_blank" rel="noopener" data-wa="inicio-hero">Asesoría por WhatsApp</a></div>
<p class="small">Desde $110.000 · Bombona de vidrio opcional · Envío $10.000</p>
</div>
<figure class="media" style="background:none"><a href="/orquideas/" aria-label="Ver la colección de orquídeas" style="display:block;background:#F4F4F4"><img class="photo" src="/assets/img/orquidea-phalaenopsis-en-sala-con-gato.webp" srcset="/assets/img/orquidea-phalaenopsis-en-sala-con-gato-720.webp 720w, /assets/img/orquidea-phalaenopsis-en-sala-con-gato.webp 1200w" sizes="(max-width:900px) 100vw, 520px" alt="Orquídea Phalaenopsis de flores durazno con centro magenta en bombona de vidrio, sobre la mesa de una sala, junto a un gato de pelo largo" width="1200" height="1600" fetchpriority="high"></a></figure>
</section>
<section class="alt" aria-label="Por qué comprar en Siete Orquídeas"><ul class="trust">
<li>{I_CLOCK}<div><strong>Entrega en 1 día hábil</strong><span>Una vez confirmado tu pedido.</span></div></li>
<li>{I_PIN}<div><strong>Cobertura en Bogotá</strong><span>De la calle 6 a la 193, de la carrera 0 a la Av. Boyacá.</span></div></li>
<li>{I_CARD}<div><strong>Pagos locales</strong><span>Bancolombia, Bre-B, Nequi o Daviplata.</span></div></li>
<li>{I_CHAT}<div><strong>Atención personal</strong><span>Te acompañamos por WhatsApp.</span></div></li>
</ul></section>
<section class="wrap section" aria-labelledby="coleccion">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;margin-bottom:40px">
<div class="stack-s"><p class="eyebrow">La colección</p><h2 id="coleccion" class="h2">Orquídea Phalaenopsis: una obra de arte natural</h2></div>
<a class="link" href="/orquideas/">Ver toda la colección</a></div>
<div class="products">{cards}</div>
</section>
<section class="dark" aria-label="Cómo nace Siete Orquídeas"><blockquote class="quote"><p>“Ante la infinita gracia de contemplar una orquídea, no hay más remedio que compartir la dicha.”</p><footer>Así nace Siete Orquídeas</footer></blockquote></section>
<section class="wrap section split dif" aria-labelledby="proceso">
<div class="media"><img class="photo" src="/assets/img/orquideas-phalaenopsis-bombona-de-vidrio.webp" srcset="/assets/img/orquideas-phalaenopsis-bombona-de-vidrio-720.webp 720w, /assets/img/orquideas-phalaenopsis-bombona-de-vidrio.webp 1200w" sizes="(max-width:883px) 100vw, 520px" alt="Dos orquídeas Phalaenopsis durazno en bombona de vidrio, con la bolsa de Siete Orquídeas y una flor de Cymbidium sobre mármol" width="1200" height="1600" loading="lazy" decoding="async"></div>
<div class="col stack">
<p class="eyebrow">Nuestro diferencial<span class="solo-movil">:</span></p>
<h2 id="proceso" class="h2">Cada orquídea es una joya única de la naturaleza</h2>
<p class="p">Cuidamos el proceso completo: empieza con una exigente selección botánica, pasa por su presentación y termina en el espacio donde va a habitar.</p>
<ol class="steps">
<li><span class="n">01</span><div><p class="h3" style="margin:0 0 4px">Selección botánica</p><p class="p" style="font-size:14px">Elegimos cada ejemplar por su floración, sus varas y la salud de sus hojas.</p></div></li>
<li><span class="n">02</span><div><p class="h3" style="margin:0 0 4px">Presentación</p><p class="p" style="font-size:14px">En maceta transparente de cultivo, con bombona de vidrio opcional (+$30.000).</p></div></li>
<li><span class="n">03</span><div><p class="h3" style="margin:0 0 4px">Su nuevo espacio</p><p class="p" style="font-size:14px">La llevamos a tu casa u oficina en Bogotá, en un día hábil.</p></div></li>
</ol>
<a class="banner solo-movil" href="/orquideas/">Escoge tu orquídea</a>
<div class="varas"><img class="photo" src="/assets/img/varas-de-cymbidium-proximamente.webp" srcset="/assets/img/varas-de-cymbidium-proximamente-720.webp 720w, /assets/img/varas-de-cymbidium-proximamente.webp 1200w" sizes="(max-width:883px) 100vw, 320px" alt="Varas de Cymbidium, próximamente: flor verde con labelo blanco moteado en púrpura, Siete Orquídeas" width="1200" height="1600" loading="lazy" decoding="async">
<a class="link" href="/nosotros/">Conocer Siete Orquídeas</a></div>
</div>
</section>
<section class="alt" aria-labelledby="como-pedir"><div class="wrap section stack" style="gap:48px">
<div class="stack-s" style="max-width:720px"><p class="eyebrow">Cómo pedir</p><h2 id="como-pedir" class="h2">Tu orquídea en tres pasos, sin registros ni carrito</h2></div>
<ol class="cards3">
<li><span class="big-n">1</span><h3 class="h3">Elige tu orquídea</h3><p class="p">Explora la colección y pulsa “Elegir esta orquídea”. Puedes sumar la bombona de vidrio.</p></li>
<li><span class="big-n">2</span><h3 class="h3">Confirma por WhatsApp</h3><p class="p">Se abre WhatsApp con el nombre y la referencia ya escritos. Confirmamos disponibilidad y dirección.</p></li>
<li><span class="big-n">3</span><h3 class="h3">Paga y recíbela</h3><p class="p">Pagas por transferencia, Bre-B, Nequi o Daviplata y la recibes en un día hábil.</p></li>
</ol></div></section>
<section class="wrap section stack" style="gap:48px" aria-labelledby="pilares">
<div class="stack-s" style="max-width:760px"><p class="eyebrow">Nuestro propósito</p><h2 id="pilares" class="h2">Exaltar a la orquídea, la joya de la naturaleza, en su máximo esplendor</h2></div>
<div class="grid-auto" style="gap:40px">
<div class="pillar"><h3 class="h3">La orquídea como obra de arte natural</h3><p class="p">Una joya viva que merece una selección y un cuidado especiales.</p></div>
<div class="pillar"><h3 class="h3">El arte de habitar los espacios</h3><p class="p">La relación entre las orquídeas, el diseño interior y la armonía del entorno.</p></div>
<div class="pillar"><h3 class="h3">La contemplación como filosofía</h3><p class="p">No nos limitamos a vender flores: invitamos a apreciar la belleza de la naturaleza.</p></div>
</div></section>
<section style="border-top:1px solid #E8E8E8" aria-labelledby="faq-inicio"><div class="wrap-s section stack" style="gap:32px">
<div class="stack-s"><p class="eyebrow">Preguntas frecuentes</p><h2 id="faq-inicio" class="h2">Lo que más nos preguntan</h2></div>
{faqs}
<a class="link" href="/preguntas-frecuentes/" style="align-self:flex-start">Ver todas las preguntas</a>
</div></section>
<section class="alt" aria-labelledby="cta-final"><div class="wrap-s section" style="text-align:center;display:flex;flex-direction:column;gap:24px;align-items:center">
<h2 id="cta-final" class="h2">¿Buscas una orquídea para regalar o para tu espacio? Te ayudamos a elegirla.</h2>
<p class="p">Cuéntanos el lugar, la ocasión o los colores que te gustan y te proponemos la pieza indicada.</p>
<a class="btn" href="{WA_GENERAL}" target="_blank" rel="noopener" data-wa="inicio-final">{ICON_WA}Escribir por WhatsApp</a>
</div></section>
'''
    write('/', head(t, d, '/', lds=[FLORIST, WEBSITE], extra=pre) + header('') + body + footer())

# ---------------------------------------------------------------- COLECCIÓN
def page_coleccion():
    t = 'Comprar orquídeas Phalaenopsis en Bogotá | Siete Orquídeas'
    d = 'Orquídeas Phalaenopsis blancas, rosas, magentas y amarillas de 55 a 90 cm. $110.000 cada una. Entrega a domicilio en Bogotá en 1 día hábil.'
    cr = [('Inicio','/'),('Orquídeas','/orquideas/')]
    itemlist = {'@context':'https://schema.org','@type':'ItemList','name':'Orquídeas Phalaenopsis de Siete Orquídeas','numberOfItems':len(P),
        'itemListElement':[{'@type':'ListItem','position':i+1,'url':D+p['url'],'name':'Orquídea Phalaenopsis '+p['name']} for i,p in enumerate(P)]}
    tones = [('todas','Todas',len(P)),('blanca','Blancas',0),('rosa','Rosas y lilas',0),('magenta','Magentas',0),('amarilla','Amarillas',0)]
    tones = [(k,l,len(P) if k=='todas' else sum(1 for p in P if p['tone']==k)) for k,l,_ in tones]
    chips = ''.join(f'<button type="button" class="chip" data-tono-btn="{k}" aria-pressed="{"true" if k=="todas" else "false"}">{l if k=="todas" else f"{l} ({n})"}</button>' for k,l,n in tones)
    cards = ''.join(card(p, lazy=(i>3), tone_attr=True) for i,p in enumerate(P))
    body = f'''<div class="wrap stack" style="gap:40px;padding-top:32px;padding-bottom:104px">
{crumbs_html(cr)}
<header class="stack" style="max-width:820px"><h1 class="h1" style="font-size:clamp(34px,4vw,52px)">Orquídeas Phalaenopsis</h1>
<p class="lead" style="max-width:none">Orquídeas Phalaenopsis seleccionadas una a una, de 55 a 90 cm de altura. Cada una cuesta $110.000 en maceta transparente de cultivo y puede ir en bombona de vidrio por $30.000 adicionales. Entregamos en Bogotá en un día hábil.</p></header>
<div class="toolbar"><div class="chips" role="group" aria-label="Filtrar por color">{chips}</div><p id="conteo" role="status" class="small" style="font-size:13px"></p></div>
<div class="products" style="gap:56px 24px">{cards}</div>
<section class="alt" aria-labelledby="precio" style="padding:40px;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:32px">
<h2 id="precio" class="h3">Precio y presentación</h2>
<div><p style="margin:0;font-size:24px">$110.000</p><p class="p" style="font-size:14px">Orquídea en maceta plástica transparente de cultivo.</p></div>
<div><p style="margin:0;font-size:24px">+ $30.000</p><p class="p" style="font-size:14px">Bombona de vidrio a la medida de la maceta (opcional).</p></div>
<div><p style="margin:0;font-size:24px">$10.000</p><p class="p" style="font-size:14px">Envío en Bogotá, dentro de la zona de cobertura.</p></div>
</section>
<section class="stack" style="gap:28px;padding-top:24px" aria-labelledby="elegir-color">
<div class="stack-s" style="max-width:760px"><p class="eyebrow">Guía</p><h2 id="elegir-color" class="h2">Cómo elegir el color de tu orquídea</h2></div>
<div class="grid-auto">
<div class="pillar" style="padding-top:20px;gap:10px"><h3 class="h3">Blancas</h3><p class="p">Calma y claridad para espacios sobrios. <a href="/orquideas/serena/">Serena</a> es blanco puro; <a href="/orquideas/ikigai/">Ikigai</a> y <a href="/orquideas/marciana/">Marciana</a> suman un corazón magenta o trazos púrpura.</p></div>
<div class="pillar" style="padding-top:20px;gap:10px"><h3 class="h3">Rosas y lilas</h3><p class="p">Calidez y ternura. <a href="/orquideas/peregrina/">Peregrina</a> en durazno y fucsia, <a href="/orquideas/grazia/">Grazia</a> en lila con venas y <a href="/orquideas/vittoria/">Vittoria</a> en rosa pálido acuarelado.</p></div>
<div class="pillar" style="padding-top:20px;gap:10px"><h3 class="h3">Magentas y violetas</h3><p class="p">Presencia y carácter. <a href="/orquideas/sixtina/">Sixtina</a> en color pleno, <a href="/orquideas/feliciana/">Feliciana</a> moteada y <a href="/orquideas/astucia/">Astucia</a> con contrastes magenta y blanco.</p></div>
<div class="pillar" style="padding-top:20px;gap:10px"><h3 class="h3">Amarillas</h3><p class="p">Luz para el ambiente. <a href="/orquideas/aurelia/">Aurelia</a>, en amarillo suave con centro cálido, ilumina sin imponerse.</p></div>
</div>
<p class="small" style="max-width:760px">Las fotografías son una referencia: cada orquídea es única y puede variar en su floración. Si el ejemplar elegido no está disponible, te proponemos otro antes de confirmar el pedido.</p>
</section>
</div>
'''
    write('/orquideas/', head(t, d, '/orquideas/', og_img=D+'/assets/img/og/orquidea-phalaenopsis-peregrina.jpg', og_w=970, og_h=1280, lds=[itemlist, crumbs_ld(cr)]) + header('orquideas') + body + footer())

# ---------------------------------------------------------------- FICHA
def page_producto(p):
    n = p['name']
    t = f'{n} · Orquídea Phalaenopsis | Siete Orquídeas'
    d = f'Orquídea Phalaenopsis en tonos {p["color"].lower()}, de {p["h"]}. $110.000, con bombona de vidrio $140.000. Entrega en Bogotá en 1 día hábil.'
    cr = [('Inicio','/'),('Orquídeas','/orquideas/'),(n,p['url'])]
    avail = 'https://schema.org/InStock' if p['stock'] == 1 else 'https://schema.org/LimitedAvailability'
    ship = {'@type':'OfferShippingDetails','shippingRate':{'@type':'MonetaryAmount','value':10000,'currency':'COP'},
        'shippingDestination':{'@type':'DefinedRegion','addressCountry':'CO','addressRegion':'Bogotá D.C.'},
        'deliveryTime':{'@type':'ShippingDeliveryTime','handlingTime':{'@type':'QuantitativeValue','minValue':0,'maxValue':1,'unitCode':'DAY'},
                        'transitTime':{'@type':'QuantitativeValue','minValue':0,'maxValue':1,'unitCode':'DAY'}}}
    prod = {'@context':'https://schema.org','@type':'Product','@id':D+p['url']+'#producto','name':'Orquídea Phalaenopsis '+n,'sku':p['sku'],
        'image':[D+p['og'], D+p['img']+'.webp'],'description':DESC[p['slug']],'color':p['color'],'category':'Orquídeas > Phalaenopsis',
        'brand':{'@type':'Brand','name':'Siete Orquídeas'},
        'additionalProperty':[{'@type':'PropertyValue','name':'Especie','value':'Phalaenopsis'},{'@type':'PropertyValue','name':'Altura aproximada','value':p['h']},
                              {'@type':'PropertyValue','name':'Presentación','value':'Maceta plástica transparente de cultivo; bombona de vidrio opcional'}],
        'offers':{'@type':'Offer','url':D+p['url'],'price':'110000','priceCurrency':'COP','availability':avail,'itemCondition':'https://schema.org/NewCondition',
                  'seller':{'@id':ORG_ID},'shippingDetails':ship}}
    extra = ('<meta property="product:price:amount" content="110000">\n<meta property="product:price:currency" content="COP">\n'
             f'<link rel="preload" as="image" href="{p["img"]}.webp" fetchpriority="high">\n')
    w_sin = wa(f'Hola, Siete Orquídeas. Me interesa {n} (Ref. {p["sku"]}), sin bombona. ¿Está disponible para entrega en Bogotá?')
    w_con = wa(f'Hola, Siete Orquídeas. Me interesa {n} (Ref. {p["sku"]}), con bombona de vidrio. ¿Está disponible para entrega en Bogotá?')
    stock = '<p class="stock">Disponibilidad confirmada por WhatsApp</p>'
    others = [x for x in P if x['slug'] != p['slug']]
    rel = ([x for x in others if x['tone'] == p['tone']] + [x for x in others if x['tone'] != p['tone']])[:4]
    rel_html = ''.join(card(x) for x in rel)
    e = html.escape
    body = f'''<div class="wrap stack" style="gap:40px;padding-top:32px;padding-bottom:104px">
{crumbs_html(cr)}
<article class="product">
<figure class="gallery"><div style="background:#F4F4F4"><img class="photo" src="{p["img"]}.webp" srcset="{p["img"]}-485.webp 485w, {p["img"]}.webp 970w" sizes="(max-width:900px) 100vw, 600px" alt="{p["alt"]}" width="970" height="1280" fetchpriority="high"></div>
<figcaption>Fotografía de referencia, con bombona de vidrio. Cada orquídea es única y su floración puede variar.</figcaption></figure>
<div class="info">
<div class="stack-s"><p class="eyebrow" style="letter-spacing:.24em">Orquídea Phalaenopsis · Ref. {p["sku"]}</p>
<h1 class="product-name">{n}</h1>
<p class="p" style="font-size:16px">{p["color"]} · {p["h"]} de altura</p></div>
<div class="stack-s" style="gap:8px"><p class="price" id="precio" aria-live="polite">$110.000</p><p class="small" style="font-size:13px">Precio en pesos colombianos. Envío en Bogotá: $10.000.</p>{stock}</div>
<form id="presentacion" onsubmit="return false">
<fieldset class="options"><legend>Presentación</legend>
<label class="option"><input type="radio" name="presentacion" value="sin bombona" checked data-precio="$110.000" data-wa="{e(w_sin)}"><span><span class="t">Maceta transparente de cultivo</span><span class="s">Incluida con la orquídea</span></span><span class="v">$110.000</span></label>
<label class="option"><input type="radio" name="presentacion" value="con bombona de vidrio" data-precio="$140.000" data-wa="{e(w_con)}"><span><span class="t">Con bombona de vidrio</span><span class="s">A la medida de la maceta de cultivo</span></span><span class="v">+ $30.000</span></label>
</fieldset></form>
<div class="stack-s"><a id="cta-whatsapp" class="btn btn--block" href="{e(w_sin)}" target="_blank" rel="noopener" data-wa="ficha" data-producto="{n}" data-ref="{p["sku"]}" data-variante="sin bombona">{ICON_WA}Elegir esta orquídea</a>
<p class="small" style="font-size:13px">Se abre WhatsApp con tu elección escrita. Allí confirmamos disponibilidad, dirección de entrega y pago. No necesitas crear una cuenta.</p></div>
<ul class="facts">
<li>{I_CLOCK}<span><b>Entrega en 1 día hábil</b> en Bogotá, una vez confirmado el pedido.</span></li>
<li>{I_PIN}<span>Cobertura de la calle 6 a la 193 y de la carrera 0 a la Av. Boyacá. <a href="/entregas-y-pagos/">Ver zona</a></span></li>
<li>{I_CARD}<span>Pago por transferencia Bancolombia, Bre-B, Nequi o Daviplata.</span></li>
</ul>
<div class="acc acc--caps">
<details open><summary><h2>Descripción</h2></summary><p class="answer">{DESC[p["slug"]]}</p></details>
<details><summary><h2>Ficha técnica</h2></summary><table class="spec"><tbody>
<tr><th scope="row">Especie</th><td>Phalaenopsis</td></tr><tr><th scope="row">Color de la flor</th><td>{p["color"]}</td></tr>
<tr><th scope="row">Altura aproximada</th><td>{p["h"]}</td></tr><tr><th scope="row">Presentación</th><td>Maceta plástica transparente de cultivo</td></tr>
<tr><th scope="row">Opcional</th><td>Bombona de vidrio (+$30.000)</td></tr><tr><th scope="row">Referencia</th><td>{p["sku"]}</td></tr>
<tr><th scope="row">Precio</th><td>$110.000 COP</td></tr></tbody></table></details>
<details><summary><h2>Cuidados</h2></summary><div class="answer"><p style="margin:0 0 10px"><b style="font-weight:600">Luz:</b> abundante pero indirecta, cerca de una ventana sin sol directo.</p><p style="margin:0 0 10px"><b style="font-weight:600">Riego:</b> cuando las raíces se vean plateadas y el sustrato seco, por lo general cada 7 a 10 días. Deja escurrir y no dejes agua acumulada en el fondo de la bombona.</p><p style="margin:0"><b style="font-weight:600">Ambiente:</b> lejos de corrientes de aire, calefactores y frutas maduras.</p></div></details>
<details><summary><h2>Entrega y pago</h2></summary><div class="answer"><p style="margin:0 0 10px">Entrega en Bogotá en un (1) día hábil, sujeta a la disponibilidad del ejemplar y a la confirmación del pedido. Envío: $10.000.</p><p style="margin:0 0 10px">Cobertura: de la calle 6 a la calle 193, y de la carrera 0 a la Avenida Boyacá.</p><p style="margin:0">Pago por transferencia Bancolombia, Bre-B, Nequi o Daviplata, una vez confirmado el pedido por WhatsApp.</p></div></details>
</div>
</div>
</article>
<section class="stack" style="gap:32px;padding-top:48px;border-top:1px solid #E8E8E8" aria-labelledby="relacionadas">
<h2 id="relacionadas" class="h2" style="font-size:clamp(24px,2.6vw,32px)">También te puede gustar</h2>
<div class="products">{rel_html}</div></section>
</div>
'''
    write(p['url'], head(t, d, p['url'], og_img=D+p['og'], og_w=970, og_h=1280, og_type='product', lds=[prod, crumbs_ld(cr)], extra=extra) + header('orquideas') + body + footer())

# ---------------------------------------------------------------- NOSOTROS
def page_nosotros():
    t = 'Nosotros: el arte de la orquídea | Siete Orquídeas'
    d = 'Siete Orquídeas exalta a la orquídea como obra de arte natural: selección botánica, presentación cuidada y entrega en Bogotá.'
    cr = [('Inicio','/'),('Nosotros','/nosotros/')]
    about = {'@context':'https://schema.org','@type':'AboutPage','name':'Nosotros','url':D+'/nosotros/','about':{'@id':ORG_ID},'inLanguage':'es-CO'}
    body = f'''<div class="wrap" style="padding-top:32px">{crumbs_html(cr)}</div>
<section class="wrap split" style="padding-top:48px;padding-bottom:96px">
<div class="col stack"><p class="eyebrow eyebrow--dark">Nosotros</p>
<h1 class="h1" style="font-size:clamp(34px,4.2vw,54px)">Exaltar a la orquídea, la joya de la naturaleza, en su máximo esplendor</h1>
<p class="lead">Siete Orquídeas es una casa bogotana dedicada a la orquídea Phalaenopsis como obra de arte natural. Seleccionamos cada ejemplar, lo presentamos con cuidado y lo llevamos al espacio donde va a habitar.</p></div>
<div class="media"><img class="photo" src="/assets/img/orquidea-phalaenopsis-serena.webp" alt="Orquídea Phalaenopsis blanca Serena en bombona de vidrio sobre mármol" width="970" height="1280" fetchpriority="high"></div>
</section>
<section class="dark" aria-labelledby="como-nace"><div class="quote"><h2 id="como-nace" class="eyebrow">Cómo nace</h2><p>“Ante la infinita gracia de contemplar una orquídea, no hay más remedio que compartir la dicha.”</p></div></section>
<section class="alt" aria-labelledby="pilares"><div class="wrap section stack" style="gap:48px">
<div class="stack-s"><p class="eyebrow">Filosofía</p><h2 id="pilares" class="h2">Tres pilares</h2></div>
<div class="cards3">
<div class="box" style="padding:36px"><span class="big-n">I</span><h3 class="h3">La orquídea como obra de arte natural</h3><p class="p">Una joya viva que merece una selección y un cuidado especiales.</p></div>
<div class="box" style="padding:36px"><span class="big-n">II</span><h3 class="h3">El arte de habitar los espacios</h3><p class="p">La relación entre las orquídeas, el diseño interior y la armonía del entorno.</p></div>
<div class="box" style="padding:36px"><span class="big-n">III</span><h3 class="h3">La contemplación como filosofía</h3><p class="p">Siete Orquídeas no se limita a vender flores: invita a apreciar la belleza de la naturaleza.</p></div>
</div></div></section>
<section class="wrap section split" aria-labelledby="proceso">
<div class="col stack"><p class="eyebrow">El proceso</p><h2 id="proceso" class="h2">Cada orquídea es una joya única de la naturaleza</h2>
<p class="p" style="font-size:16px">En Siete Orquídeas cuidamos el proceso, que empieza con la exigente selección botánica, pasa por su presentación y llega hasta el espacio donde va a habitar.</p>
<ol class="steps">
<li><span class="n">01</span><div><h3 class="h3" style="margin-bottom:6px">Selección botánica</h3><p class="p">Elegimos cada ejemplar por su floración, sus varas y la salud de sus hojas.</p></div></li>
<li><span class="n">02</span><div><h3 class="h3" style="margin-bottom:6px">Presentación</h3><p class="p">Maceta transparente de cultivo, bombona de vidrio opcional y la bolsa de la casa.</p></div></li>
<li><span class="n">03</span><div><h3 class="h3" style="margin-bottom:6px">Entrega</h3><p class="p">En Bogotá, en un día hábil, hasta el espacio donde va a habitar.</p></div></li>
</ol></div>
<div class="media"><img class="photo" src="/assets/img/orquidea-phalaenopsis-ikigai.webp" alt="Orquídea Phalaenopsis Ikigai blanca con centro magenta en bombona de vidrio" width="970" height="1280" loading="lazy" decoding="async"></div>
</section>
<section style="border-top:1px solid #E8E8E8" aria-labelledby="cta"><div class="wrap-s section" style="text-align:center;display:flex;flex-direction:column;gap:24px;align-items:center">
<h2 id="cta" class="h2">Encuentra la orquídea para tu espacio</h2>
<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:center"><a class="btn" href="/orquideas/">Ver la colección</a><a class="btn btn--ghost" href="{WA_GENERAL}" target="_blank" rel="noopener" data-wa="nosotros">Asesoría por WhatsApp</a></div>
</div></section>
'''
    write('/nosotros/', head(t, d, '/nosotros/', lds=[about, crumbs_ld(cr)]) + header('nosotros') + body + footer())

# ---------------------------------------------------------------- ENTREGAS
def page_entregas():
    t = 'Entregas de orquídeas en Bogotá y pagos | Siete Orquídeas'
    d = 'Entregamos en Bogotá de la calle 6 a la 193 y de la carrera 0 a la Av. Boyacá en 1 día hábil. Envío $10.000. Pago por Bancolombia, Bre-B, Nequi o Daviplata.'
    cr = [('Inicio','/'),('Entregas y pagos','/entregas-y-pagos/')]
    body = f'''<div class="wrap stack" style="gap:72px;padding-top:32px;padding-bottom:104px">
<div class="stack" style="gap:32px">{crumbs_html(cr)}
<header class="stack" style="max-width:820px"><h1 class="h1" style="font-size:clamp(34px,4vw,52px)">Entregas y pagos</h1>
<p class="lead" style="max-width:none">Entregamos orquídeas en Bogotá en un (1) día hábil, entre la calle 6 y la calle 193 y entre la carrera 0 y la Avenida Boyacá. El envío cuesta $10.000. Pagas por transferencia Bancolombia, Bre-B, Nequi o Daviplata una vez confirmamos tu pedido por WhatsApp.</p></header>
<dl class="kpis"><div><dt>Tiempo de entrega</dt><dd>1 día hábil</dd></div><div><dt>Costo de envío</dt><dd>$10.000</dd></div><div><dt>Ciudad</dt><dd>Bogotá</dd></div><div><dt>Pedido</dt><dd>Por WhatsApp</dd></div></dl>
</div>
<section class="split" aria-labelledby="cobertura">
<div class="col stack"><p class="eyebrow">Cobertura</p><h2 id="cobertura" class="h2">¿Llegamos a tu dirección?</h2>
<ul class="p" style="padding-left:18px;margin:0;font-size:16px"><li>Al norte, hasta la <b style="font-weight:600">calle 193</b>.</li><li>Al sur, desde la <b style="font-weight:600">calle 6</b>.</li><li>Al oriente, desde la <b style="font-weight:600">carrera 0</b>.</li><li>Al occidente, hasta la <b style="font-weight:600">Avenida Boyacá</b>.</li></ul>
<p class="p">¿Estás en el límite o fuera de la zona? Escríbenos antes de pedir y lo revisamos contigo.</p>
<a class="btn" style="align-self:flex-start" href="{WA_ZONA}" target="_blank" rel="noopener" data-wa="cobertura">{ICON_WA}Confirmar mi dirección</a></div>
<figure class="col" style="flex:1 1 420px"><div class="zone" role="img" aria-label="Esquema de la zona de cobertura en Bogotá: de la calle 6 a la calle 193 y de la Avenida Boyacá a la carrera 0">
<div class="area">Zona de<br>entrega</div>
<p class="lbl" style="top:4%;left:0;right:0;text-align:center;font-size:12px">Calle 193 · Norte</p>
<p class="lbl" style="bottom:4%;left:0;right:0;text-align:center;font-size:12px">Calle 6 · Sur</p>
<p class="lbl" style="left:2%;top:48%;width:15%">Av. Boyacá<br>Occidente</p>
<p class="lbl" style="right:1%;top:48%;width:12%;text-align:right">Cra. 0<br>Oriente</p></div>
<figcaption style="text-transform:none;letter-spacing:0;font-size:13px">Esquema de referencia, no es un mapa a escala.</figcaption></figure>
</section>
<section class="stack" style="gap:32px" aria-labelledby="pasos">
<div class="stack-s"><p class="eyebrow">Paso a paso</p><h2 id="pasos" class="h2">Cómo funciona tu pedido</h2></div>
<ol class="grid-auto" style="list-style:none;margin:0;padding:0;gap:24px">
<li class="pillar" style="padding-top:20px;gap:10px"><span class="big-n" style="font-size:36px">1</span><h3 class="h3">Elige</h3><p class="p">Escoge tu orquídea y si la quieres con bombona de vidrio.</p></li>
<li class="pillar" style="padding-top:20px;gap:10px"><span class="big-n" style="font-size:36px">2</span><h3 class="h3">Escríbenos</h3><p class="p">El botón abre WhatsApp con el nombre y la referencia ya escritos.</p></li>
<li class="pillar" style="padding-top:20px;gap:10px"><span class="big-n" style="font-size:36px">3</span><h3 class="h3">Confirmamos</h3><p class="p">Disponibilidad del ejemplar, dirección y total a pagar.</p></li>
<li class="pillar" style="padding-top:20px;gap:10px"><span class="big-n" style="font-size:36px">4</span><h3 class="h3">Pagas y recibes</h3><p class="p">Realizas el pago y la recibes en un día hábil.</p></li>
</ol></section>
<section class="alt stack" style="padding:56px 40px;gap:32px" aria-labelledby="pagos">
<div class="stack-s"><p class="eyebrow">Medios de pago</p><h2 id="pagos" class="h2">Pagas cuando confirmamos tu pedido</h2></div>
<ul class="cards3" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px">
<li style="padding:28px;gap:6px"><h3 class="h3">Bancolombia</h3><p class="p" style="font-size:14px">Transferencia bancaria</p></li>
<li style="padding:28px;gap:6px"><h3 class="h3">Bre-B</h3><p class="p" style="font-size:14px">Transferencia inmediata</p></li>
<li style="padding:28px;gap:6px"><h3 class="h3">Nequi</h3><p class="p" style="font-size:14px">Desde tu celular</p></li>
<li style="padding:28px;gap:6px"><h3 class="h3">Daviplata</h3><p class="p" style="font-size:14px">Desde tu celular</p></li></ul>
<p class="small" style="color:#6B6B6B">Los datos para el pago se comparten por WhatsApp al confirmar el pedido. Por ahora el sitio no recibe pagos en línea.</p>
</section>
<section class="grid-auto" style="gap:48px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))" aria-labelledby="condiciones">
<div class="stack-s"><p class="eyebrow">Bueno saber</p><h2 id="condiciones" class="h2">Condiciones de una planta viva</h2></div>
<div class="stack">
<div class="stack-s" style="gap:6px"><h3 class="h3">Cada orquídea es única</h3><p class="p">Las fotos son una referencia. Al ser plantas naturales, cada ejemplar puede variar en su floración y desarrollo.</p></div>
<div class="stack-s" style="gap:6px"><h3 class="h3">Disponibilidad</h3><p class="p">Si el ejemplar elegido no está disponible, te contactamos para que elijas otro antes de continuar.</p></div>
</div></section>
</div>
'''
    write('/entregas-y-pagos/', head(t, d, '/entregas-y-pagos/', lds=[crumbs_ld(cr)]) + header('entregas') + body + footer())

# ---------------------------------------------------------------- PREGUNTAS
def page_faq():
    t = 'Preguntas frecuentes sobre orquídeas | Siete Orquídeas'
    d = 'Precios, entregas en Bogotá, medios de pago, disponibilidad y cuidados de tu orquídea Phalaenopsis.'
    cr = [('Inicio','/'),('Preguntas frecuentes','/preguntas-frecuentes/')]
    faqld = {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[
        {'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for _,_,qs in FAQ for q,a in qs]}
    navl = ''.join(f'<a href="#{k}">{tt}</a>' for k,tt,_ in FAQ)
    secs = ''.join(f'<section id="{k}" aria-labelledby="t-{k}" class="stack-s" style="gap:8px"><h2 id="t-{k}" class="h3" style="color:#727272;letter-spacing:.26em;margin-bottom:8px">{tt}</h2>{acc(qs, open_first=(i==0))}</section>' for i,(k,tt,qs) in enumerate(FAQ))
    body = f'''<div class="wrap stack" style="gap:48px;padding-top:32px;padding-bottom:104px">
{crumbs_html(cr)}
<header class="stack" style="max-width:820px"><h1 class="h1" style="font-size:clamp(34px,4vw,52px)">Preguntas frecuentes</h1>
<p class="lead" style="max-width:none">Precios, entregas en Bogotá, pagos, disponibilidad y cuidados de tus orquídeas Phalaenopsis. Si no encuentras tu respuesta, escríbenos por WhatsApp.</p></header>
<div class="faq-layout"><nav class="faq-nav" aria-label="Temas">{navl}</nav><div class="faq-main">{secs}</div></div>
<section class="alt" style="padding:56px 40px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:24px" aria-labelledby="mas">
<div class="stack-s" style="max-width:620px;gap:8px"><h2 id="mas" class="h2" style="font-size:clamp(24px,2.6vw,32px)">¿Tienes otra pregunta?</h2><p class="p">Te respondemos por WhatsApp y te acompañamos a elegir tu orquídea.</p></div>
<a class="btn" href="{WA_PREGUNTA}" target="_blank" rel="noopener" data-wa="preguntas">{ICON_WA}Escribir por WhatsApp</a></section>
</div>
'''
    write('/preguntas-frecuentes/', head(t, d, '/preguntas-frecuentes/', lds=[faqld, crumbs_ld(cr)]) + header('preguntas') + body + footer())

# ---------------------------------------------------------------- CONTACTO
def page_contacto():
    t = 'Contacto y WhatsApp | Siete Orquídeas'
    d = 'Pide tu orquídea por WhatsApp al +57 300 520 7255. Calle 118 #11C–16, Santa Bárbara, Bogotá. Correo sieteorquideasco@gmail.com.'
    cr = [('Inicio','/'),('Contacto','/contacto/')]
    cp = {'@context':'https://schema.org','@type':'ContactPage','name':'Contacto','url':D+'/contacto/','about':{'@id':ORG_ID},'inLanguage':'es-CO'}
    maps = 'https://www.google.com/maps?q=' + quote('Calle 118 #11C-16, Bogotá, Colombia') + '&output=embed'
    body = f'''<div class="wrap stack" style="gap:48px;padding-top:32px;padding-bottom:104px">
{crumbs_html(cr)}
<header class="stack" style="max-width:820px"><h1 class="h1" style="font-size:clamp(34px,4vw,52px)">Contacto</h1>
<p class="lead" style="max-width:none">La forma más rápida de pedir o resolver una duda es WhatsApp: {TEL_TXT}. También puedes escribirnos al correo o por Instagram.</p></header>
<div class="contact-cards">
<div class="dark"><p class="eyebrow" style="color:#8C8C8C;font-size:11px">Pedidos y asesoría</p><h2 class="h2" style="font-size:24px;color:#fff">WhatsApp</h2><p style="margin:0;font-size:18px;font-weight:400">{TEL_TXT}</p>
<a class="btn btn--light" style="align-self:flex-start;min-height:48px" href="{WA_GENERAL}" target="_blank" rel="noopener" data-wa="contacto">{ICON_WA}Abrir WhatsApp</a></div>
<div class="alt"><p class="eyebrow" style="font-size:11px">Correo</p><h2 class="h2" style="font-size:24px">Escríbenos</h2><a href="mailto:{EMAIL}" style="font-size:16px;font-weight:400;word-break:break-all">{EMAIL}</a></div>
<div class="alt"><p class="eyebrow" style="font-size:11px">Redes</p><h2 class="h2" style="font-size:24px">Instagram</h2><a href="{IG}" target="_blank" rel="noopener" style="font-size:16px;font-weight:400">@sieteorquideas</a></div>
</div>
<section class="split" style="align-items:stretch;gap:48px" aria-labelledby="ubicacion">
<div class="col stack" style="flex:1 1 340px"><p class="eyebrow">Ubicación</p><h2 id="ubicacion" class="h2">Santa Bárbara, Bogotá</h2>
<address class="p" style="font-style:normal;font-size:16px">Siete Orquídeas<br>Calle 118 #11C–16<br>Santa Bárbara, Bogotá, Colombia</address>
<dl class="p" style="display:grid;grid-template-columns:auto 1fr;gap:10px 24px;margin:0"><dt style="color:#727272">Zona horaria</dt><dd style="margin:0">Bogotá (GMT-5)</dd><dt style="color:#727272">Entregas</dt><dd style="margin:0">Bogotá, en 1 día hábil</dd></dl>
<a class="link" style="align-self:flex-start" href="https://www.google.com/maps/search/?api=1&amp;query={quote('Calle 118 #11C-16, Bogotá')}" target="_blank" rel="noopener">Cómo llegar en Google Maps</a></div>
<iframe class="map" title="Mapa de la ubicación de Siete Orquídeas en Santa Bárbara, Bogotá" src="{html.escape(maps)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
</section>
</div>
'''
    write('/contacto/', head(t, d, '/contacto/', lds=[FLORIST, cp, crumbs_ld(cr)]) + header('contacto') + body + footer())

# ---------------------------------------------------------------- 404
def page_404():
    t = 'Página no encontrada | Siete Orquídeas'
    d = 'La página que buscas no existe. Explora nuestras orquídeas Phalaenopsis.'
    body = f'''<section class="wrap-s section" style="text-align:center;display:flex;flex-direction:column;gap:24px;align-items:center;min-height:50vh;justify-content:center">
<p class="eyebrow">Error 404</p><h1 class="h1" style="font-size:clamp(30px,4vw,48px)">Esta página no existe</h1>
<p class="p">Puede que el enlace haya cambiado. Te invitamos a ver la colección.</p>
<div style="display:flex;flex-wrap:wrap;gap:16px;justify-content:center"><a class="btn" href="/orquideas/">Ver la colección</a><a class="btn btn--ghost" href="/">Ir al inicio</a></div>
</section>
'''
    write('/404.html', head(t, d, '/404.html', robots='noindex, follow') + header('') + body + footer())

# ---------------------------------------------------------------- archivos técnicos
def tech():
    urls = [('/', '1.0'), ('/orquideas/', '0.9')] + [(p['url'], '0.8') for p in P] + [('/nosotros/', '0.6'), ('/entregas-y-pagos/', '0.7'), ('/preguntas-frecuentes/', '0.7'), ('/contacto/', '0.6')]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for u, pr in urls:
        img = ''
        if u.startswith('/orquideas/') and u != '/orquideas/':
            p = next(x for x in P if x['url'] == u)
            img = f'<image:image><image:loc>{D}{p["img"]}.webp</image:loc></image:image>'
        sm.append(f'<url><loc>{D}{u}</loc><lastmod>{HOY}</lastmod><priority>{pr}</priority>{img}</url>')
    sm.append('</urlset>')
    write('/sitemap.xml', '\n'.join(sm) + '\n')
    write('/robots.txt', f'User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: {D}/sitemap.xml\n')
    llms = ['# Siete Orquídeas', '', '> Orquídeas Phalaenopsis seleccionadas una a una en Bogotá, Colombia. Lema: Habita con arte natural.', '',
            '- Precio: $110.000 COP por orquídea en maceta plástica transparente de cultivo. Bombona de vidrio opcional: +$30.000 (total $140.000).',
            '- Envío en Bogotá: $10.000. Entrega en 1 día hábil, entre la calle 6 y la calle 193, y entre la carrera 0 y la Avenida Boyacá.',
            '- Pedidos por WhatsApp: ' + TEL_TXT + '. Pagos: transferencia Bancolombia, Bre-B, Nequi, Daviplata.',
            '- Dirección: Calle 118 #11C-16, Santa Bárbara, Bogotá. Correo: ' + EMAIL + '. Instagram: @sieteorquideas.', '', '## Páginas', '',
            f'- [Colección de orquídeas]({D}/orquideas/)'] + [f'- [{p["name"]}: Phalaenopsis {p["color"].lower()}, {p["h"]}, Ref. {p["sku"]}]({D}{p["url"]})' for p in P] + [
            f'- [Entregas y pagos]({D}/entregas-y-pagos/)', f'- [Preguntas frecuentes]({D}/preguntas-frecuentes/)', f'- [Nosotros]({D}/nosotros/)', f'- [Contacto]({D}/contacto/)']
    write('/llms.txt', '\n'.join(llms) + '\n')
    write('/.htaccess', '''# Siete Orquídeas
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html

<IfModule mod_rewrite.c>
RewriteEngine On
# HTTPS y dominio sin www
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^(.*)$ https://sieteorquideas.com/$1 [L,R=301]
</IfModule>

<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml text/plain application/xml
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/html "access plus 0 seconds"
ExpiresByType text/css "access plus 1 year"
ExpiresByType application/javascript "access plus 1 year"
ExpiresByType image/webp "access plus 1 year"
ExpiresByType image/jpeg "access plus 1 year"
ExpiresByType image/png "access plus 1 year"
ExpiresByType image/x-icon "access plus 1 year"
</IfModule>

<IfModule mod_headers.c>
Header always set X-Content-Type-Options "nosniff"
Header always set Referrer-Policy "strict-origin-when-cross-origin"
Header always set X-Frame-Options "SAMEORIGIN"
</IfModule>
''')

if __name__ == '__main__':
    page_home(); page_coleccion()
    for p in P: page_producto(p)
    page_nosotros(); page_entregas(); page_faq(); page_contacto(); page_404(); tech()
    print('ok')
