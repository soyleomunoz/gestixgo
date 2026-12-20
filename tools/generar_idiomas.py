#!/usr/bin/env python3
"""Genera las versiones en inglés (/en/) y portugués (/pt/) del sitio.

Mismo enfoque que campingeleden.cl. index.html (español) es la única fuente.
Este script toma sus textos del objeto I18N y escribe en/index.html y
pt/index.html ya traducidos, para que Google vea cada idioma en su propia
dirección:

    https://www.gestixgo.cl/      español
    https://www.gestixgo.cl/en/   inglés
    https://www.gestixgo.cl/pt/   portugués

Cómo se marca un texto en index.html:
  data-i="clave"               el contenido del elemento sale de I18N.en.clave / I18N.pt.clave
  data-ia="alt:clave,..."      lo mismo para atributos (alt, aria-label, placeholder, title...)
Los bloques compartidos con las otras webs (franja Familia Gestix, publicidad del
blog y botón Compartir) no llevan marcas: se traducen aquí con BLOQUES, para que
su código siga siendo idéntico en gestixpro, gestixgo y gestixhome.

Uso (desde la raíz del repo):  python3 tools/generar_idiomas.py
Con --revisar solo comprueba que en/ y pt/ estén al día (sale con error si no).

Después de cambiar index.html hay que volver a correrlo. La acción
"Generar idiomas" de GitHub lo hace sola en cada push a main.
Necesita Node.js para leer el objeto I18N.
"""
import html
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITIO = "https://www.gestixgo.cl"
IDIOMAS = {
    "en": {"lang": "en", "og": "en_US"},
    "pt": {"lang": "pt-BR", "og": "pt_BR"},
}
OG_ES = "es_CL"
VACIOS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
          "meta", "param", "source", "track", "wbr"}

