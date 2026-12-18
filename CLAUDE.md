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
  (enlaces de "Visitar": hoy gestixpro.cl, www.gestixgo.cl y soyleomunoz.github.io/gestixhome).

## Regla fija: lista de clientes (la lee la web Familia Gestix)

En `index.html`, justo antes de la sección `<!-- EL EDÉN -->`, va el bloque `<script type="application/json" id="clientes-gestixgo">`
con la lista de clientes de GestixGo. **Cada vez que se sume un cliente (o cambie uno), actualizar esa lista**: nombre, descripción,
imagen (ruta dentro de este repo), alt, url de su web (opcional) y etiqueta (ej. "Cliente principal", "Cliente").
La web de la familia Gestix (soyleomunoz/familiagestix) la lee sola cada hora y actualiza su sección "Proyectos y clientes".
No cambiar el `id` del bloque ni el formato JSON.

