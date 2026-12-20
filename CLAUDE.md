# GestixGo – landing (index.html)

Sitio de una sola página (HTML/CSS/JS puro), publicado en GitHub Pages. Responder en español; cambios puntuales.

## Regla fija: franja "Familia Gestix" (footer)

En el footer, entre las columnas y la línea de copyright, va la franja de la familia Gestix, delimitada por
`FAMILIA GESTIX · inicio` / `FAMILIA GESTIX · fin` (un bloque en el CSS y otro en el HTML).
Es **el mismo código en las 3 webs** (soyleomunoz/gestixpro, soyleomunoz/gestixgo, soyleomunoz/gestixhome):

- Línea 1: "Parte de la familia Gestix." · Línea 2: "Tres empresas hermanas que comparten una misma forma de trabajar: orden, tecnología y trato directo."
- Orden fijo: GestixPro → GestixGo → GestixHome. Cada tarjeta lleva el **logo oficial** de esa empresa
  (GestixPro · Agencia Digital, GestixGo · Transporte de Pasajeros, GestixHome · Venta de Propiedades).
- La única diferencia entre webs es qué tarjeta es `is-here` ("Estás aquí", sin enlace); sus colores salen de las variables
  `--gxf-*` del bloque "Familia Gestix · colores de este sitio", que va fuera de los marcadores y es propio de cada web.
- **Si cambia el logo (nombre, texto pequeño, colores, tipografía) de cualquiera de las 3 empresas, actualizar de inmediato
  la franja en las 3 webs**, para que los logos oficiales queden siempre en sintonía. Lo mismo si cambia el dominio de alguna
  (enlaces de "Visitar": hoy gestixpro.cl, www.gestixgo.cl y www.gestixhome.cl).

## Regla fija: lista de clientes (la lee la web Familia Gestix)

En `index.html`, justo antes de la sección `<!-- EL EDÉN -->`, va el bloque `<script type="application/json" id="clientes-gestixgo">`
con la lista de clientes de GestixGo. **Cada vez que se sume un cliente (o cambie uno), actualizar esa lista**: nombre, descripción,
imagen (ruta dentro de este repo), alt, url de su web (opcional) y etiqueta (ej. "Cliente principal", "Cliente").
La web de la familia Gestix (soyleomunoz/familiagestix) la lee sola cada hora y actualiza su sección "Proyectos y clientes".
No cambiar el `id` del bloque ni el formato JSON.


## Regla fija: publicidad de las empresas hermanas en el blog (modal)

Al final de cada entrada del blog (modal) va una fila de publicidad con 2 columnas, una por empresa hermana, delimitada en el CSS
por `PUBLICIDAD FAMILIA GESTIX · inicio` / `PUBLICIDAD FAMILIA GESTIX · fin` (mismo CSS en gestixpro y gestixgo).
Usa los logos (`.gxf-logo`), colores y animación (`gxf-pulso`, `gxf-brillo`) de la franja Familia Gestix del footer, con la altura de la
publicidad de KenpoChile. Cada tarjeta lleva los colores de la tarjeta "Estás aquí" de su propia web y un botón "Visitar web".

- gestixpro.cl: GestixGo (izquierda) y GestixHome (derecha). HTML fijo en el modal, después del botón `#blog-modal-cta`.
- GestixGo: GestixPro (izquierda) y GestixHome (derecha). HTML en la constante `GXA_HTML`, que se agrega en `abrirArticulo`.
- GestixHome: GestixPro (izquierda) y GestixGo (derecha). GestixHome aún no tiene blog; cuando lo tenga, copiar el bloque CSS y agregar la fila.
- Si cambia un logo, color o dominio de alguna empresa, actualizar también estas tarjetas en las webs que las tienen.

## Regla fija: idiomas (español, inglés y portugués)

Mismo enfoque que campingeleden.cl (repo soyleomunoz/eden). `index.html` (español) es la **única fuente**;
`en/index.html` y `pt/index.html` se generan con `python3 tools/generar_idiomas.py` y **no se editan a mano**.

- Cada texto visible lleva `data-i="clave"` (contenido) o `data-ia="atributo:clave"` (alt, aria-label, placeholder...),
  y su traducción va en el objeto `I18N` del script principal (`I18N.en` y `I18N.pt`). `I18N.es` solo guarda los textos
  que arma el JavaScript (mensajes de WhatsApp, errores del formulario, etc.). Los artículos traducidos van en `ARTICLES_I18N`.
- **Al agregar o cambiar un texto visible, agregar o actualizar también su `data-i` y sus traducciones**; si falta,
  ese texto queda en español en /en/ y /pt/ (el script lo avisa).
- La franja Familia Gestix, la publicidad del blog (`GXA_HTML`) y el botón Compartir no llevan marcas, para que su código
  siga idéntico en las 3 webs: se traducen dentro de `tools/generar_idiomas.py` (`BLOQUES`). Si cambian sus textos, actualizar ahí.
- La acción "Generar idiomas" regenera /en/ y /pt/ sola en cada push a main que cambie index.html.
- Las rutas de imágenes, fuentes y enlaces del blog van absolutas (`/img/...`, `/blog/...`) para que funcionen en /en/ y /pt/.
- La política de privacidad queda en español (versión que rige), con un aviso traducido arriba (`pp_aviso`).
- El selector guarda la elección en `localStorage` (`gg-idioma`) y el script del `<head>` lleva a la página de ese idioma.
