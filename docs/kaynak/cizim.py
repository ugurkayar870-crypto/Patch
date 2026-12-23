# -*- coding: utf-8 -*-
"""Bağlama Synth belgeleri için ortak HTML ve SVG yardımcıları."""
import html
import math


def esc(s):
    return html.escape(str(s), quote=False)


# ------------------------------------------------------------------ HTML
CSS = """
@page { size: A4; margin: 14mm 13mm 15mm; }
* { box-sizing: border-box; }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 10.3pt; color:#111; line-height:1.45; margin:0; }
h1 { font-size: 23pt; margin: 0 0 4px; line-height:1.15; }
h2 { font-size: 14pt; margin: 4px 0 8px; padding: 6px 10px; background:#1f3b57; color:#fff; border-radius:5px; break-after: avoid; }
h2 .etiket { float:right; font-size:9.5pt; font-weight:normal; background:#fff; color:#1f3b57; border-radius:10px; padding:1px 9px; margin-top:2px; }
h3 { font-size: 11.6pt; margin: 14px 0 5px; color:#1f3b57; border-bottom: 2px solid #cfdbe7; padding-bottom:2px; break-after: avoid; }
p { margin: 4px 0 6px; }
ul { margin: 3px 0 6px; padding-left: 20px; }
li { margin: 2px 0; }
table { border-collapse: collapse; width:100%; margin: 5px 0 9px; break-inside: avoid; font-size: 9.8pt; }
th, td { border: 1px solid #9aa5b1; padding: 3px 6px; text-align:left; vertical-align: top; }
th { background:#e8eef4; }
tr { break-inside: avoid; }
code { background:#eef1f4; padding: 0 4px; border-radius:3px; font-family:"DejaVu Sans Mono", monospace; font-size:9.2pt; white-space: nowrap; }
pre { background:#f4f6f8; border:1px solid #d5dce3; border-radius:5px; padding:6px 10px; font-size:9.2pt; break-inside: avoid; }
.kutu { border-radius:5px; padding:6px 10px; margin: 8px 0; break-inside: avoid; }
.uyari { border:2px solid #c0392b; background:#fdecea; }
.not { border:1px solid #2e86c1; background:#eaf4fb; }
.neden { border-left:4px solid #8e44ad; background:#f5eefa; }
.beklenen { border:1px solid #27ae60; background:#eafaf1; }
.foto { border:1px dashed #b9770e; background:#fef5e7; }
.adim { display:flex; gap:8px; margin: 5px 0; break-inside: avoid; align-items:flex-start; }
.adim .k { flex: 0 0 13px; height: 13px; border: 1.5px solid #333; margin-top: 5px; border-radius:2px; }
.adim .no { flex: 0 0 25px; height: 25px; border-radius: 50%; background:#1f3b57; color:#fff; font-weight:bold; text-align:center; line-height:25px; font-size: 9.5pt; }
.adim .t { flex: 1; padding-top: 2px; }
.sayfa { break-before: page; }
figure { margin: 6px 0 10px; text-align:center; break-inside: avoid; }
figcaption { font-size: 9pt; color:#444; margin-top: 3px; }
svg text { font-family: "DejaVu Sans", Arial, sans-serif; }
.kucuk { font-size: 9pt; color:#444; }
.bos { display:inline-block; min-width: 70px; border-bottom: 1px solid #333; }
.yan { display:flex; gap: 12px; align-items:flex-start; }
.yan > div { flex: 1; }
.kapak { border: 2px solid #1f3b57; border-radius: 8px; padding: 18px 20px; margin-bottom: 12px; }
.ok { color:#1e7d32; font-weight:bold; } .su { color:#c77700; font-weight:bold; } .bek { color:#666; }
.sw { display:inline-block; width:16px; height:9px; border-radius:2px; vertical-align:middle; border:1px solid #555; margin-right:4px; }
.lejant td { font-size: 9pt; padding: 2px 5px; }
.asama { break-inside: avoid-page; }
.inspector { background:#2f2f2f; color:#eee; border-radius:6px; padding:6px 8px; font-size:9.5pt; break-inside: avoid; }
.inspector table { margin:4px 0 0; }
.inspector td { border:1px solid #555; color:#eee; padding:3px 6px; }
.inspector .btn { background:#5a5a5a; border-radius:3px; padding:0 6px; margin-right:6px; }
"""


