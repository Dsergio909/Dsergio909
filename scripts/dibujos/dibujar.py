"""Dibuja las dos figuras del perfil (los días de un pedido y las tareas a mano) en español y en inglés.

Cada una sale en cuatro archivos dentro de assets/: claro y -osc (columna ancha), -med (tableta o media
pantalla) y -cel (teléfono). -med y -cel llevan el claro y el oscuro adentro.
Mete en cada SVG solo las letras que usa (IBM Plex Sans, licencia OFL), así se ve igual en todas partes,
y se detiene si un texto se sale del dibujo o se encima con otro.

Uso: python scripts/dibujos/dibujar.py [carpeta de salida]      Necesita: fonttools
"""
import base64
import io
import os
import re
import sys

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', '..', 'assets')
LETRA = os.path.join(AQUI, 'letra', 'IBMPlexSans.ttf')
FAMILIA = "Plex, 'Segoe UI', Helvetica, Arial, sans-serif"

# Tinta = lo normal, gris = lo que acompaña, rojo = SOLO lo que salió mal.
CLARO = dict(tinta='#1f2328', suave='#59636e', fuera='#4b5560', gris='#c4ccd4', sobre='#ffffff', sobregris='#1f2328', rojo='#cf222e', linea='#818b98', raya='#a3adb8')
OSCURO = dict(tinta='#f0f6fc', suave='#9198a1', fuera='#adb5be', gris='#4a525c', sobre='#0d1117', sobregris='#f0f6fc', rojo='#ff6a69', linea='#6e7681', raya='#69717b')

# Días: olist-logistica-sql/salidas/r_etapas.csv. Tareas: embudo-admision-crm/proceso/comparacion.md (nombres acortados).
A_TIEMPO, TARDE = (3.0, 8.0), (6.0, 27.9)
TEXTOS = {
    '': dict(
        coma=True, a_tiempo='Llegó a tiempo', tarde='Llegó tarde', promedio='{} días en promedio',
        despacho='despacho', transporte='transportadora', dia='día {:.0f}: el pedido a tiempo ya llegó',
        fuera=['copiar los datos a Excel', 'revisar si ya estaba', 'actualizar la fila', 'pedir lo que falta', 'completar la fila', 'revisar los cupos', 'avisar que no hay cupo', 'anotar el resultado'],
        sigue=['escribir para agendar', 'agendar la entrevista', 'entrevistar', 'decidir la admisión', 'comunicar la decisión'],
        nueva=['revisar lo dudoso'], nueva_en_dos=['revisar lo', 'dudoso'],
        grupos=('Ya no se hacen a mano', 'Siguen a mano', 'Nueva'), a_mano='{}: {} a mano', antes='Antes', ahora='Ahora'),
    '-en': dict(
        coma=False, a_tiempo='Arrived on time', tarde='Arrived late', promedio='{} days on average',
        despacho='handling', transporte='carrier', dia='day {:.0f}: the on-time order has arrived',
        fuera=['copy the data to Excel', 'check for duplicates', 'update the row', 'ask for missing info', 'complete the row', 'check for open spots', 'say there are no spots', 'record the result'],
        sigue=['email to set a time', 'book the interview', 'hold the interview', 'decide on admission', 'share the decision'],
        nueva=['review unclear cases'], nueva_en_dos=['review', 'unclear cases'],
        grupos=('No longer done by hand', 'Still done by hand', 'New'), a_mano='{}: {} by hand', antes='Before', ahora='Now'),
}

_pesos, _medidas = {}, {}


def con_peso(peso):
    """La letra fijada en ese peso. Se prepara una sola vez: es lo que más demora."""
    if peso not in _pesos:
        b = io.BytesIO()
        instancer.instantiateVariableFont(TTFont(LETRA, recalcTimestamp=False), {'wght': peso, 'wdth': 100}).save(b)
        _pesos[peso] = b.getvalue()
    return TTFont(io.BytesIO(_pesos[peso]), recalcTimestamp=False)