# Bloques compartidos con las otras webs de la familia Gestix: (inicio, fin, [(español, traducción)])
_FAMILIA = ("<!-- FAMILIA GESTIX · inicio", "<!-- FAMILIA GESTIX · fin -->")
_PUBLICIDAD = ("const GXA_HTML = '", "\n")
_COMPARTIR = ('<script id="gx-compartir-js">', "</script>")
BLOQUES = {
    "en": [
        (_FAMILIA, [
            ("<strong>Parte de la familia Gestix.</strong>", "<strong>Part of the Gestix family.</strong>"),
            ("Tres empresas hermanas que comparten una misma forma de trabajar: orden, tecnología y trato directo.",
             "Three sister companies that share the same way of working: order, technology and a personal touch."),
            ("GestixPro, Agencia Digital: visitar sitio", "GestixPro, Digital Agency: visit website"),
            ("GestixGo, Transporte de Pasajeros: estás aquí", "GestixGo, Passenger Transport: you are here"),
            ("GestixHome, Venta de Propiedades: visitar sitio", "GestixHome, Real Estate Sales: visit website"),
            ("<small>Agencia Digital</small>", "<small>Digital Agency</small>"),
            ("<small>Transporte de Pasajeros</small>", "<small>Passenger Transport</small>"),
            ("<small>Venta de Propiedades</small>", "<small>Real Estate Sales</small>"),
            (">Visitar<", ">Visit<"),
            (">Estás aquí<", ">You are here<"),
        ]),
        (_PUBLICIDAD, [
            ("Publicidad de la familia Gestix", "Ads from the Gestix family"),
            ("Publicidad: GestixPro, Agencia Digital. Visitar web", "Ad: GestixPro, Digital Agency. Visit website"),
            ("Publicidad: GestixHome, Venta de Propiedades. Visitar web", "Ad: GestixHome, Real Estate Sales. Visit website"),
            (">Publicidad<", ">Ad<"),
            ("<small>Agencia Digital</small>", "<small>Digital Agency</small>"),
            ("<small>Venta de Propiedades</small>", "<small>Real Estate Sales</small>"),
            (">Visitar web<", ">Visit website<"),
        ]),
        (_COMPARTIR, [
            ('title="Copiar enlace" aria-label="Copiar enlace"', 'title="Copy link" aria-label="Copy link"'),
            ('title="Compartir en Instagram" aria-label="Compartir en Instagram"', 'title="Share on Instagram" aria-label="Share on Instagram"'),
            ('title="Compartir en Facebook" aria-label="Compartir en Facebook"', 'title="Share on Facebook" aria-label="Share on Facebook"'),
            ('title="Compartir por WhatsApp" aria-label="Compartir por WhatsApp"', 'title="Share on WhatsApp" aria-label="Share on WhatsApp"'),
            ('title="Compartir por correo" aria-label="Compartir por correo"', 'title="Share by email" aria-label="Share by email"'),
            ("'¡Enlace copiado!'", "'Link copied!'"),
            ("'No se pudo copiar el enlace'", "'Couldn’t copy the link'"),
            ("'Enlace copiado: pégalo en tu historia, publicación o mensaje de Instagram'",
             "'Link copied: paste it into your Instagram story, post or message'"),
            ("'Compartir' + (h ? ': ' + h.textContent.trim() : ' este artículo')",
             "'Share' + (h ? ': ' + h.textContent.trim() : ' this article')"),
            ("b.title = 'Compartir';", "b.title = 'Share';"),
            ("pop.setAttribute('aria-label', 'Compartir');", "pop.setAttribute('aria-label', 'Share');"),
        ]),
    ],
    "pt": [
        (_FAMILIA, [
            ("<strong>Parte de la familia Gestix.</strong>", "<strong>Parte da família Gestix.</strong>"),
            ("Tres empresas hermanas que comparten una misma forma de trabajar: orden, tecnología y trato directo.",
             "Três empresas irmãs que compartilham a mesma forma de trabalhar: organização, tecnologia e atendimento direto."),
            ("GestixPro, Agencia Digital: visitar sitio", "GestixPro, Agência Digital: visitar site"),
            ("GestixGo, Transporte de Pasajeros: estás aquí", "GestixGo, Transporte de Passageiros: você está aqui"),
            ("GestixHome, Venta de Propiedades: visitar sitio", "GestixHome, Venda de Imóveis: visitar site"),
            ("<small>Agencia Digital</small>", "<small>Agência Digital</small>"),
            ("<small>Transporte de Pasajeros</small>", "<small>Transporte de Passageiros</small>"),
            ("<small>Venta de Propiedades</small>", "<small>Venda de Imóveis</small>"),
            (">Visitar<", ">Visitar<"),
            (">Estás aquí<", ">Você está aqui<"),
        ]),
        (_PUBLICIDAD, [
            ("Publicidad de la familia Gestix", "Publicidade da família Gestix"),
            ("Publicidad: GestixPro, Agencia Digital. Visitar web", "Publicidade: GestixPro, Agência Digital. Visitar site"),
            ("Publicidad: GestixHome, Venta de Propiedades. Visitar web", "Publicidade: GestixHome, Venda de Imóveis. Visitar site"),
            (">Publicidad<", ">Publicidade<"),
            ("<small>Agencia Digital</small>", "<small>Agência Digital</small>"),
            ("<small>Venta de Propiedades</small>", "<small>Venda de Imóveis</small>"),
            (">Visitar web<", ">Visitar site<"),
        ]),
        (_COMPARTIR, [
            ('title="Copiar enlace" aria-label="Copiar enlace"', 'title="Copiar link" aria-label="Copiar link"'),
            ('title="Compartir en Instagram" aria-label="Compartir en Instagram"', 'title="Compartilhar no Instagram" aria-label="Compartilhar no Instagram"'),
            ('title="Compartir en Facebook" aria-label="Compartir en Facebook"', 'title="Compartilhar no Facebook" aria-label="Compartilhar no Facebook"'),
            ('title="Compartir por WhatsApp" aria-label="Compartir por WhatsApp"', 'title="Compartilhar pelo WhatsApp" aria-label="Compartilhar pelo WhatsApp"'),
            ('title="Compartir por correo" aria-label="Compartir por correo"', 'title="Compartilhar por e-mail" aria-label="Compartilhar por e-mail"'),
            ("'¡Enlace copiado!'", "'Link copiado!'"),
            ("'No se pudo copiar el enlace'", "'Não foi possível copiar o link'"),
            ("'Enlace copiado: pégalo en tu historia, publicación o mensaje de Instagram'",
             "'Link copiado: cole no seu story, publicação ou mensagem do Instagram'"),
            ("'Compartir' + (h ? ': ' + h.textContent.trim() : ' este artículo')",
             "'Compartilhar' + (h ? ': ' + h.textContent.trim() : ' este artigo')"),
            ("b.title = 'Compartir';", "b.title = 'Compartilhar';"),
            ("pop.setAttribute('aria-label', 'Compartir');", "pop.setAttribute('aria-label', 'Compartilhar');"),
        ]),
    ],
}