def belge(baslik, govde):
    return ('<!doctype html><html lang="tr"><head><meta charset="utf-8">'
            f'<title>{esc(baslik)}</title><style>{CSS}</style></head><body>{govde}</body></html>')


def adim(no, metin):
    return (f'<div class="adim"><span class="k"></span><span class="no">{no}</span>'
            f'<div class="t">{metin}</div></div>')


def kutu(sinif, icerik, baslik=None):
    b = f'<b>{baslik}</b> ' if baslik else ''
    return f'<div class="kutu {sinif}">{b}{icerik}</div>'


def sekil(svg, yazi=None):
    y = f'<figcaption>{yazi}</figcaption>' if yazi else ''
    return f'<figure>{svg}{y}</figure>'


def tablo(basliklar, satirlar, sinif='', genislik=None):
    gen = ''
    if genislik:
        gen = '<colgroup>' + ''.join(f'<col style="width:{g}">' for g in genislik) + '</colgroup>'
    h = ''.join(f'<th>{b}</th>' for b in basliklar)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in s) + '</tr>' for s in satirlar)
    return f'<table class="{sinif}">{gen}<tr>{h}</tr>{r}</table>'


class Sayac:
    """Devre belgesindeki adımları baştan sona numaralar."""

    def __init__(self):
        self.n = 0
        self.ad = {}

    def __call__(self, metin, anahtar=None):
        self.n += 1
        if anahtar:
            self.ad[anahtar] = self.n
        return adim(self.n, metin)


# ------------------------------------------------------------------ SVG
def svg_ac(w, h, genislik='100%', ek=''):
    return f'<svg viewBox="0 0 {w} {h}" width="{genislik}" xmlns="http://www.w3.org/2000/svg" {ek}>'


def T(x, y, s, size=11, fill='#111', anchor='start', weight='normal', ek=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" {ek}>{esc(s)}</text>')


def R(x, y, w, h, fill='none', stroke='none', sw=1, rx=0, ek=''):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {ek}/>')


def L(x1, y1, x2, y2, stroke='#333', sw=1.5, ek=''):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}" {ek}/>')


def C(cx, cy, r, fill='none', stroke='none', sw=1, ek=''):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" {ek}/>')


def ok_tanimi(kimlik, renk='#333'):
    return (f'<defs><marker id="{kimlik}" markerWidth="9" markerHeight="9" refX="8" refY="4.5" '
            f'orient="auto"><path d="M0,0 L9,4.5 L0,9z" fill="{renk}"/></marker></defs>')


def ok(x1, y1, x2, y2, kimlik, renk='#333', sw=1.6):
    return L(x1, y1, x2, y2, renk, sw, f'marker-end="url(#{kimlik})"')


def rozet(x, y, n, fill='#e67e22', r=9, size=10):
    return (C(x, y, r, fill=fill, stroke='#fff', sw=1.5)
            + T(x, y + 3.6, n, size, '#fff', 'middle', 'bold'))


def toprak(x, y, renk='#111'):
    return (L(x - 12, y, x + 12, y, renk, 2) + L(x - 8, y + 5, x + 8, y + 5, renk, 2)
            + L(x - 4, y + 10, x + 4, y + 10, renk, 2))


BANT = dict(kahve='#7b4a1e', siyah='#151515', turuncu='#f08a1c',
            kirmizi='#d62c1a', altin='#c9a44c')


