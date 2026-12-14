import json, os
D = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://spcserver.com'
TEL, TELH = '720-884-6542', '+17208846542'
ADDR = ['3131 S. Vaughn Way Suite #135', 'Aurora, CO 80014']
ICO = {
 'wrench': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>',
 'apps': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>',
 'code': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>',
 'cog': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 1v4M12 19v4M4.2 4.2l2.8 2.8M17 17l2.8 2.8M1 12h4M19 12h4M4.2 19.8 7 17M17 7l2.8-2.8"/></svg>',
 'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg>',
 'server': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="7" rx="2"/><rect x="2" y="14" width="20" height="7" rx="2"/><path d="M6 6.5h.01M6 17.5h.01"/></svg>',
 'radio': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8a6 6 0 0 1 0 8.4M7.8 16.2a6 6 0 0 1 0-8.4M19.1 4.9a10 10 0 0 1 0 14.2M4.9 19.1a10 10 0 0 1 0-14.2"/></svg>',
 'video': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="5" width="15" height="14" rx="2"/><path d="m17 10 5-3v10l-5-3z"/></svg>',
 'shield': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
}
LOGO = '<svg viewBox="0 0 64 64" aria-hidden="true"><use href="#lg"/></svg>'
SPRITE = open(os.path.join(D, 'favicon.svg'), encoding='utf-8').read().replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">', '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="lg" viewBox="0 0 64 64">').replace('</svg>', '</symbol></svg>')

