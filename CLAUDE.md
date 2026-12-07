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
  (enlaces de "Visitar": hoy gestixpro.cl y soyleomunoz.github.io/gestixgo|gestixhome).