def ancho(texto, tam, peso=400):
    """Ancho real del texto en px, medido con la letra."""
    if peso not in _medidas:
        f = con_peso(peso)
        _medidas[peso] = (f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm)
    mapa, avances, unidad = _medidas[peso]
    return sum(avances[mapa[ord(x)]][0] for x in texto) / unidad * tam


def letra_incrustada(peso, letras):
    f = con_peso(peso)
    o = subset.Options()
    o.flavor, o.layout_features, o.hinting, o.name_IDs, o.notdef_outline = 'woff', ['kern', 'liga', 'tnum'], False, [], False
    s = subset.Subsetter(o)
    s.populate(unicodes=[ord(c) for c in letras])
    s.subset(f)
    f.flavor = 'woff'
    b = io.BytesIO()
    f.save(b)
    return f"@font-face{{font-family:Plex;font-weight:{peso};src:url(data:font/woff;base64,{base64.b64encode(b.getvalue()).decode()}) format('woff')}}"


class Lienzo:
    """colores = CLARO u OSCURO (fijos) o None (-med y -cel: los colores van en CSS y cambian con el tema)."""

    def __init__(self, ancho_, alto, colores):
        self.W, self.H, self.k, self.o, self.cajas, self.letras = ancho_, alto, colores, [], [], {}

    def color(self, n, p='fill'):
        return f'{p}="{self.k[n]}"' if self.k else f'class="{p[0]}-{n}"'

    def texto(self, x, y, t, tam, col='tinta', peso=400, a='start'):
        an = ancho(t, tam, peso)
        x0 = x - {'start': 0, 'middle': an / 2, 'end': an}[a]
        self.cajas.append((x0, y - tam * .72, x0 + an, y + tam * .2, t))
        self.letras.setdefault(peso, set()).update(t)
        t = t.replace('&', '&amp;').replace('<', '&lt;')
        self.o.append(f'<text font-family="{FAMILIA}" x="{x:.1f}" y="{y:.1f}" font-size="{tam}" font-weight="{peso}" text-anchor="{a}" {self.color(col)}>{t}</text>')

    def barra(self, x, y, w, h, col):
        self.o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" {self.color(col)}/>')

    def linea(self, x1, y1, x2, y2, col, g=1):
        self.o.append(f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}" fill="none" stroke-width="{g}" {self.color(col, "stroke")}/>')

    def revisar(self, nombre):
        malos = [f'se sale: {c[4]}' for c in self.cajas if c[0] < -.5 or c[2] > self.W + .5 or c[1] < 0 or c[3] > self.H]
        malos += [f'se enciman: {a[4]} / {b[4]}' for i, a in enumerate(self.cajas) for b in self.cajas[i + 1:]
                  if min(a[2], b[2]) - max(a[0], b[0]) > 1 and min(a[3], b[3]) - max(a[1], b[1]) > 1]
        if malos:
            sys.exit(f'{nombre}: ' + '; '.join(malos))

    def guardar(self, nombre):
        self.revisar(nombre)
        fondo = ''
        if not self.k:
            reglas = lambda k: ''.join(f'.f-{n}{{fill:{v}}}.s-{n}{{stroke:{v}}}' for n, v in k.items())
            fondo = f'<style>.fondo{{fill:#fff}}{reglas(CLARO)}@media (prefers-color-scheme:dark){{.fondo{{fill:#0d1117}}{reglas(OSCURO)}}}</style><rect class="fondo" width="{self.W}" height="{self.H}"/>'
        caras = ''.join(letra_incrustada(p, sorted({c for c in cs if c.strip()} | {' '})) for p, cs in sorted(self.letras.items()))
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}"><style>{caras}</style>{fondo}' + ''.join(self.o) + '</svg>'
        with open(os.path.join(SALIDA, nombre + '.svg'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(svg)


def pedido(T, k, modo):
    """Las dos barras a la misma escala de días. En teléfono cada rótulo lleva un cuadrito del color de su tramo, porque los tramos de la barra corta son más angostos que la palabra."""
    num = lambda v: f'{v:.1f}'.replace('.', ',') if T['coma'] else f'{v:.1f}'
    total = lambda d: T['promedio'].format(num(sum(d)))
    largo, normal = sum(TARDE), sum(A_TIEMPO)
    if modo == 'cel':
        L = Lienzo(308, 191, k); X = lambda d: 308 * d / largo; h = 40
        for y, nombre, dias, malo in ((14, T['a_tiempo'], A_TIEMPO, 0), (118, T['tarde'], TARDE, 1)):
            d, tr = dias; b = y + 10
            L.texto(0, y, nombre, 15, peso=600); L.texto(308, y, total(dias), 15, a='end')
            L.barra(0, b, X(d) - 1, h, 'tinta'); L.barra(X(d), b, X(tr), h, 'rojo' if malo else 'gris')
            L.texto((X(d) - 1) / 2, b + 24.5, num(d), 13, 'sobre', 600, 'middle')
            L.texto(X(d) + 10, b + 27.5, num(tr), 22, 'sobre' if malo else 'sobregris', 700)
            q = b + h + 9; x2 = 16 + ancho(T['despacho'], 13) + 16
            L.barra(0, q, 11, 11, 'tinta'); L.texto(16, q + 10, T['despacho'], 13, 'suave')
            L.barra(x2, q, 11, 11, 'rojo' if malo else 'gris'); L.texto(x2 + 16, q + 10, T['transporte'], 13, 'rojo' if malo else 'suave', 600 if malo else 400)
        return L
    # En -med las barras usan todo el ancho y el total sube al renglón del nombre
    med = modo == 'med'; h = 38; W = 540 if med else 846; margen = 24 if med else 12
    escala = 540 / largo if med else (846 - 10 - ancho(total(TARDE), 15) - 1) / largo
    L = Lienzo(W, 184, k); X = lambda d: 540 * d / largo if med else d * escala
    for y, nombre, dias, malo in ((14, T['a_tiempo'], A_TIEMPO, 0), (111, T['tarde'], TARDE, 1)):
        d, tr = dias; b = y + 11
        L.texto(0, y, nombre, 15, peso=600)
        if med: L.texto(540, y, total(dias), 15, a='end')
        L.barra(0, b, X(d) - 1, h, 'tinta'); L.barra(X(d), b, X(tr), h, 'rojo' if malo else 'gris')
        L.texto(10, b + 24.5, num(d), 15, 'sobre', 600); L.texto(X(d) + margen, b + 27.5, num(tr), 24, 'sobre' if malo else 'sobregris', 700)
        if not med: L.texto(X(d + tr) + 10, b + 24.5, total(dias), 15)
        L.texto(0, b + h + 18, T['despacho'], 13, 'suave'); L.texto(X(d) + margen, b + h + 18, T['transporte'], 13, 'rojo' if malo else 'suave', 600 if malo else 400)
    L.linea(X(normal), 25 + h, X(normal), 122, 'linea'); L.texto(X(normal) + 10, 25 + h + 18 if med else 111, T['dia'].format(normal), 13, 'suave')
    return L


def tachada(L, x, y, t, s):
    L.linea(x - 1 if x else 0, y - s * .31, min(x + ancho(t, s) + 1, L.W), y - s * .31, 'raya'); L.texto(x, y, t, s, 'fuera')


def lista(L, x, y, renglon, s, grupo, filas, x2=0, tachar=False):
    """Escribe el grupo hacia abajo; si no cabe en «filas», sigue en una segunda columna (x2)."""
    for i, t in enumerate(grupo):
        px, py = x2 if i >= filas else x, y + i % filas * renglon
        tachada(L, px, py, t, s) if tachar else L.texto(px, py, t, s)


def abraza(L, x1, x2, y, d):
    """Raya fina con las dos puntas dobladas hacia los grupos que suma."""
    L.linea(x1 + .5, y, x2 - .5, y, 'linea'); L.linea(x1 + .5, y, x1 + .5, y + d, 'linea'); L.linea(x2 - .5, y, x2 - .5, y + d, 'linea')


def tareas(T, k, modo):
    """Tres grupos sin repetir: antes = las tachadas + las que siguen; ahora = las que siguen + la nueva."""
    FUERA, SIGUE, NUEVA = T['fuera'], T['sigue'], T['nueva']
    a, b, c = len(FUERA), len(SIGUE), len(NUEVA)
    assert (a, b, c) == (8, 5, 1)
    G8, G5, G1 = (f'{n}: {q}' for n, q in zip(T['grupos'], (a, b, c)))
    mx = lambda g, s: max(ancho(t, s) for t in g)
    if modo == 'cel':
        s, r = 14, 22; L = Lienzo(308, 300, k); x2 = 308 - mx(FUERA[4:] + NUEVA, s); y = 14
        L.texto(0, y, G8, 15, peso=600); y += 24; lista(L, 0, y, r, s, FUERA, 4, x2, True); y += 3 * r + 32
        L.texto(0, y, G5, 15, peso=600); y += 24; lista(L, 0, y, r, s, SIGUE, 3, x2); y += 2 * r + 32
        L.texto(0, y, G1, 15, peso=600); L.texto(x2, y, NUEVA[0], s); y += 14.5
        L.linea(0, y, 308, y, 'linea'); y += 21
        L.texto(0, y, f"{T['antes']}: {a} + {b} = {a + b}", 15, peso=600); L.texto(x2, y, f"{T['ahora']}: {b} + {c} = {b + c}", 15, peso=600); L.H = round(y + 6)
        return L
    if modo == 'med': L, s, r, filas, dentro, nueva = Lienzo(560, 200, k), 14, 22, 5, 16, T['nueva_en_dos']; en2 = False
    else: L, s, r, filas, dentro, nueva = Lienzo(846, 180, k), 15, 23, 3, 22, NUEVA; en2 = True
    a2 = mx(FUERA[:4], s) + dentro; an8 = max(a2 + mx(FUERA[4:], s), ancho(G8, 15, 600)); b2 = mx(SIGUE[:3], s) + dentro
    an5 = max(b2 + mx(SIGUE[3:], s) if en2 else mx(SIGUE, s), ancho(G5, 15, 600)); an1 = max(mx(nueva, s), ancho(G1, 15, 600))
    e = (L.W - an8 - an5 - an1) / 2; x5 = an8 + e; x1 = L.W - an1  # el mismo aire entre los tres grupos
    L.texto(0, 14, T['a_mano'].format(T['antes'], a + b), 15, peso=600); abraza(L, 0, x5 + an5, 24.5, 6); y = 49
    for x, t in ((0, G8), (x5, G5), (x1, G1)): L.texto(x, y, t, 15, peso=600)
    y += 24; lista(L, 0, y, r, s, FUERA, 4, a2, True); lista(L, x5, y, r, s, SIGUE, filas, x5 + b2)
    for i, t in enumerate(nueva): L.texto(x1, y + i * 18, t, s)
    y = round(y + (max(filas, 4) - 1) * r + 16) + .5; abraza(L, x5, L.W, y, -6); L.texto(x5, y + 20, T['a_mano'].format(T['ahora'], b + c), 15, peso=600); L.H = round(y + 26)
    return L


if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    for idioma, T in TEXTOS.items():
        for nombre, dibujo in (('pedido', pedido), ('tareas', tareas)):
            for colores, sufijo in ((CLARO, ''), (OSCURO, '-osc'), (None, '-med'), (None, '-cel')):
                L = dibujo(T, colores, sufijo[1:]); L.guardar(nombre + idioma + sufijo)
                print(f'{nombre}{idioma}{sufijo}.svg', f'{L.W} x {L.H}')