T = {
 'es': dict(
  title='SPC Server | Hosting, desarrollo web y soluciones digitales',
  desc='SPC Server: hosting, desarrollo web, streaming y soluciones digitales para empresas y emprendedores en EE. UU. y Latinoamérica.',
  nav=[('#servicios','Servicios'),('#precios','Precios'),('#nosotros','Nosotros'),('#contacto-sec','Contacto')], cta_nav='Solicitar cotización',
  menu='Menú', skip='Saltar al contenido',
  tag='SPC SERVER',
  h1='Tecnología que <em>impulsa tu negocio</em>', sub='Hosting, streaming y soluciones digitales',
  lead='Soluciones tecnológicas para impulsar empresas y emprendedores en Estados Unidos y Latinoamérica.',
  cta1='Ver nuestros servicios', cta2='Cotización gratis',
  live='EN VIVO', stats=[('99.9%','uptime garantizado'),('L–V','soporte de 8 a 18 h'),('EE. UU.','servidores VPS'),('8+','años de servicio')],
  a_tag='Nosotros', a_h='Porque lograr un sueño es posible',
  a_p='SPC Server es un proveedor independiente de soluciones tecnológicas, especializado en alojamiento web, streaming y desarrollo de soluciones digitales para empresas y emprendedores.</p><p>Nuestro objetivo es ofrecer servicios confiables, atención personalizada y precios competitivos para clientes en Estados Unidos y Latinoamérica.',
  founders=[('rogelio','Rogelio León Palomino','Cofundador · Desarrollador y diseñador web','Sabemos que puede haber contratiempos, pero con inteligencia y determinación se alcanzan las metas más audaces. Nuestra visión es convertirnos en la principal referencia en telecomunicaciones.')],
  why_h='¿Por qué SPC Server?', why=['Atención directa al cliente','Servicios en inglés y español','Hosting con mantenimiento web','Desarrollo de aplicaciones empresariales','Soluciones personalizadas para pequeños negocios'],
  band_h='Servidores VPS en Estados Unidos', band_p='Alojamos tu web, tu radio y tu video en servidores VPS en EE. UU. Te atendemos por correo y teléfono desde Aurora, Colorado.',
  s_tag='Servicios', s_h='Lo que ofrecemos', s_p='Todo lo que tu negocio necesita para estar en internet, en un solo lugar.',
  services=[('server','Web Hosting','Alojamiento de páginas web, dominios y correo empresarial en servidores VPS en EE. UU.'),
            ('code','Desarrollo web','Diseño y creación de sitios web rápidos, seguros y adaptados al celular.'),
            ('wrench','Mantenimiento web','Actualizaciones, respaldos, seguridad y cambios de contenido para tu sitio.'),
            ('radio','Streaming de audio','Radio online con Shoutcast o Icecast, con panel de control y estadísticas.'),
            ('cog','Administración de servidores','Configuración, monitoreo y mantenimiento de servidores VPS y cPanel.'),
            ('apps','Aplicaciones empresariales','Aplicaciones a medida y automatización de procesos para tu negocio.')],
  p_tag='Planes y tarifas', p_h='Precios claros para empezar', p_p='Planes mensuales simples y transparentes para hosting y streaming.', ph_lbl='Web Hosting', ps_lbl='Streaming',
  hplans=[('Hosting Starter','Ideal para tu primer sitio web.','6.99',['1 sitio web','Certificado SSL gratis','Correo empresarial','Panel cPanel'],False),
          ('Hosting Business','Para negocios con varios sitios y correos.','12.99',['Varios sitios web','Certificado SSL gratis','Más cuentas de correo','Panel cPanel'],True),
          ('Hosting Premium','Más recursos para sitios con más tráfico.','19.99',['Más espacio y tráfico','Certificado SSL gratis','Correo empresarial','Soporte prioritario'],False)],
  mo='/ mes', pop='POPULAR', order='Contratar',
  plans=[('Shoutcast','Perfecto para una radio online con audiencia estable.','12.00',['Calidad 128 kbps','500 oyentes','Panel de control','Soporte por correo y teléfono'],False),
         ('Icecast','Transmisión abierta y flexible para crecer.','15.00',['Calidad 128 kbps','500 oyentes','Estadísticas en vivo','Soporte por correo y teléfono'],False),
         ('Video Stream','Streaming profesional de video con alta disponibilidad.','45.00',['Video HD','Ancho de banda amplio','Panel Wowza','Soporte prioritario'],False)],
  c_tag='Clientes', c_h='Historias de confianza', c_p='Empresas y radios de varios países confían en nosotros desde hace más de 8 años.',
  quotes=[('HN','Cámara de Comercio de Honduras','Honduras','SPC Server ha sido a lo largo de estos años un gran socio informático, con gran disponibilidad y un servicio técnico ágil, efectivo y amable.'),
          ('BO','Construcción de plataformas FX','Bolivia','SPC Server ha prestado un excelente servicio a nuestra empresa, con muy buen soporte y acompañamiento.'),
          ('CL','Radio Futuro','Chile','El servicio ha sido de lo mejor. La eficacia y el profesionalismo del equipo nos dan la confianza que necesitamos.'),
          ('BO','Seguridad y Sistemas Bolivia','Bolivia','Un servicio oportuno, con el que hemos construido una relación comercial de largo plazo.'),
          ('PL','Slaskie Radio','Polonia','Estamos al aire cada día gracias a SPC Server. Un servicio confiable y constante para nuestra radio.'),
          ('MX','Radio Nuevo León','México','El servicio de ayuda es rápido y fácil de entender.'),
          ('US','Radio La Voz de Cristo','Carolina del Norte, USA','Agradecemos el excelente servicio durante estos 5 años. Recomendamos SPC Server.')],
  k_tag='Contacto', k_h='Hablemos de tu proyecto', k_p='Escríbenos y te respondemos lo antes posible.',
  where='Oficina', call='Teléfono', hours='Soporte técnico: lunes a viernes, 8:00–18:00 (hora de Colorado)',
  panels_h='Área de clientes', panels=[('https://clients.cast-control.net/clientarea.php','Panel de cliente y facturas'),('https://spcstreaming.net/cast/login/index.php','Panel Shoutcast / Icecast')],
  f_name='Nombre', f_mail='Correo electrónico', f_serv='Servicio', f_msg='Mensaje', f_send='Enviar mensaje',
  f_opts=['Consulta general','Web Hosting','Desarrollo web','Mantenimiento web','Streaming de audio','Administración de servidores','Aplicaciones empresariales'],
  foot_p='Hosting, desarrollo web, streaming y soluciones digitales para EE. UU. y Latinoamérica.',
  foot_nav='Navegación', foot_soc='Síguenos', rights='Todos los derechos reservados.',
  other=('EN','/en/'), here='ES', path='/'),
 'en': dict(
  title='SPC Server | Hosting, web development and digital solutions',
  desc='SPC Server: hosting, web development, streaming and digital solutions for businesses and entrepreneurs in the US and Latin America.',
  nav=[('#servicios','Services'),('#precios','Pricing'),('#nosotros','About'),('#contacto-sec','Contact')], cta_nav='Get a Quote',
  menu='Menu', skip='Skip to content',
  tag='SPC SERVER',
  h1='Technology That <em>Powers Your Business</em>', sub='Web Hosting, Streaming &amp; Digital Solutions',
  lead='Technology solutions that help businesses and entrepreneurs grow in the United States and Latin America.',
  cta1='Explore Our Services', cta2='Get a Free Quote',
  live='LIVE', stats=[('99.9%','guaranteed uptime'),('Mon–Fri','support 8am–6pm'),('USA','VPS servers'),('8+','years of service')],
  a_tag='About us', a_h='Because making a dream come true is possible',
  a_p='SPC Server is an independent technology solutions provider specializing in web hosting, streaming and digital solutions for businesses and entrepreneurs.</p><p>Our goal is to offer reliable services, personalized support and competitive prices for customers in the United States and Latin America.',
  founders=[('rogelio','Rogelio León Palomino','Co-founder · Web developer and designer','We know there can be setbacks, but with intelligence and determination even the boldest goals can be reached. Our vision is to become the leading reference in telecommunications.')],
  why_h='Why SPC Server?', why=['Direct customer support','Services in English and Spanish','Hosting with website maintenance','Business application development','Custom solutions for small businesses'],
  band_h='VPS servers in the United States', band_p='We host your website, radio and video on VPS servers in the USA. We support you by email and phone from Aurora, Colorado.',
  s_tag='Services', s_h='What we offer', s_p='Everything your business needs to be online, in one place.',
  services=[('server','Web Hosting','Website hosting, domains and business email on US-based VPS servers.'),
            ('code','Web Development','Design and build of fast, secure, mobile-friendly websites.'),
            ('wrench','Website Maintenance','Updates, backups, security and content changes for your site.'),
            ('radio','Audio Streaming','Online radio with Shoutcast or Icecast, with control panel and statistics.'),
            ('cog','Server Administration','Setup, monitoring and maintenance of VPS servers and cPanel.'),
            ('apps','Business Applications','Custom applications and process automation for your business.')],
  p_tag='Plans and pricing', p_h='Clear pricing to get started', p_p='Simple, transparent monthly plans for hosting and streaming.', ph_lbl='Web Hosting', ps_lbl='Streaming',
  hplans=[('Hosting Starter','Ideal for your first website.','6.99',['1 website','Free SSL certificate','Business email','cPanel control panel'],False),
          ('Hosting Business','For businesses with several sites and mailboxes.','12.99',['Multiple websites','Free SSL certificate','More email accounts','cPanel control panel'],True),
          ('Hosting Premium','More resources for higher-traffic sites.','19.99',['More space and traffic','Free SSL certificate','Business email','Priority support'],False)],
  mo='/ month', pop='POPULAR', order='Order now',
  plans=[('Shoutcast','Perfect for an online radio with a steady audience.','12.00',['128 kbps quality','500 listeners','Control panel','Email and phone support'],False),
         ('Icecast','Open, flexible streaming built to grow.','15.00',['128 kbps quality','500 listeners','Live statistics','Email and phone support'],False),
         ('Video Stream','Professional video streaming with high availability.','45.00',['HD video','Generous bandwidth','Wowza panel','Priority support'],False)],
  c_tag='Customers', c_h='Stories of trust', c_p='Businesses and radio stations in several countries have trusted us for more than 8 years.',
  quotes=[('HN','Cámara de Comercio de Honduras','Honduras','Over the years SPC Server has been a great IT partner, with high availability and fast, effective and friendly technical support.'),
          ('BO','Construcción de plataformas FX','Bolivia','SPC Server has provided excellent service to our company, with very good support and guidance.'),
          ('CL','Radio Futuro','Chile','The service has been the best. The team\'s efficiency and professionalism give us the confidence we need.'),
          ('BO','Seguridad y Sistemas Bolivia','Bolivia','Timely service, and a company with which we have built a long-term business relationship.'),
          ('PL','Slaskie Radio','Poland','We are on the air every day thanks to SPC Server. Reliable, consistent service for our radio.'),
          ('MX','Radio Nuevo León','Mexico','Their help desk is fast and easy to understand.'),
          ('US','Radio La Voz de Cristo','North Carolina, USA','Thank you for the excellent service over these 5 years. We recommend SPC Server.')],
  k_tag='Contact', k_h='Let\'s talk about your project', k_p='Write to us and we will get back to you as soon as possible.',
  where='Office', call='Phone', hours='Technical support: Monday–Friday, 8am–6pm (Mountain Time)',
  panels_h='Customer area', panels=[('https://clients.cast-control.net/clientarea.php','Client panel and invoices'),('https://spcstreaming.net/cast/login/index.php','Shoutcast / Icecast panel')],
  f_name='Name', f_mail='Email', f_serv='Service', f_msg='Message', f_send='Send message',
  f_opts=['General inquiry','Web Hosting','Web Development','Website Maintenance','Audio Streaming','Server Administration','Business Applications'],
  foot_p='Hosting, web development, streaming and digital solutions for the US and Latin America.',
  foot_nav='Navigation', foot_soc='Follow us', rights='All rights reserved.',
  other=('ES','/'), here='EN', path='/en/'),
}

