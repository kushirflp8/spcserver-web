# spcserver-web
Web de SPC Server (spcserver.com): hosting, dominios y streaming, en español e inglés

## Estructura
- `index.html` (español) y `en/index.html` (inglés): se generan con `python build.py`. Los textos de ambos idiomas están en `build.py`.
- `styles.css`, `script.js`, `favicon.svg`, `images/`: estilos, menú móvil, formulario e imágenes.
- `contacto.php`: envía el formulario por correo, con trampa antispam y límite de 5 envíos por hora por IP. Antes de publicar, cambia `DESTINO` por el correo oficial.
- `.htaccess`: fuerza https, añade cabeceras de seguridad y redirige el antiguo `cliente.html`.
- `robots.txt` y `sitemap.xml`.