def leer_i18n(fuente):
    """Extrae el objeto I18N de index.html y lo evalúa con Node."""
    ini = fuente.index("var I18N = {")
    i = fuente.index("{", ini)
    # Busca la llave que cierra el objeto, sin contar llaves dentro de textos.
    nivel, j, comilla = 0, i, None
    while j < len(fuente):
        c = fuente[j]
        if comilla:
            if c == "\\":
                j += 2
                continue
            if c == comilla:
                comilla = None
        elif c in "\"'`":
            comilla = c
        elif c == "{":
            nivel += 1
        elif c == "}":
            nivel -= 1
            if nivel == 0:
                break
        j += 1
    objeto = fuente[i:j + 1]
    salida = subprocess.run(
        ["node", "-e", "process.stdout.write(JSON.stringify(" + objeto + "))"],
        capture_output=True, text=True, check=True)
    return json.loads(salida.stdout)


class Mapa(HTMLParser):
    """Ubica cada elemento con data-i / data-ia y dónde empieza y termina."""

    def __init__(self, fuente):
        super().__init__(convert_charrefs=False)
        self.lineas = [0]
        for m in re.finditer("\n", fuente):
            self.lineas.append(m.end())
        self.pila = []
        self.textos = []   # (ini_contenido, fin_contenido, clave)
        self.atributos = []  # (ini_tag, fin_tag, "attr:clave,...")

    def pos(self):
        linea, col = self.getpos()
        return self.lineas[linea - 1] + col

    def handle_starttag(self, tag, attrs):
        ini = self.pos()
        fin = ini + len(self.get_starttag_text())
        d = dict(attrs)
        if d.get("data-ia"):
            self.atributos.append((ini, fin, d["data-ia"]))
        if tag in VACIOS:
            return
        self.pila.append((tag, fin, d.get("data-i")))

    def handle_startendtag(self, tag, attrs):
        ini = self.pos()
        d = dict(attrs)
        if d.get("data-ia"):
            self.atributos.append((ini, ini + len(self.get_starttag_text()), d["data-ia"]))

    def handle_endtag(self, tag):
        if tag in VACIOS:
            return
        for k in range(len(self.pila) - 1, -1, -1):
            if self.pila[k][0] == tag:
                _, fin_ini, clave = self.pila[k]
                del self.pila[k:]
                if clave:
                    self.textos.append((fin_ini, self.pos(), clave))
                return