LEGAL = {'priv': {'es': 'privacidad.html', 'en': 'privacy.html'}, 'terms': {'es': 'terminos.html', 'en': 'terms.html'}}
T['es'].update(
  hours_short='Lun–Vie, 8:00–18:00 (hora de Colorado)', legal='Legal',
  priv_t='Política de privacidad', terms_t='Términos del servicio', upd='Última actualización: 13 de diciembre de 2026',
  priv_d='Cómo SPC Server trata los datos que envías por el formulario de contacto.',
  terms_d='Condiciones generales de los servicios de SPC Server.',
  priv_html='<h2>Qué datos recogemos</h2><p>Cuando usas el formulario de contacto recibimos tu nombre, tu correo, el servicio que te interesa y tu mensaje. No usamos herramientas de analítica ni de publicidad.</p>'
    '<h2>Para qué los usamos</h2><p>Solo para responder tu consulta y, si contratas, para prestarte el servicio. No vendemos ni compartimos tus datos con terceros con fines comerciales.</p>'
    '<h2>Cómo los guardamos</h2><p>Tu mensaje se envía por correo a nuestro buzón de soporte. Para evitar abusos, guardamos temporalmente un identificador cifrado de tu dirección IP que limita el número de envíos por hora.</p>'
    '<h2>Cookies</h2><p>No usamos cookies de seguimiento. El sistema de seguridad de nuestro proveedor de hosting puede colocar una cookie técnica para comprobar que el formulario lo envía una persona.</p>'
    '<h2>Tus derechos</h2><p>Puedes pedirnos acceder a tus datos, corregirlos o borrarlos escribiendo a <a href="mailto:support@spcserver.net">support@spcserver.net</a>.</p>'
    '<h2>Cambios</h2><p>Podemos actualizar esta política. La fecha de la última versión aparece al inicio de esta página.</p>',
  terms_html='<h2>Servicios</h2><p>SPC Server ofrece hosting, desarrollo y mantenimiento web, streaming de audio, administración de servidores y aplicaciones empresariales. El alcance de cada servicio se confirma en la cotización o en el plan contratado.</p>'
    '<h2>Precios y pagos</h2><p>Los precios se muestran en dólares estadounidenses (USD) por mes. Pueden cambiar, y cualquier cambio se avisa antes de la siguiente renovación.</p>'
    '<h2>Uso aceptable</h2><p>No se permite usar los servicios para contenido ilegal, spam, malware, phishing ni actividades que afecten a otros clientes o a la red. Podemos suspender un servicio que incumpla estas reglas.</p>'
    '<h2>Soporte</h2><p>El soporte técnico atiende de lunes a viernes, de 8:00 a 18:00 (hora de Colorado), por correo y teléfono.</p>'
    '<h2>Copias de seguridad</h2><p>Recomendamos que cada cliente mantenga sus propias copias de sus archivos y bases de datos.</p>'
    '<h2>Responsabilidad</h2><p>Trabajamos para mantener los servicios disponibles, pero no respondemos por pérdidas indirectas causadas por interrupciones ajenas a nuestro control.</p>'
    '<h2>Cancelación</h2><p>Puedes cancelar un servicio en cualquier momento avisando por correo antes de la siguiente renovación.</p>'
    '<h2>Contacto</h2><p>Si tienes dudas sobre estos términos, escribe a <a href="mailto:support@spcserver.net">support@spcserver.net</a>.</p>')