def direnc(p1, p2, bantlar, ofset=(0, 0), boy=None):
    """Breadboard'a takılmış direnç: iki bacak ucu ve gövde."""
    (x1, y1), (x2, y2) = p1, p2
    mx, my = (x1 + x2) / 2 + ofset[0], (y1 + y2) / 2 + ofset[1]
    d = math.hypot(x2 - x1, y2 - y1)
    lb = boy or min(30, max(16, d - 14))
    aci = math.atan2(y2 - y1, x2 - x1)
    ux, uy = math.cos(aci), math.sin(aci)
    bx1, by1 = mx - ux * lb / 2, my - uy * lb / 2
    bx2, by2 = mx + ux * lb / 2, my + uy * lb / 2
    s = L(x1, y1, bx1, by1, '#8d8d8d', 1.7) + L(bx2, by2, x2, y2, '#8d8d8d', 1.7)
    s += f'<g transform="translate({mx:.1f},{my:.1f}) rotate({math.degrees(aci):.1f})">'
    s += R(-lb / 2, -5, lb, 10, fill='#e9cf98', stroke='#a88a4e', sw=0.8, rx=4)
    n = len(bantlar)
    for k, b in enumerate(bantlar):
        bx = -lb / 2 + 3.5 + k * (lb - 9.5) / max(n - 1, 1)
        s += R(bx, -5, 2.6, 10, fill=BANT[b])
    s += '</g>'
    return s + C(x1, y1, 2.3, '#555') + C(x2, y2, 2.3, '#555')


def kablo(p1, p2, renk, c1=None, c2=None, w=3.6):
    """Breadboard'daki jumper kablo (iki ucu ve kavisli gövdesi)."""
    (x1, y1), (x2, y2) = p1, p2
    c1 = c1 or (x1, y1 - 25)
    c2 = c2 or (x2, y2 - 25)
    d = (f'M{x1:.1f},{y1:.1f} C{c1[0]:.1f},{c1[1]:.1f} '
         f'{c2[0]:.1f},{c2[1]:.1f} {x2:.1f},{y2:.1f}')
    kenar = '#9a9a9a' if renk in ('#1b1b1b', '#222') else '#2b2b2b'
    return (f'<path d="{d}" stroke="{kenar}" stroke-width="{w + 1.8}" fill="none" '
            f'stroke-linecap="round" opacity="0.6"/>'
            f'<path d="{d}" stroke="{renk}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
            + C(x1, y1, 3, '#222') + C(x2, y2, 3, '#222'))


# ------------------------------------------------------------------ Max yaması çizimi
GEN_SARI = '#f0c35a'
TEMA_RENK = {1: '#4aa3ff', 2: '#ff9f43', 3: '#2ecc71', 4: '#c084fc'}