def traducir_cuerpo(fuente, dic, faltan):
    m = Mapa(fuente)
    m.feed(fuente)
    m.close()
    cambios = []
    # Textos: si un elemento traducido contiene otro, manda el de afuera.
    hechos = []
    for ini, fin, clave in sorted(m.textos, key=lambda t: (t[0], -t[1])):
        if any(a <= ini and fin <= b for a, b in hechos):
            continue
        if dic.get(clave) is None:
            faltan.add(clave)
            continue
        cambios.append((ini, fin, dic[clave]))
        hechos.append((ini, fin))
    for ini, fin, pares in m.atributos:
        if any(a <= ini and fin <= b for a, b in hechos):
            continue
        tag = fuente[ini:fin]
        for par in pares.split(","):
            attr, clave = par.split(":")
            if dic.get(clave) is None:
                faltan.add(clave)
                continue
            valor = atributo(dic[clave])
            tag, n = re.subn(r'(\s%s=")[^"]*(")' % re.escape(attr),
                             lambda x: x.group(1) + valor + x.group(2), tag, count=1)
            if n == 0:
                tag = tag[:-1].rstrip("/") + ' %s="%s">' % (attr, valor)
        cambios.append((ini, fin, tag))
    for ini, fin, nuevo in sorted(cambios, key=lambda t: t[0], reverse=True):
        fuente = fuente[:ini] + nuevo + fuente[fin:]
    return fuente


def traducir_bloques(texto, codigo):
    for (inicio, fin), pares in BLOQUES[codigo]:
        a = texto.find(inicio)
        if a < 0:
            raise SystemExit("No encontré el bloque compartido: " + inicio)
        b = texto.find(fin, a + len(inicio))
        bloque = texto[a:b]
        for es, otro in pares:
            if es not in bloque:
                print("Aviso: en el bloque %r ya no está %r" % (inicio, es), file=sys.stderr)
            bloque = bloque.replace(es, otro)
        texto = texto[:a] + bloque + texto[b:]
    return texto


def atributo(texto):
    return html.escape(texto, quote=False).replace('"', "&quot;")


def reemplazar(fuente, patron, nuevo, obligatorio=True):
    resultado, n = re.subn(patron, lambda _: nuevo, fuente, count=1)
    if obligatorio and n == 0:
        raise SystemExit("No encontré en index.html: " + patron)
    return resultado


def sin_etiquetas(texto):
    return html.unescape(re.sub(r"<[^>]+>", "", texto)).strip()


def faq_json(dic):
    preguntas = []
    n = 1
    while dic.get("q%d" % n) and dic.get("a%d" % n):
        preguntas.append({"@type": "Question", "name": sin_etiquetas(dic["q%d" % n]),
                          "acceptedAnswer": {"@type": "Answer",
                                             "text": sin_etiquetas(dic["a%d" % n])}})
        n += 1
    return preguntas