T['en'].update(
  hours_short='Mon–Fri, 8am–6pm (Mountain Time)', legal='Legal',
  priv_t='Privacy Policy', terms_t='Terms of Service', upd='Last updated: December 13, 2026',
  priv_d="How SPC Server handles the data you send through the contact form.",
  terms_d="General terms for SPC Server services.",
  priv_html="<h2>What data we collect</h2><p>When you use the contact form we receive your name, your email, the service you are interested in and your message. We do not use analytics or advertising tools.</p>"
    "<h2>How we use it</h2><p>Only to answer your inquiry and, if you become a customer, to provide the service. We do not sell or share your data with third parties for commercial purposes.</p>"
    "<h2>How we store it</h2><p>Your message is sent by email to our support mailbox. To prevent abuse, we temporarily keep an encrypted identifier of your IP address that limits the number of submissions per hour.</p>"
    "<h2>Cookies</h2><p>We do not use tracking cookies. Our hosting provider's security system may set a technical cookie to check that the form is sent by a person.</p>"
    "<h2>Your rights</h2><p>You can ask us to access, correct or delete your data by writing to <a href=\"mailto:support@spcserver.net\">support@spcserver.net</a>.</p>"
    "<h2>Changes</h2><p>We may update this policy. The date of the latest version appears at the top of this page.</p>",
  terms_html="<h2>Services</h2><p>SPC Server provides web hosting, web development and maintenance, audio streaming, server administration and business applications. The scope of each service is confirmed in the quote or the plan you choose.</p>"
    "<h2>Prices and payment</h2><p>Prices are shown in US dollars (USD) per month. They may change, and any change is announced before the next renewal.</p>"
    "<h2>Acceptable use</h2><p>The services may not be used for illegal content, spam, malware, phishing or activities that affect other customers or the network. We may suspend a service that breaks these rules.</p>"
    "<h2>Support</h2><p>Technical support is available Monday to Friday, 8am to 6pm (Mountain Time), by email and phone.</p>"
    "<h2>Backups</h2><p>We recommend that every customer keeps their own copies of their files and databases.</p>"
    "<h2>Liability</h2><p>We work to keep the services available, but we are not liable for indirect losses caused by interruptions beyond our control.</p>"
    "<h2>Cancellation</h2><p>You can cancel a service at any time by notifying us by email before the next renewal.</p>"
    "<h2>Contact</h2><p>If you have questions about these terms, write to <a href=\"mailto:support@spcserver.net\">support@spcserver.net</a>.</p>")