class Yama:
    """Max/gen~ yamasına benzeyen çizim: kutular, girişler/çıkışlar ve kablolar."""

    def __init__(self, gen=True, kenar=14):
        self.gen = gen
        self.B = {}
        self.sira = []
        self.K = []
        self.N = []
        self.kenar = kenar

    def kutu(self, k, x, y, yazi, nin=1, nout=1, tur='obj', w=None, yeni=False, eski=False, tema=None,
             hayalet=False):
        if w is None:
            if tur in ('num', 'flo'):
                w = 58
            elif tur == 'ezdac':
                w = 44
            elif tur == 'tog':
                w = 22
            elif tur == 'msg':
                w = max(30, round(7.2 * len(yazi) + 14))
            else:
                w = max(36, round(7.2 * len(yazi) + 14))
        h = 44 if tur == 'ezdac' else 22
        self.B[k] = dict(x=x, y=y, w=w, h=h, yazi=yazi, nin=nin, nout=nout, tur=tur,
                         yeni=yeni, eski=eski, tema=tema, hayalet=hayalet)
        self.sira.append(k)

    def _port(self, b, i, n):
        if n <= 1:
            return b['x'] + 4.5
        return b['x'] + i * (b['w'] - 9) / (n - 1) + 4.5

    def giris(self, k, i):
        b = self.B[k]
        return self._port(b, i, b['nin']), b['y']

    def cikis(self, k, i):
        b = self.B[k]
        return self._port(b, i, b['nout']), b['y'] + b['h']

    def kablo(self, a, ao, b, bi, sinyal=False, via=(), yeni=False, eski=False, sil=False):
        self.K.append((a, ao, b, bi, sinyal, tuple(via), yeni, eski, sil))

    def not_(self, x, y, yazi, size=10, fill='#9fd3ff', anchor='start'):
        self.N.append((x, y, yazi, size, fill, anchor))

    def ciz(self, tema_renk=False, genislik=None, olcek=1.0):
        xs, ys = [], []
        for b in self.B.values():
            xs += [b['x'], b['x'] + b['w']]
            ys += [b['y'], b['y'] + b['h']]
        for k in self.K:
            for vx, vy in k[5]:
                xs.append(vx)
                ys.append(vy)
        for (x, y, yazi, size, _, anchor) in self.N:
            uz = 0.62 * size * len(yazi)
            if anchor == 'start':
                xs += [x, x + uz]
            elif anchor == 'end':
                xs += [x - uz, x]
            else:
                xs += [x - uz / 2, x + uz / 2]
            ys += [y - size, y + 3]
        x0, y0 = min(xs) - self.kenar, min(ys) - self.kenar
        x1, y1 = max(xs) + self.kenar, max(ys) + self.kenar
        w, h = x1 - x0, y1 - y0
        gen = genislik or f'{w * olcek:.0f}'
        o = [f'<svg viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" width="{gen}" '
             f'xmlns="http://www.w3.org/2000/svg">']
        o.append(R(x0, y0, w, h, fill='#3a3a3a', rx=8))
        # kablolar
        for (a, ao, b, bi, sinyal, via, yeni, eski, sil) in self.K:
            p = [self.cikis(a, ao)] + list(via) + [self.giris(b, bi)]
            d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in p)
            if sil:
                # silinecek kablo: kırmızı kesik çizgi ve ortasında ✗
                o.append(f'<path d="{d}" stroke="#ff5a5a" stroke-width="2.6" fill="none" '
                         f'stroke-dasharray="6 4" stroke-linejoin="round"/>')
                if len(p) == 2:
                    mx, my = (p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2
                else:
                    mx, my = p[len(p) // 2]
                o.append(C(mx, my, 9, fill='#3a3a3a', stroke='#ff5a5a', sw=1.5))
                o.append(T(mx, my + 5, '✗', 14, '#ff5a5a', 'middle', 'bold'))
                continue
            op = ' opacity="0.45"' if eski else ''
            if yeni:
                o.append(f'<path d="{d}" stroke="#6ee87a" stroke-width="6" fill="none" '
                         f'opacity="0.35" stroke-linejoin="round"/>')
            if sinyal:
                o.append(f'<path d="{d}" stroke="#1d1d1d" stroke-width="3.4" fill="none"{op} '
                         f'stroke-linejoin="round"/>')
                o.append(f'<path d="{d}" stroke="#e9cf4f" stroke-width="3.4" fill="none" '
                         f'stroke-dasharray="5 4"{op} stroke-linejoin="round"/>')
            else:
                renk = '#6ee87a' if yeni else '#a9a9a9'
                o.append(f'<path d="{d}" stroke="{renk}" stroke-width="{2.4 if yeni else 2}" '
                         f'fill="none"{op} stroke-linejoin="round"/>')
        # kutular
        for k in self.sira:
            b = self.B[k]
            x, y, w_, h_ = b['x'], b['y'], b['w'], b['h']
            tur = b['tur']
            if b.get('hayalet'):
                # eski yerini gösteren kesik çizgili kutu (taşınan nesne)
                o.append(R(x, y, w_, h_, fill='none', stroke='#9a9a9a', sw=1.4, rx=2,
                           ek='stroke-dasharray="4 3"'))
                o.append(T(x + 6, y + 15.5, b['yazi'], 12, '#9a9a9a'))
                continue
            o.append('<g opacity="0.5">' if b['eski'] else '<g>')
            if tur == 'comment':
                o.append(T(x, y + 15, b['yazi'], 11, '#dcdcdc'))
                o.append('</g>')
                continue
            dolgu = {'obj': '#262626', 'msg': '#5b5b5b', 'num': '#262626', 'flo': '#262626',
                     'ezdac': '#2f2f2f', 'tog': '#262626'}[tur]
            cizgi, kal = '#6a6a6a', 1
            if b['yeni']:
                cizgi, kal = '#6ee87a', 2.4
            if tema_renk and b['tema']:
                cizgi, kal = TEMA_RENK[b['tema']], 2.2
            o.append(R(x, y, w_, h_, fill=dolgu, stroke=cizgi, sw=kal, rx=4 if tur == 'msg' else 2))
            for i in range(b['nin']):
                px = self._port(b, i, b['nin'])
                o.append(R(px - 4.5, y, 9, 3, fill='#bdbdbd'))
            for i in range(b['nout']):
                px = self._port(b, i, b['nout'])
                o.append(R(px - 4.5, y + h_ - 3, 9, 3, fill='#bdbdbd'))
            if tur == 'obj':
                parcalar = b['yazi'].split(' ')
                ts = []
                for i, t in enumerate(parcalar):
                    if i == 0:
                        renk = GEN_SARI if self.gen else '#ffffff'
                    elif t.startswith('@'):
                        renk = '#8fb5ff'
                    else:
                        renk = '#f2f2f2'
                    ara = ' ' if i < len(parcalar) - 1 else ''
                    ts.append(f'<tspan fill="{renk}">{esc(t + ara)}</tspan>')
                o.append(f'<text x="{x + 6:.1f}" y="{y + 15.5:.1f}" font-size="12" '
                         f'style="white-space:pre">{"".join(ts)}</text>')
            elif tur == 'msg':
                o.append(T(x + 6, y + 15.5, b['yazi'], 12, '#ffffff'))
            elif tur in ('num', 'flo'):
                o.append(f'<path d="M{x + 4},{y + 6} L{x + 10},{y + 11} L{x + 4},{y + 16}z" fill="#c8c8c8"/>')
                o.append(T(x + 14, y + 15.5, b['yazi'], 12, '#ffffff'))
            elif tur == 'tog':
                o.append(L(x + 6, y + 6, x + w_ - 6, y + h_ - 6, '#d0d0d0', 2)
                         + L(x + w_ - 6, y + 6, x + 6, y + h_ - 6, '#d0d0d0', 2))
            elif tur == 'ezdac':
                cx, cy = x + 22, y + 22
                o.append(f'<path d="M{cx - 10},{cy - 5} L{cx - 4},{cy - 5} L{cx + 3},{cy - 11} '
                         f'L{cx + 3},{cy + 11} L{cx - 4},{cy + 5} L{cx - 10},{cy + 5}z" fill="#cfcfcf"/>')
                o.append(f'<path d="M{cx + 7},{cy - 6} Q{cx + 12},{cy} {cx + 7},{cy + 6}" '
                         f'stroke="#cfcfcf" stroke-width="2" fill="none"/>')
                o.append(f'<path d="M{cx + 10},{cy - 10} Q{cx + 18},{cy} {cx + 10},{cy + 10}" '
                         f'stroke="#cfcfcf" stroke-width="2" fill="none"/>')
            o.append('</g>')
        for (x, y, yazi, size, fill, anchor) in self.N:
            o.append(T(x, y, yazi, size, fill, anchor))
        o.append('</svg>')
        return ''.join(o)