def generar(fuente, codigo, dic, faltan):
    info = IDIOMAS[codigo]
    url = "%s/%s/" % (SITIO, codigo)
    titulo = atributo(dic["meta_title"])
    desc = atributo(dic["meta_desc"])
    og_titulo = atributo(dic.get("og_title") or dic["meta_title"])
    og_desc = atributo(dic.get("og_desc") or dic["meta_desc"])
    tw_desc = atributo(dic.get("tw_desc") or dic.get("og_desc") or dic["meta_desc"])
    cab, sep, cuerpo = fuente.partition("</head>")
    cab = reemplazar(cab, r'<html lang="[^"]*">', '<html lang="%s">' % info["lang"])
    cab = reemplazar(cab, r"<title>[^<]*</title>", "<title>%s</title>" % titulo)
    cab = reemplazar(cab, r'<meta name="description" content="[^"]*">',
                     '<meta name="description" content="%s">' % desc)
    cab = reemplazar(cab, r'<meta name="keywords" content="[^"]*">\n', "", obligatorio=False)
    cab = reemplazar(cab, r'<link rel="canonical" href="[^"]*">',
                     '<link rel="canonical" href="%s">' % url)
    cab = reemplazar(cab, r'<meta property="og:url" content="[^"]*">',
                     '<meta property="og:url" content="%s">' % url)
    cab = reemplazar(cab, r'<meta property="og:title" content="[^"]*">',
                     '<meta property="og:title" content="%s">' % og_titulo)
    cab = reemplazar(cab, r'<meta name="twitter:title" content="[^"]*">',
                     '<meta name="twitter:title" content="%s">' % og_titulo)
    cab = reemplazar(cab, r'<meta property="og:description" content="[^"]*">',
                     '<meta property="og:description" content="%s">' % og_desc)
    cab = reemplazar(cab, r'<meta name="twitter:description" content="[^"]*">',
                     '<meta name="twitter:description" content="%s">' % tw_desc)
    otros = [OG_ES] + [v["og"] for k, v in IDIOMAS.items() if k != codigo]
    locales = '<meta property="og:locale" content="%s">\n' % info["og"] + "".join(
        '<meta property="og:locale:alternate" content="%s">\n' % o for o in otros)
    cab = reemplazar(cab, r'<meta property="og:locale" content="[^"]*">\n'
                          r'(<meta property="og:locale:alternate" content="[^"]*">\n)*', locales)
    cab = reemplazar(cab, r'var IDIOMA_PAGINA = "es";', 'var IDIOMA_PAGINA = "%s";' % codigo)

    # Datos estructurados en el idioma de la página.
    def ld(m):
        datos = json.loads(m.group(1))
        for nodo in datos.get("@graph", []):
            if nodo.get("@type") == "LocalBusiness":
                nodo["description"] = dic.get("ld_desc") or dic["meta_desc"]
                nodo["url"] = url
            if nodo.get("@type") == "FAQPage":
                preguntas = faq_json(dic)
                if preguntas:
                    nodo["mainEntity"] = preguntas
        return ('<script type="application/ld+json">\n'
                + json.dumps(datos, ensure_ascii=False, indent=2) + "\n</script>")
    cab = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, cab,
                 count=1, flags=re.S)

    cuerpo = traducir_cuerpo(cuerpo, dic, faltan)
    cuerpo = traducir_bloques(cuerpo, codigo)
    # Botones de idioma: marca el de esta página.
    cuerpo = re.sub(r'(<button class="idioma"[^>]*data-lang="(\w+)"[^>]*aria-pressed=")(true|false)"',
                    lambda m: m.group(1) + ("true" if m.group(2) == codigo else "false") + '"',
                    cuerpo)
    # Aviso de que la política de privacidad rige en español.
    if dic.get("pp_aviso"):
        cuerpo = reemplazar(cuerpo, r'<p class="pp-aviso" hidden></p>',
                            '<p class="pp-aviso">%s</p>' % html.escape(dic["pp_aviso"], quote=False))
    aviso = ("<!-- Archivo generado por tools/generar_idiomas.py a partir de index.html. "
             "No lo edites a mano: cambia index.html y vuelve a generarlo. -->\n")
    cab = cab.replace("<meta charset=\"utf-8\">\n", "<meta charset=\"utf-8\">\n" + aviso, 1)
    return cab + sep + cuerpo


def main():
    fuente = (RAIZ / "index.html").read_text(encoding="utf-8")
    i18n = leer_i18n(fuente)
    revisar = "--revisar" in sys.argv
    distintos = []
    for codigo in IDIOMAS:
        faltan = set()
        nuevo = generar(fuente, codigo, i18n[codigo], faltan)
        if faltan:
            print("Aviso (%s): sin traducción, queda en español: %s" % (codigo, ", ".join(sorted(faltan))),
                  file=sys.stderr)
        destino = RAIZ / codigo / "index.html"
        actual = destino.read_text(encoding="utf-8") if destino.exists() else None
        if actual == nuevo:
            continue
        distintos.append(str(destino.relative_to(RAIZ)))
        if not revisar:
            destino.parent.mkdir(exist_ok=True)
            destino.write_text(nuevo, encoding="utf-8")
    if revisar and distintos:
        print("Desactualizados: " + ", ".join(distintos))
        sys.exit(1)
    print(("Actualizados: " + ", ".join(distintos)) if distintos else "Todo al día.")


if __name__ == "__main__":
    main()