def page(l, kind='home'):
    t = T[l]; pre = '' if l == 'es' else '../'
    P = '' if kind == 'home' else t['path']
    if kind == 'home':
        title, desc, url, alts = t['title'], t['desc'], t['path'], ('/', '/en/')
    else:
        title, desc = t[kind+'_t'] + ' | SPC Server', t[kind+'_d']
        alts = ('/' + LEGAL[kind]['es'], '/en/' + LEGAL[kind]['en'])
        url = alts[0 if l == 'es' else 1]
    nav = ''.join(f'<li><a href="{P}{h}">{n}</a></li>' for h, n in t['nav'])
    foot_serv = ''.join(f'<li><a href="{P}#srv-{i}">{n}</a></li>' for i, n, d in t['services'])
    stats = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['stats'])
    founders = ''.join(f'<article class="card founder"><img src="/images/{img}.jpg" alt="{n}" width="88" height="88" loading="lazy"><div><h3>{n}</h3><p class="role">{r}</p><q>{q}</q></div></article>' for img, n, r, q in t['founders'])
    services = ''.join(f'<article class="card" id="srv-{i}"><div class="ico">{ICO[i]}</div><h3>{n}</h3><p>{d}</p></article>' for i, n, d in t['services'])
    plan = lambda k, n, d, a, f, p: (f'<article class="card price{" pop" if p else ""}">{"<span class=badge>"+t["pop"]+"</span>" if p else ""}<h3>{n}</h3><p>{d}</p><div class="amount">${a}<span> {t["mo"]}</span></div><ul>{"".join("<li>"+x+"</li>" for x in f)}</ul><a class="btn {"btn-p" if p else "btn-s"}" href="#contacto-sec" data-plan="{k}{n}">{t["order"]}</a></article>')
    plans_h = ''.join(plan('', *x) for x in t['hplans'])
    plans_s = ''.join(plan('Streaming: ', *x) for x in t['plans'])
    quotes = ''.join(f'<article class="card quote"><p>“{q}”</p><div class="who"><span class="flag">{c}</span><div><b>{n}</b><span>{w}</span></div></div></article>' for c, n, w, q in t['quotes'])
    panels = ''.join(f'<a href="{u}" target="_blank" rel="noopener">{n}<span aria-hidden="true">↗</span></a>' for u, n in t['panels'])
    fo = [o for f in t['f_opts'] for o in ([f] + [f'Streaming: {p[0]}' for p in t['plans']] if 'Streaming' in f else [f] + [p[0] for p in t['hplans']] if f == 'Web Hosting' else [f])]
    opts = ''.join(f'<option>{o}</option>' for o in fo)
    ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":"SPC Server",
          "url":SITE+t['path'],"telephone":TELH,"image":SITE+"/images/og.png","description":t['desc'],
          "address":{"@type":"PostalAddress","streetAddress":ADDR[0],"addressLocality":"Aurora","addressRegion":"CO","postalCode":"80014","addressCountry":"US"},"openingHours":"Mo-Fr 08:00-18:00",
          "sameAs":["https://www.facebook.com/spcserver.net"]}
    ld_tag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if kind == 'home' else ''
    o_lang = t['other'][0]; o_path = alts[1 if l == 'es' else 0]
    head = f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{url}">
<link rel="alternate" hreflang="es" href="{SITE}{alts[0]}">
<link rel="alternate" hreflang="en" href="{SITE}{alts[1]}">
<link rel="alternate" hreflang="x-default" href="{SITE}{alts[0]}">
<meta name="theme-color" content="#0B1736">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SPC Server">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}/images/og.png">
<meta property="og:locale" content="{'es_ES' if l=='es' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v=10">
{ld_tag}</head>
<body>
{SPRITE}
<a class="skip" href="#main">{t['skip']}</a>
<header><div class="wrap nav">
<a class="logo" href="{t['path']}">{LOGO}<span>SPC <b>Server</b></span></a>
<button class="burger" aria-controls="menu" aria-expanded="false" aria-label="{t['menu']}">☰</button>
<nav aria-label="{t['menu']}"><ul class="menu" id="menu">{nav}<li><a class="btn btn-p nav-cta" href="{P}#contacto-sec">{t['cta_nav']}</a></li>
<li class="lang" aria-label="Idioma / Language"><span aria-current="true">{t['here']}</span><a href="{o_path}" hreflang="{o_lang.lower()}" lang="{o_lang.lower()}">{o_lang}</a></li></ul></nav>
</div></header>
'''
    main = f'''<main id="main">
<section class="hero"><div class="wrap">
<div><span class="tag">{t['tag']}</span><h1>{t['h1']}</h1><p class="sub">{t['sub']}</p><p class="lead">{t['lead']}</p>
<div class="cta"><a class="btn btn-s" href="#servicios">{t['cta1']}</a><a class="btn btn-p" href="#contacto-sec">{t['cta2']}</a></div></div>
<div class="visual"><img src="/images/hero.svg" alt="" width="480" height="340"><div class="stats">{stats}</div></div>
</div></section>
<section id="nosotros"><div class="wrap">
<div class="head"><span class="tag">{t['a_tag']}</span><h2>{t['a_h']}</h2><p>{t['a_p']}</p></div>
<div class="grid">{founders}</div>
<div class="band"><div class="ico">{ICO['shield']}</div><div><h3>{t['band_h']}</h3><p>{t['band_p']}</p></div></div>
<div class="why"><h3>{t['why_h']}</h3><ul>{''.join('<li>'+x+'</li>' for x in t['why'])}</ul></div>
</div></section>
<section id="servicios" class="alt"><div class="wrap">
<div class="head"><span class="tag">{t['s_tag']}</span><h2>{t['s_h']}</h2><p>{t['s_p']}</p></div>
<div class="grid g3">{services}</div>
</div></section>
<section id="precios"><div class="wrap">
<div class="head center"><span class="tag">{t['p_tag']}</span><h2>{t['p_h']}</h2><p>{t['p_p']}</p></div>
<h3 class="plan-lbl">{t['ph_lbl']}</h3><div class="grid g3">{plans_h}</div>
<h3 class="plan-lbl">{t['ps_lbl']}</h3><div class="grid g3">{plans_s}</div>
</div></section>
<section id="clientes" class="alt"><div class="wrap">
<div class="head"><span class="tag">{t['c_tag']}</span><h2>{t['c_h']}</h2><p>{t['c_p']}</p></div>
<div class="grid g3">{quotes}</div>
</div></section>
<section id="contacto-sec"><div class="wrap grid contact">
<div><span class="tag">{t['k_tag']}</span><h2>{t['k_h']}</h2><p class="lead">{t['k_p']}</p>
<ul class="info"><li>{ICO['pin']}<span><b>{t['where']}</b><br>{ADDR[0]}<br>{ADDR[1]}</span></li>
<li>{ICO['phone']}<span><b>{t['call']}</b><br><a href="tel:{TELH}">{TEL}</a></span></li>
<li>{ICO['clock']}<span>{t['hours']}</span></li></ul>
<h3 style="margin-top:20px">{t['panels_h']}</h3><div class="panels">{panels}</div></div>
<form class="card" id="contacto" action="/contacto.php" method="post">
<div class="row"><label>{t['f_name']}<input name="nombre" required maxlength="80" autocomplete="name"></label>
<label>{t['f_mail']}<input name="email" type="email" required maxlength="120" autocomplete="email"></label></div>
<label>{t['f_serv']}<select name="servicio" id="servicio">{opts}</select></label>
<label>{t['f_msg']}<textarea name="mensaje" required maxlength="3000"></textarea></label>
<label class="hp" aria-hidden="true">Web<input name="web" tabindex="-1" autocomplete="off"></label>
<input type="hidden" name="lang" value="{l}">
<button class="btn btn-p" type="submit">{t['f_send']}</button>
<p class="msg" id="msg" role="status" aria-live="polite"></p>
</form>
</div></section>
</main>
'''
    foot = f'''<footer><div class="wrap">
<div class="foot">
<div><a class="logo" href="{t['path']}">{LOGO}<span>SPC <b>Server</b></span></a><p>{t['foot_p']}</p><p><a href="https://www.facebook.com/spcserver.net" target="_blank" rel="noopener">Facebook</a></p></div>
<div><h4>{t['s_tag']}</h4><ul>{foot_serv}</ul></div>
<div><h4>{t['k_tag']}</h4><ul><li>{ADDR[0]}<br>{ADDR[1]}</li><li><a href="tel:{TELH}">{TEL}</a></li><li>{t['hours_short']}</li></ul></div>
<div><h4>{t['legal']}</h4><ul><li><a href="{t['path']}{LEGAL['priv'][l]}">{t['priv_t']}</a></li><li><a href="{t['path']}{LEGAL['terms'][l]}">{t['terms_t']}</a></li></ul></div>
</div>
<p class="copy">© <span id="y">2026</span> SPC Server. {t['rights']}</p>
</div></footer>
<script src="/script.js?v=10" defer></script>
</body>
</html>
'''
    legal = f'<main id="main" class="legal"><div class="wrap"><h1>{t[kind+"_t"]}</h1><p class="upd">{t["upd"]}</p>{t[kind+"_html"]}</div></main>\n' if kind != 'home' else ''
    return head + (main if kind == 'home' else legal) + foot

for l, f in (('es', 'index.html'), ('en', 'en/index.html')):
    open(os.path.join(D, f), 'w', encoding='utf-8', newline='\n').write(page(l))
for l, f, k in (('es','privacidad.html','priv'),('es','terminos.html','terms'),('en','en/privacy.html','priv'),('en','en/terms.html','terms')):
    open(os.path.join(D, f), 'w', encoding='utf-8', newline='\n').write(page(l, k))
print('ok')
