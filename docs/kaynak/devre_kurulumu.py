# -*- coding: utf-8 -*-
"""Devre kurulumu belgesi (sil baştan, adım adım)."""
from cizim import (belge, adim, kutu, sekil, tablo, Sayac, svg_ac, T, R, L, C,
                   ok_tanimi, ok, rozet, toprak, direnc, kablo)

# ------------------------------------------------------------------ şekiller


def svg_pin_header():
    o = [svg_ac(700, 215), ok_tanimi('okph')]
    # DÜZ pin (yandan)
    o.append(R(20, 8, 300, 200, fill='#eef8ee', stroke='#27ae60', sw=2, rx=10))
    o.append(T(170, 32, 'DÜZ pin  ✓  bize lazım olan', 14, '#1e7d32', 'middle', 'bold'))
    o.append(R(150, 105, 40, 22, fill='#1b1b1b', rx=2))
    o.append(R(167, 70, 6, 125, fill='#d4af37'))
    o.append(ok(240, 80, 178, 80, 'okph'))
    o.append(T(244, 84, 'kısa uç → Teensy', 11, '#222'))
    o.append(ok(240, 175, 178, 175, 'okph'))
    o.append(T(244, 172, 'uzun uç →', 11, '#222'))
    o.append(T(244, 186, 'breadboard', 11, '#222'))
    o.append(T(100, 120, 'plastik', 11, '#222', 'end'))
    o.append(ok(104, 116, 146, 116, 'okph'))
    # AÇILI pin
    o.append(R(380, 8, 300, 200, fill='#fdecea', stroke='#c0392b', sw=2, rx=10))
    o.append(T(530, 32, 'AÇILI (90°) pin  ✗  uygun değil', 14, '#c0392b', 'middle', 'bold'))
    o.append(R(510, 105, 40, 22, fill='#1b1b1b', rx=2))
    o.append(R(527, 105, 6, 90, fill='#d4af37'))
    o.append(f'<path d="M530,108 L530,78 Q530,70 538,70 L620,70" stroke="#d4af37" stroke-width="6" fill="none"/>')
    o.append(T(530, 222 - 30, 'pin yana bükülü', 11, '#222', 'middle'))
    o.append('</svg>')
    return ''.join(o)


def svg_direnc_kond():
    o = [svg_ac(700, 160)]

    def rez(y, bantlar, yazi):
        s = L(20, y, 200, y, '#8d8d8d', 2)
        s += R(70, y - 12, 80, 24, fill='#e9cf98', stroke='#a88a4e', sw=1, rx=10)
        for k, bx in enumerate((82, 96, 110, 134)):
            s += R(bx, y - 12, 7, 24, fill={'kahve': '#7b4a1e', 'siyah': '#151515', 'turuncu': '#f08a1c',
                                             'kirmizi': '#d62c1a', 'altin': '#c9a44c'}[bantlar[k]])
        s += T(215, y + 4, yazi, 12, '#111', 'start', 'bold')
        return s

    o.append(rez(40, ['kahve', 'siyah', 'turuncu', 'altin'], '10 kΩ'))
    o.append(rez(105, ['kahve', 'siyah', 'kirmizi', 'altin'], '1 kΩ'))
    # kondansatör
    o.append(R(470, 18, 56, 76, fill='#2b4c9b', stroke='#1b3266', sw=1, rx=12))
    o.append(R(470, 18, 16, 76, fill='#cfd8ea', rx=6))
    for yy in (34, 52, 70):
        o.append(T(478, yy + 4, '−', 12, '#1b3266', 'middle', 'bold'))
    o.append(T(506, 60, '10µF', 10, '#fff', 'middle', 'bold'))
    o.append(L(480, 94, 480, 125, '#8d8d8d', 2.5))
    o.append(L(514, 94, 514, 150, '#8d8d8d', 2.5))
    o.append(T(470, 140, '−  kısa bacak', 11.5, '#111', 'end', 'bold'))
    o.append(T(470, 154, '(şeritli taraf)', 10, '#444', 'end'))
    o.append(T(524, 146, '+  uzun bacak', 11.5, '#111', 'start', 'bold'))
    o.append('</svg>')
    return ''.join(o)


def svg_usb_olcum():
    o = [svg_ac(700, 215)]
    o.append(R(18, 60, 100, 84, fill='#f2f2f2', stroke='#888', sw=1.5, rx=10))
    o.append(T(68, 96, '5V USB', 12, '#333', 'middle', 'bold'))
    o.append(T(68, 112, 'adaptör', 11, '#333', 'middle'))
    o.append(R(110, 90, 10, 26, fill='#555'))
    o.append(R(120, 88, 38, 30, fill='#bdbdbd', stroke='#666', rx=3))
    o.append(T(139, 136, 'erkek uç', 10, '#444', 'middle'))
    o.append(L(158, 103, 300, 103, '#333', 9))
    renkler = [('#d32f2f', 'kırmızı', 48), ('#f4f4f4', 'beyaz', 80), ('#27ae60', 'yeşil', 112), ('#1b1b1b', 'siyah', 144)]
    for renk, ad, y in renkler:
        o.append(f'<path d="M300,103 Q325,{y} 350,{y}" stroke="#555" stroke-width="6" fill="none"/>')
        o.append(f'<path d="M300,103 Q325,{y} 350,{y}" stroke="{renk}" stroke-width="4" fill="none"/>')
        o.append(L(350, y, 364, y, '#c87533', 3))
        o.append(T(372, y + 4, ad, 11, '#222'))
    # multimetre
    o.append(R(520, 14, 160, 190, fill='#f1c40f', stroke='#b7950b', sw=2, rx=14))
    o.append(R(536, 30, 128, 50, fill='#cfe8cf', stroke='#7a9a7a', rx=4))
    o.append(T(600, 66, '+5.0 V', 24, '#1b1b1b', 'middle', 'bold'))
    o.append(C(600, 128, 28, fill='#333'))
    o.append(T(600, 132, 'V⎓ 20', 10, '#fff', 'middle', 'bold'))
    o.append(C(560, 182, 7, fill='#111'))
    o.append(C(640, 182, 7, fill='#c0392b'))
    o.append('<path d="M640,182 C600,230 420,40 366,48" stroke="#c0392b" stroke-width="2.5" fill="none"/>')
    o.append('<path d="M560,182 C520,230 420,150 366,144" stroke="#111" stroke-width="2.5" fill="none"/>')
    o.append(T(470, 30, 'kırmızı prob', 10, '#c0392b', 'middle'))
    o.append(T(470, 200, 'siyah prob', 10, '#111', 'middle'))
    o.append('</svg>')
    return ''.join(o)


def svg_jak():
    o = [svg_ac(700, 175), ok_tanimi('okjk')]
    # kesik uç
    o.append(L(40, 90, 150, 90, '#222', 12))
    o.append(L(20, 84, 42, 84, '#c0392b', 4))
    o.append(L(20, 97, 42, 97, '#9a9a9a', 4, 'stroke-dasharray="2 2"'))
    o.append(T(14, 76, 'iç tel', 10, '#c0392b', 'start'))
    o.append(T(14, 116, 'örgü', 10, '#666', 'start'))
    # fiş
    o.append(R(150, 70, 110, 40, fill='#1b1b1b', rx=8))
    o.append(R(260, 78, 210, 24, fill='#c8c8c8', stroke='#888'))
    o.append(R(470, 78, 9, 24, fill='#1b1b1b'))
    o.append(f'<path d="M479,78 L505,78 Q522,90 505,102 L479,102z" fill="#c8c8c8" stroke="#888"/>')
    o.append(ok(560, 40, 505, 80, 'okjk'))
    o.append(T(565, 36, 'UÇ (tip) = ses', 12, '#111', 'start', 'bold'))
    o.append(ok(330, 150, 360, 104, 'okjk'))
    o.append(T(210, 166, 'GÖVDE (sleeve) = toprak (GND)', 12, '#111', 'start', 'bold'))
    o.append('</svg>')
    return ''.join(o)


def svg_bb_kurallar():
    o = [svg_ac(700, 205)]
    X = dict(a=96, b=116, c=136, d=156, e=176, f=236, g=256, h=276, i=296, j=316)
    def Y(r): return 52 + (r - 1) * 22
    o.append(R(10, 14, 352, 180, fill='#f5f4ef', stroke='#c4c3bb', sw=1.5, rx=10))
    o.append(R(188, 18, 36, 172, fill='#e4e3dc'))
    o.append(R(46, 22, 18, 166, fill='#cfe0fb', rx=4))
    o.append(R(X['a'] - 9, Y(3) - 9, 98, 18, fill='#ffe36b', rx=9))
    o.append(R(X['f'] - 9, Y(3) - 9, 98, 18, fill='#b9e8b9', rx=9))
    for x, col in ((21, '#d33'), (67, '#2a6fd6')):
        o.append(L(x, 22, x, 188, col, 2))
    for r in range(1, 7):
        y = Y(r)
        for x in X.values():
            o.append(R(x - 3, y - 3, 6, 6, fill='#3f3f3f'))
        for x in (34, 55):
            o.append(R(x - 3, y - 3, 6, 6, fill='#3f3f3f'))
        o.append(T(80, y + 4, str(r), 9, '#777', 'middle'))
    for c, x in X.items():
        o.append(T(x, 36, c, 10, '#555', 'middle'))
    o.append(T(34, 36, '+', 12, '#d33', 'middle', 'bold'))
    o.append(T(55, 36, '−', 12, '#2a6fd6', 'middle', 'bold'))
    o.append(T(206, 120, 'oluk', 10, '#888', 'middle'))
    # açıklamalar
    o.append(R(390, 24, 14, 14, fill='#ffe36b', rx=3))
    o.append(T(412, 36, 'Sarı: 3. sıra, a–e. Bu 5 delik içeriden', 11.5))
    o.append(T(412, 52, 'birbirine bağlı.', 11.5))
    o.append(R(390, 72, 14, 14, fill='#b9e8b9', rx=3))
    o.append(T(412, 84, 'Yeşil: 3. sıra, f–j. Kendi aralarında', 11.5))
    o.append(T(412, 100, 'bağlı, ama sarıyla bağlantısı YOK.', 11.5))
    o.append(R(390, 120, 14, 14, fill='#cfe0fb', rx=3))
    o.append(T(412, 132, 'Mavi şerit: − rayı. Yukarıdan aşağıya', 11.5))
    o.append(T(412, 148, 'boydan boya bağlı. + rayı da öyle.', 11.5))
    o.append(T(412, 176, 'Senin breadboard\'unda solda: kırmızı (+)', 11.5, '#444'))
    o.append(T(412, 192, 'dışta, mavi (−) içte.', 11.5, '#444'))
    o.append('</svg>')
    return ''.join(o)


SOL = ['GND', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '3.3V',
       '24', '25', '26', '27', '28', '29', '30', '31', '32']
SAG = ['VIN', 'GND', '3.3V', '23', '22', '21', '20', '19', '18', '17', '16', '15', '14', '13', 'GND',
       '41', '40', '39', '38', '37', '36', '35', '34', '33']


def _pin_renk(taraf, ad):
    if ad == 'GND':
        return '#222', 'GND'
    if taraf == 'L' and ad == '3.3V':
        return '#d63a2f', '3.3V'
    if ad == 'VIN':
        return '#e67e22', 'VIN (5V)'
    if ad in ('7', '20', '21'):
        return '#8e44ad', ad
    if ad == '16':
        return '#c99700', '16 (A2)'
    if ad in ('2', '3', '4', '5'):
        return '#138d75', ad
    if ad == '13':
        return '#27ae60', '13 (LED)'
    return None, ad


def _etiket(x, y, s, renk, anchor):
    if renk is None:
        return T(x, y, s, 10.5, '#444', anchor)
    w = 6.8 * len(s) + 12
    sx = x - w if anchor == 'end' else x
    return R(sx, y - 11, w, 14.5, fill=renk, rx=7) + T(sx + w / 2, y, s, 10, '#fff', 'middle', 'bold')


def svg_teensy_pin():
    o = ['<svg viewBox="104 0 412 540" width="372" xmlns="http://www.w3.org/2000/svg">']
    p, x0, bw, y0 = 17, 250, 140, 84
    lx, rx = x0 + 10, x0 + bw - 10
    def Y(k): return y0 + 8.5 + (k - 1) * p
    cx = x0 + bw / 2
    o.append(T(110, 22, 'sol pinler → c sütunu', 11, '#333', 'start', 'bold'))
    o.append(T(512, 22, 'sağ pinler → g sütunu', 11, '#333', 'end', 'bold'))
    o.append(T(150, 66, 'sıra', 9, '#999', 'end'))
    o.append(T(490, 66, 'sıra', 9, '#999', 'start'))
    o.append(R(x0, y0, bw, 24 * p, fill='#1f7a3b', stroke='#0e4a22', sw=1.5, rx=5))
    o.append(R(cx - 22, y0 - 26, 44, 30, fill='#cfcfcf', stroke='#777', rx=3))
    o.append(T(cx, y0 - 8, 'USB', 9, '#444', 'middle'))
    hx = lx + 30
    for k, nm in zip(range(4, 9), ['5V', 'D−', 'D+', 'GND', 'GND']):
        o.append(C(hx, Y(k), 5, '#d9ab3c') + C(hx, Y(k), 2.4, '#1f7a3b'))
        o.append(T(hx + 9, Y(k) + 3.5, nm, 8.5, '#fff'))
    o.append(R(hx - 10, Y(4) - 11, 48, 5 * p + 2, fill='none', stroke='#ffb000', sw=2, rx=4,
               ek='stroke-dasharray="4 3"'))
    for k in (5, 6, 7):
        for ex in (rx - 30, rx - 48):
            o.append(C(ex, Y(k), 4.5, '#9aa0a6'))
    o.append(R(cx - 32, Y(11) - 8, 64, 64, fill='#2b2b2b', rx=3))
    o.append(T(cx, Y(12) + 12, 'NXP', 10, '#999', 'middle'))
    o.append(R(cx - 8, Y(19) - 5, 16, 10, fill='#f4f4f4', stroke='#999', rx=2))
    o.append(R(cx - 24, Y(21) - 4, 48, 78, fill='#c9c9c9', stroke='#888', rx=3))
    o.append(T(cx, Y(23) + 4, 'microSD', 8.5, '#444', 'middle'))
    for k in range(1, 25):
        for x in (lx, rx):
            o.append(C(x, Y(k), 5.6, '#d9ab3c') + C(x, Y(k), 3.2, '#e6e6e6'))
        renk, ad = _pin_renk('L', SOL[k - 1])
        o.append(T(150, Y(k) + 4, str(k), 9, '#999', 'end'))
        o.append(_etiket(240, Y(k) + 4, ad, renk, 'end'))
        renk, ad = _pin_renk('R', SAG[k - 1])
        o.append(_etiket(400, Y(k) + 4, ad, renk, 'start'))
        o.append(T(490, Y(k) + 4, str(k), 9, '#999', 'start'))
    o.append(rozet(rx, Y(24) + 22, '1'))
    o.append(rozet(lx, Y(24) + 22, '1'))
    o.append(rozet(hx + 4, Y(9) + 4, '2'))
    o.append(rozet(rx - 39, Y(8) + 4, '3'))
    o.append(rozet(cx + 22, Y(19), '4'))
    o.append(rozet(cx + 36, Y(22), '5'))
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ breadboard yerleşimi (gruplu)
P_ = 18
X_ = dict(a=84, b=102, c=120, d=138, e=156, f=210, g=228, h=246, i=264, j=282)
RAY_ = {'+': 30, '-': 48}


def _Y(r):
    return 60 + (r - 1) * P_


def _nokta(ad):
    """'25h' → 25. sıra h deliği; '+15' / '-28' → sol + / − rayının o sıradaki deliği."""
    if ad[0] in '+-':
        return (RAY_[ad[0]], _Y(int(ad[1:])))
    return (X_[ad[-1]], _Y(int(ad[:-1])))


def _delik_adi(ad):
    if ad[0] == '+':
        return '+ ray'
    if ad[0] == '-':
        return '− ray'
    return ad


# (ad, grup, renk, başlangıç, bitiş, eğri kontrol 1, eğri kontrol 2, başlangıç yazısı, bitiş yazısı)
# yazı = (dx, dy, hizalama): rozetin yanına deliğin adı yazılır
KABLOLAR = [
    ('K1', 1, '#1b1b1b', '1a', '-2', (80, 40), (44, 60), (14, 4, 'start'), (0, 22, 'middle')),
    ('K2', 1, '#d32f2f', '15a', '+15', (80, 290), (34, 290), (14, 4, 'start'), (0, 24, 'middle')),
    ('K3', 2, '#d32f2f', '25h', '1h', (335, 470), (345, 80), (-14, 4, 'end'), (14, 4, 'start')),
    ('K4', 2, '#1b1b1b', '26h', '2h', (318, 488), (326, 100), (-14, 4, 'end'), (14, 4, 'start')),
    ('K5', 2, '#6b6b6b', '30h', '15h', (326, 570), (326, 330), (-14, 4, 'end'), (14, 4, 'start')),
    ('K6', 3, '#27ae60', '27h', '7h', (296, 505), (312, 190), (-14, 4, 'end'), (14, 4, 'start')),
    ('K7', 3, '#2e6fd8', '28h', '9a', (196, 470), (70, 250), (-14, 4, 'end'), (14, 4, 'start')),
    ('K8', 3, '#f1c40f', '29h', '6h', (304, 540), (304, 170), (-14, 4, 'end'), (14, 4, 'start')),
    ('K9', 4, '#ef7d10', '26c', '11h', (118, 430), (250, 300), (0, -13, 'middle'), (14, 4, 'start')),
]


def _rozet_k(p, ad, renk):
    r = 10.5 if len(ad) <= 2 else 12.5
    kenar = '#b9950b' if renk == '#f1c40f' else renk
    return (C(p[0], p[1], r, fill='#ffffff', stroke=kenar, sw=2.6)
            + T(p[0], p[1] + 3.4, ad, 9, '#111', 'middle', 'bold'))


def _yazi(p, metin, konum):
    dx, dy, hiza = konum
    return T(p[0] + dx * 1.15, p[1] + dy, metin, 10, '#1f3b57', hiza, 'bold',
             'paint-order="stroke" stroke="#ffffff" stroke-width="3"')


def _grup_ciz(g, rozetli):
    s = []
    for (ad, gg, renk, a, b, c1, c2, ya, yb) in KABLOLAR:
        if gg != g:
            continue
        p1, p2 = _nokta(a), _nokta(b)
        s.append(kablo(p1, p2, renk, c1, c2))
        if rozetli:
            s.append(_rozet_k(p1, ad, renk) + _rozet_k(p2, ad, renk))
            s.append(_yazi(p1, _delik_adi(a), ya) + _yazi(p2, _delik_adi(b), yb))
    if g == 4:
        s.append(direnc(_nokta('+26'), _nokta('26a'), ['kahve', 'siyah', 'turuncu', 'altin'], (0, -13), 26))
        s.append(direnc(_nokta('26b'), _nokta('-28'), ['kahve', 'siyah', 'turuncu', 'altin'], (-4, 2), 24))
        s.append(direnc(_nokta('26d'), _nokta('28d'), ['kahve', 'siyah', 'kirmizi', 'altin'], (0, 0), 22))
        ex, y28, y30 = X_['e'], _Y(28), _Y(30)
        s.append(L(ex, y28, ex, y28 + 6, '#8d8d8d', 1.7) + L(ex, y30 - 6, ex, y30, '#8d8d8d', 1.7))
        s.append(C(ex, (y28 + y30) / 2, 11, fill='#2b4c9b', stroke='#1b3266'))
        s.append(R(ex - 7, (y28 + y30) / 2 + 3, 14, 5, fill='#cfd8ea', rx=2))
        s.append(T(ex + 14, y28 + 2, '+', 11, '#1b3266', 'middle', 'bold'))
        s.append(C(ex, y28, 2.3, '#555') + C(ex, y30, 2.3, '#555'))
        s.append(C(X_['e'], _Y(26), 6.5, stroke='#e74c3c', sw=2))
        p_uc, p_gov = _nokta('30a'), _nokta('-29')
        s.append(kablo(p_uc, (100, 650), '#c0392b', (84, 615), (100, 630)))
        s.append(kablo(p_gov, (70, 650), '#8a8a8a', (48, 605), (70, 628)))
        s.append(R(50, 650, 70, 18, fill='#1b1b1b', rx=5))
        s.append(R(120, 653, 60, 12, fill='#c8c8c8', stroke='#888'))
        s.append(R(180, 653, 4, 12, fill='#1b1b1b'))
        s.append('<path d="M184,653 L196,653 Q203,659 196,665 L184,665z" fill="#c8c8c8" stroke="#888"/>')
        s.append(T(130, 690, 'jak → UMC22 arka çıkış', 10, '#333', 'middle'))
        for x, y, t in ((48, 486, 'R1'), (86, 552, 'R2'), (122, 532, 'R3'), (176, 570, 'C1'), (176, 506, 'ölç')):
            s.append(T(x, y, t, 9, '#7a3d00', 'start', 'bold'))
        if rozetli:
            s.append(_rozet_k(p_uc, 'K10', '#c0392b') + _rozet_k((100, 650), 'K10', '#c0392b'))
            s.append(_rozet_k(p_gov, 'K11', '#8a8a8a') + _rozet_k((70, 650), 'K11', '#8a8a8a'))
            s.append(_yazi(p_uc, '30a', (16, 4, 'start')) + _yazi(p_gov, '− ray', (-18, -8, 'middle')))
            s.append(_yazi((100, 650), 'UÇ', (16, 4, 'start')) + _yazi((70, 650), 'GÖVDE', (-14, 4, 'end')))
    return ''.join(s)


def svg_tahta(aktif=(1, 2, 3, 4), soluk=(), rozetli=True, genislik='430'):
    """Breadboard üstten. aktif gruplar normal (adlı), soluk gruplar silik çizilir."""
    hepsi = tuple(aktif) + tuple(soluk)
    yuk = 705 if 4 in hepsi else 625
    o = [svg_ac(450, yuk, genislik=genislik)]
    o.append(R(10, 34, 344, 584, fill='#f5f4ef', stroke='#c4c3bb', sw=1.5, rx=10))
    o.append(R(172, 40, 22, 572, fill='#e4e3dc'))
    for x, col in ((21, '#d33'), (57, '#2a6fd6'), (309, '#d33'), (345, '#2a6fd6')):
        o.append(L(x, 44, x, 608, col, 1.6))
    for x, sg, col in ((30, '+', '#d33'), (48, '−', '#2a6fd6'), (318, '+', '#d33'), (336, '−', '#2a6fd6')):
        o.append(T(x, 28, sg, 14, col, 'middle', 'bold'))
    for r in range(1, 31):
        y = _Y(r)
        for x in X_.values():
            o.append(R(x - 2.5, y - 2.5, 5, 5, fill='#3f3f3f'))
        if r % 6:
            for x in (30, 48, 318, 336):
                o.append(R(x - 2.5, y - 2.5, 5, 5, fill='#3f3f3f'))
        o.append(T(70, y + 3, str(r), 8, '#777', 'middle'))
        o.append(T(297, y + 3, str(r), 8, '#777', 'middle'))
    for c, x in X_.items():
        o.append(T(x, 50, c, 9, '#555', 'middle'))
        o.append(T(x, 613, c, 9, '#555', 'middle'))
    # Teensy
    tx1, tx2, ty1, ty2 = X_['c'] - 10, X_['g'] + 10, _Y(1) - 10, _Y(24) + 10
    cx = (tx1 + tx2) / 2
    o.append(R(tx1, ty1, tx2 - tx1, ty2 - ty1, fill='#1f7a3b', stroke='#0e4a22', sw=1.5, rx=4))
    o.append(R(cx - 20, ty1 - 22, 40, 26, fill='#cfcfcf', stroke='#777', rx=3))
    o.append(T(cx, ty1 - 5, 'USB', 8, '#444', 'middle'))
    o.append(R(cx - 26, _Y(7), 52, 52, fill='#2b2b2b', rx=2))
    o.append(T(cx, _Y(7) + 30, 'NXP', 9, '#999', 'middle'))
    o.append(R(cx - 17, ty2 - 30, 34, 34, fill='#b9b9b9', stroke='#888', rx=2))
    o.append(T(cx, ty2 - 10, 'SD', 8, '#555', 'middle'))
    for r in range(1, 25):
        for x in (X_['c'], X_['g']):
            o.append(C(x, _Y(r), 5.6, '#d9ab3c') + C(x, _Y(r), 3.3, '#d8d8d8'))
    for r, t in {1: 'GND', 9: '7', 15: '3.3V'}.items():
        o.append(T(X_['c'] + 9, _Y(r) + 3.2, t, 8.5, '#fff', 'start', 'bold'))
    for r, t in {1: 'VIN', 2: 'GND', 6: '21', 7: '20', 11: '16/A2', 15: 'GND'}.items():
        o.append(T(X_['g'] - 9, _Y(r) + 3.2, t, 8.5, '#fff', 'end', 'bold'))
    o.append(T(cx, _Y(17), 'TEENSY', 12, '#fff', 'middle', 'bold'))
    o.append(T(cx, _Y(18) + 2, '4.1', 12, '#fff', 'middle', 'bold'))
    # PCM5102A (pinler j sütununda, 25–30. sıra)
    if any(g >= 2 for g in hepsi):
        px1, py1, py2 = X_['j'] - 9, _Y(25) - 13, _Y(30) + 13
        o.append(R(px1, py1, 124, py2 - py1, fill='#7b4fa3', stroke='#4b2c6b', sw=1.2, rx=4))
        o.append(R(px1 + 124, (py1 + py2) / 2 - 10, 22, 20, fill='#444', rx=3))
        for k, nm in enumerate(['VIN', 'GND', 'LCK', 'DIN', 'BCK', 'SCK']):
            y = _Y(25 + k)
            o.append(C(X_['j'], y, 5.2, '#d9ab3c') + C(X_['j'], y, 3, '#d8d8d8'))
            o.append(T(X_['j'] + 10, y + 3.2, nm, 8.5, '#fff', 'start', 'bold'))
        o.append(T(px1 + 84, _Y(27) + 3, 'PCM5102A', 10, '#fff', 'middle', 'bold'))
    for g in soluk:
        o.append('<g opacity="0.2">' + _grup_ciz(g, False) + '</g>')
    for g in aktif:
        o.append(_grup_ciz(g, rozetli))
    o.append('</svg>')
    return ''.join(o)


def sw(renk):
    return f'<span class="sw" style="background:{renk}"></span>'


def grup_blok(g, soluk, satirlar):
    """Grup şekli (solda) ve o grubun kablo tablosu (sağda)."""
    return ('<div style="break-inside: avoid; page-break-inside: avoid">'
            + tablo(['Ad', 'Başlangıç (1. uç)', 'Bitiş (2. uç)', 'Görevi'], satirlar,
                    genislik=['14%', '30%', '30%', '26%'])
            + '<figure>' + svg_tahta((g,), soluk, True, '450') + '</figure></div>')


def kablo_tablosu(a):
    satir = [
        ['<b>K1</b>', sw('#1b1b1b') + 'siyah kablo', '<b>1a</b> (Teensy GND)', 'sol <b>− ray</b>', 'toprak (GND)', a['gnd']],
        ['<b>K2</b>', sw('#d32f2f') + 'kırmızı kablo', '<b>15a</b> (Teensy 3.3V)', 'sol <b>+ ray</b>', '3,3 volt', a['v33']],
        ['<b>K3</b>', sw('#d32f2f') + 'kırmızı kablo', '<b>25h</b> (PCM VIN)', '<b>1h</b> (Teensy VIN)', '5V besleme', a['vin']],
        ['<b>K4</b>', sw('#1b1b1b') + 'siyah kablo', '<b>26h</b> (PCM GND)', '<b>2h</b> (Teensy GND)', 'toprak', a['pgnd']],
        ['<b>K5</b>', sw('#6b6b6b') + 'gri kablo', '<b>30h</b> (PCM SCK)', '<b>15h</b> (Teensy GND)', 'modül kendi saatini kullanır', a['sck']],
        ['<b>K6</b>', sw('#27ae60') + 'yeşil kablo', '<b>27h</b> (PCM LCK)', '<b>7h</b> (Teensy 20)', 'sol/sağ kanal saati', a['lck']],
        ['<b>K7</b>', sw('#2e6fd8') + 'mavi kablo', '<b>28h</b> (PCM DIN)', '<b>9a</b> (Teensy 7)', 'ses verisi', a['din']],
        ['<b>K8</b>', sw('#f1c40f') + 'sarı kablo', '<b>29h</b> (PCM BCK)', '<b>6h</b> (Teensy 21)', 'bit saati', a['bck']],
        ['<b>R1</b>', '10 kΩ direnç', 'sol <b>+ ray</b>', '<b>26a</b>', "girişi 1,65V'a oturtur", a['r1']],
        ['<b>R2</b>', '10 kΩ direnç', '<b>26b</b>', 'sol <b>− ray</b>', 'R1 ile birlikte', a['r2']],
        ['<b>K9</b>', sw('#ef7d10') + 'turuncu kablo', '<b>26c</b>', '<b>11h</b> (Teensy A2)', 'ses girişi', a['a2']],
        ['<b>R3</b>', '1 kΩ direnç', '<b>26d</b>', '<b>28d</b>', "A2'yi korur", a['r3']],
        ['<b>C1</b>', '10 µF kondansatör', '<b>28e</b> (+, uzun bacak)', '<b>30e</b> (−, kısa bacak)', "sesi geçirir, DC'yi durdurur", a['c1']],
        ['<b>K10</b>', 'jak UÇ teli', 'jak', '<b>30a</b>', "ses (UMC22'den)", a['tip']],
        ['<b>K11</b>', 'jak GÖVDE teli', 'jak', 'sol <b>− ray</b>', 'toprak', a['sleeve']],
    ]
    return tablo(['Ad', 'Parça', 'Başlangıç (1. uç)', 'Bitiş (2. uç)', 'Görevi', 'Adım'], satir,
                 genislik=['7%', '19%', '22%', '22%', '22%', '8%'])


def svg_giris_sema():
    o = [svg_ac(680, 235)]
    s = []
    s.append(L(130, 26, 130, 46, '#111', 2))
    s.append(R(120, 46, 20, 42, fill='#f7e9c8', stroke='#111', sw=1.6))
    s.append(L(130, 88, 130, 136, '#111', 2))
    s.append(R(120, 136, 20, 42, fill='#f7e9c8', stroke='#111', sw=1.6))
    s.append(L(130, 178, 130, 200, '#111', 2))
    s.append(toprak(130, 200))
    s.append(L(130, 112, 40, 112, '#111', 2))
    s.append(L(130, 112, 230, 112, '#111', 2))
    s.append(R(230, 102, 56, 20, fill='#f7e9c8', stroke='#111', sw=1.6))
    s.append(L(286, 112, 350, 112, '#111', 2))
    s.append(L(350, 90, 350, 134, '#111', 3.5))
    s.append('<path d="M368,90 Q358,112 368,134" stroke="#111" stroke-width="3.5" fill="none"/>')
    s.append(L(364, 112, 470, 112, '#111', 2))
    s.append(C(130, 112, 4.5, '#111'))
    s.append(C(478, 112, 7, '#c0392b'))
    s.append(L(560, 150, 560, 200, '#111', 2))
    s.append(toprak(560, 200))
    s.append(C(560, 150, 7, '#777'))
    s.append(T(108, 20, '3,3V  (+ rayı)', 12))
    s.append(T(148, 71, 'R1  10 kΩ', 12, '#111', 'start', 'bold'))
    s.append(T(148, 161, 'R2  10 kΩ', 12, '#111', 'start', 'bold'))
    s.append(T(84, 226, 'GND (− rayı)', 11))
    s.append(T(514, 226, 'GND (− rayı)', 11))
    s.append(T(6, 106, 'A2', 13, '#111', 'start', 'bold'))
    s.append(T(4, 128, '(pin 16)', 10, '#444'))
    s.append(T(140, 104, '26. sıra ≈ 1,65V', 10, '#c0392b'))
    s.append(T(226, 94, 'R3  1 kΩ', 12, '#111', 'start', 'bold'))
    s.append(T(338, 82, '+', 14, '#111', 'middle', 'bold'))
    s.append(T(374, 82, '−', 14, '#111', 'middle', 'bold'))
    s.append(T(358, 156, 'C1  10 µF', 12, '#111', 'middle', 'bold'))
    s.append(T(492, 108, 'jak UÇ teli', 12, '#111', 'start', 'bold'))
    s.append(T(492, 124, '(UMC22 çıkışı)', 10, '#444'))
    s.append(T(574, 154, 'jak GÖVDE teli', 12, '#111', 'start', 'bold'))
    o += s
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ belge


def uret():
    S = Sayac()
    p = []
    p.append("""
<div class="kapak">
<h1>Bağlama Synth – Devre Kurulumu</h1>
<div style="font-size:13.5pt">Sil baştan: malzemeden lehime, breadboard'dan ilk sese kadar</div>
<p class="kucuk" style="margin-top:8px">Teensy 4.1 · PCM5102A · Behringer UMC22 · Nektar Impact LX88+ · Aralık 2026</p>
</div>""")
    p.append(kutu('not', "Her numarada <b>tek bir iş</b> var. Bitirdiğin adımın kutusunu işaretle. "
                  "Takılırsan bana sadece numarayı yaz, örneğin <b>“34'te takıldım”</b>. "
                  "Her bölümün sonunda bir fotoğraf at, birlikte kontrol edelim.", 'Nasıl kullanılır:'))

    # ---------------- 0
    p.append('<h2>0. Önce oku</h2>')
    p.append(kutu('uyari', """<ul>
<li>Kablo takarken ve çıkarırken <b>Teensy'nin USB kablosu takılı olmasın</b>.</li>
<li>Teensy pinleri <b>5V'a dayanıklı değil</b>. 5V sadece iki yere gider: VIN pininden PCM5102A'ya ve USB HOST'tan Nektar'a.</li>
<li>UMC22'nin <b>çıkış (Output) düğmesini düşük-orta</b> tut. Teensy'nin girişine 0–3,3V dışında gerilim gelmemeli.</li>
<li>Kulaklığı ilk seferde <b>sesi kısık</b> tak.</li>
<li>Hoparlör ya da kulaklık <b>asla doğrudan Teensy pinine</b> bağlanmaz.</li>
<li>Teensy ısınırsa ya da yanık kokusu gelirse <b>hemen USB'yi çıkar</b> ve bana yaz.</li>
</ul>""", 'Güvenlik'))
    p.append('<h3>Yol haritası</h3>')
    p.append(tablo(['Bölüm', 'Ne yapılıyor', 'Ne zaman'], [
        ['1', 'Malzemeleri kontrol et, eksik pinleri al', 'şimdi'],
        ['2', "Teensy'yi lehimsiz dene (Aşama 0)", 'şimdi, lehim gerekmez'],
        ['3', 'Lehimden önce kabloları tanı (USB, jak)', 'lehimden önce'],
        ['4', "Breadboard'u tanı", 'lehimden önce'],
        ['5', 'Lehim (hoca ya da elektronikçi)', 'düz pinler alınınca'],
        ['6', "Teensy'yi tak, güç rayları", 'lehimden sonra'],
        ['7', 'Ses çıkışı: PCM5102A', 'sonra Aşama 1 (440 Hz)'],
        ['8', "Nektar'ı bağla", 'sonra Aşama 2'],
        ['9', "UMC22'yi tek başına dene", 'istediğin zaman'],
        ['10', 'Ses girişi devresi: UMC22 → Teensy', 'sonra Aşama 3'],
        ['11', 'Butonlar', 'Aşama 6–7'],
        ['12', 'Bağlantı özeti, sorun giderme, son kontrol', 'her zaman'],
    ], genislik=['12%', '58%', '30%']))
    p.append(kutu('not', "Lehim beklerken <b>Max gen~ rehberindeki</b> temalara devam et. "
                  "Teensy'deki Aşama 2b, Max'ten dışa aktaracağın dosyaları kullanacak.", 'Lehim beklerken:'))
    p.append('<h3>Küçük sözlük</h3>')
    p.append(tablo(['Kelime', 'Anlamı'], [
        ['<b>GND</b>', "toprak, eksi (−). Bütün GND'ler birbirine bağlıdır."],
        ['<b>VIN</b>', "Teensy'nin 5V pini. USB'den gelen 5V buradadır."],
        ['<b>3.3V</b>', "Teensy'nin 3,3 voltluk çıkışı. Ses girişi devresi bununla beslenir."],
        ['<b>sıra / sütun</b>', "Breadboard'da numara (1–30) sıradır, harf (a–j) sütundur. <b>26c</b> = 26. sıra, c sütunu."],
        ['<b>ray</b>', "Breadboard'ın kenarındaki uzun + ve − çizgileri."],
        ['<b>jumper</b>', "Uçları breadboard'a giren hazır kablo."],
        ['<b>pin header</b>', "Plastik şeride dizilmiş metal pinler. Teensy'ye lehimlenir."],
    ], genislik=['22%', '78%']))

    # ---------------- 1
    p.append('<h2 style="margin-top:18px">1. Malzemeler</h2>')
    p.append('<p>Hepsini masaya koy ve kutuları işaretle.</p>')
    p.append(tablo(['', 'Parça', 'Not'], [
        ['☐', 'Teensy 4.1', ''],
        ['☐', 'Micro USB kablo', "<b>Veri kablosu</b> olmalı. Sadece şarj eden kabloyla bilgisayar Teensy'yi görmez."],
        ['☐', 'PCM5102A modülü (mor)', '6 pinli şeridi modülle birlikte gelir.'],
        ['☐', 'Yarım boy breadboard', ''],
        ['☐', 'Erkek-erkek jumper kablolar', 'En az 12 tane. Renkli olursa daha kolay.'],
        ['☐', '2 × 10 kΩ ve 1 × 1 kΩ direnç', 'Renkleri aşağıda.'],
        ['☐', '1 × 10 µF elektrolitik kondansatör', 'Bacakları aşağıda.'],
        ['☐', 'Ucu kesik jak kablosu', 'UMC22 çıkışından breadboard\'a.'],
        ['☐', 'Kesilmiş USB uzatma kablosu: <b>iki yarısı da</b>', "Dişi uçlu yarı Teensy'ye lehimlenir; Nektar kendi kablosuyla bu dişi uca takılır. Erkek uçlu yarıyı atma, tel testinde lazım."],
        ['☐', 'Multimetre', 'Okuldan ödünç alınabilir.'],
        ['☐', '2 portlu 5V USB adaptör', 'Teensy ve UMC22 için.'],
        ['<b style="color:#c0392b">!</b>', '<b>2,54 mm DÜZ erkek pin header</b>, 40\'lık, <b>2 şerit</b>',
         '<b style="color:#c0392b">EKSİK.</b> Elektronikçiden al. Sendeki açılı (90°) pinler bu iş için uygun değil.'],
    ], genislik=['5%', '45%', '50%']))
    p.append(sekil(svg_pin_header(), "Soldaki gibi düz pin lazım. Açılı pinle Teensy breadboard'a düz oturmaz."))
    p.append('<h3>Direnç renkleri ve kondansatör bacakları</h3>')
    p.append(sekil(svg_direnc_kond()))
    p.append(tablo(['Direnç', '4 bantlı', '5 bantlı'], [
        ['10 kΩ', 'kahverengi – siyah – turuncu – (altın)', 'kahverengi – siyah – siyah – kırmızı – (kahverengi)'],
        ['1 kΩ', 'kahverengi – siyah – kırmızı – (altın)', 'kahverengi – siyah – siyah – kahverengi – (kahverengi)'],
    ], genislik=['14%', '40%', '46%']))
    p.append(kutu('not', "Emin değilsen multimetreyi <b>Ω</b> ayarına al ve direncin iki bacağına değdir. "
                  "10 kΩ için 9,8–10,2 kΩ, 1 kΩ için 0,98–1,02 kΩ görmelisin.", 'İpucu:'))

    # ---------------- 2
    p.append('<h2 style="margin-top:18px">2. Teensy\'yi lehimsiz dene <span class="etiket">Aşama 0</span></h2>')
    p.append("<p>Lehimden önce kartın sağlam olduğunu ve bilgisayarın onu gördüğünü kontrol ediyoruz. "
             "Breadboard'a gerek yok.</p>")
    p.append(S("Arduino IDE 2'yi indir ve kur: <b>arduino.cc → Software</b>."))
    p.append(S("Arduino IDE'yi aç. <b>File &gt; Preferences</b> (Mac: <b>Arduino IDE &gt; Settings</b>). "
               "<b>Additional boards manager URLs</b> kutusuna şunu yapıştır, sonra OK:<br>"
               "<code>https://www.pjrc.com/teensy/package_teensy_index.json</code>"))
    p.append(S("<b>Tools &gt; Board &gt; Boards Manager</b>. Arama kutusuna <b>teensy</b> yaz. "
               "<b>Teensy (for Arduino IDE 2.0.4 or later)</b> → <b>INSTALL</b>. Bitmesini bekle."))
    p.append(S("Teensy'yi micro USB kabloyla bilgisayara tak. Turuncu LED yanıp sönüyorsa normal: "
               "Teensy fabrikadan Blink programıyla gelir."))
    p.append(S("<b>Tools &gt; Board &gt; Teensy … &gt; Teensy 4.1</b> seç. <b>Tools &gt; USB Type &gt; Serial</b>. "
               "<b>Tools &gt; Port</b> menüsünden Teensy'yi seç."))
    p.append(S("<b>File &gt; Examples &gt; 01.Basics &gt; Blink</b> örneğini aç."))
    p.append(S("Koddaki iki <code>delay(1000);</code> satırını <code>delay(100);</code> yap."))
    p.append(S("<b>Upload</b> düğmesine (sağa bakan ok) tıkla. Küçük bir Teensy penceresi açılabilir. "
               "Yükleme başlamazsa kartın üstündeki küçük beyaz düğmeye bir kez bas."))
    p.append(kutu('beklenen', "LED artık <b>çok hızlı</b> yanıp söner. Böyle olduysa Aşama 0 tamam. Bana yaz.", 'Beklenen:'))
    p.append(kutu('not', "Bilgisayar Teensy'yi görmüyorsa önce başka bir micro USB kablo dene. "
                  "Bazı kablolar sadece şarj eder, veri taşımaz.", 'Olmazsa:'))

    # ---------------- 3
    p.append('<h2 style="margin-top:18px">3. Lehimden önce: kabloları tanı</h2>')
    p.append("<h3>3a. USB kablosu: hangi tel 5V, hangisi GND?</h3>")
    p.append("<p>Teensy'ye, kesilmiş <b>USB uzatma kablosunun dişi uçlu yarısı</b> lehimlenecek. Nektar'ın kendi kablosu "
             "<b>kesilmez</b>: bu dişi uca takılır. 5V ile GND ters olursa klavye zarar görebilir. "
             "Bu yüzden renklere güvenmeden <b>ölçerek</b> buluyoruz.</p>")
    p.append(kutu('not', "Nektar → <b>Nektar'ın kendi kablosu</b> → uzatma kablosunun <b>dişi ucu</b> → 4 tel → Teensy <b>USB HOST</b>. "
                  "Herhangi bir USB uzatma kablosu (bir ucu erkek, bir ucu dişi) olur; özel bir kablo gerekmez.", 'Bağlantı zinciri:'))
    p.append(sekil(svg_usb_olcum(), "Erkek uçlu yarıyı adaptöre tak, kırmızı ile siyah tel arasını ölç."))
    p.append(S("Kesilmiş USB uzatma kablosunun <b>erkek uçlu</b> yarısını bul. Dişi uçlu yarının öbür parçası."))
    p.append(S("Kesik uçtaki 4 telin uçlarını 5 mm soy. Uçları birbirinden ayır, birbirine <b>değmesin</b>."))
    p.append(S("Erkek ucu 5V USB adaptöre tak."))
    p.append(S("Multimetreyi <b>DC V</b> (20V) ayarına al. Siyah probu <b>siyah</b> tele, kırmızı probu <b>kırmızı</b> tele değdir."))
    p.append(S("Ekrana bak: <b>yaklaşık +5V</b> görmelisin. O zaman kırmızı = 5V, siyah = GND. "
               "<b>−5V</b> görürsen renkler ters demektir: dur ve bana yaz."))
    p.append(S("Adaptörden çıkar. Dişi uçlu yarıda da renkler aynıdır (aynı kablo). Tabloyu doldur:"))
    p.append(tablo(['Tel rengi (senin kablonda)', 'Görevi', 'Teensy USB HOST deliği'], [
        ['<span class="bos"></span> (genelde kırmızı)', '5V', '5V'],
        ['<span class="bos"></span> (genelde beyaz)', 'D− (veri)', 'D−'],
        ['<span class="bos"></span> (genelde yeşil)', 'D+ (veri)', 'D+'],
        ['<span class="bos"></span> (genelde siyah)', 'GND', 'GND'],
    ], genislik=['42%', '24%', '34%']))
    p.append(kutu('not', "Beyaz ve yeşil teller ters olursa bir şey bozulmaz, sadece klavye çalışmaz; sonra yer değiştiririz. "
                  "Kabloda örgülü çıplak tel ya da folyo varsa onu kullanmıyoruz: kısalt ve bantla. "
                  "Erkek uçlu yarı yoksa dişi ucun ve tellerin fotoğrafını bana at.", 'Not:'))
    p.append("<h3>3b. Jak kablosu: hangi tel UÇ, hangisi GÖVDE?</h3>")
    p.append(sekil(svg_jak()))
    p.append(S("Multimetreyi <b>bip</b> (süreklilik) ayarına al. Simgesi ses dalgası ya da diyot gibidir."))
    p.append(S("Bir probu jakın <b>en sivri ucuna</b> değdir. Öbür probu kesik uçtaki tellere sırayla değdir. "
               "Bip öten tel = <b>UÇ teli</b> (ses). Ucuna kâğıt bant yapıştır, <b>UÇ</b> yaz."))
    p.append(S("Aynısını jakın uzun metal <b>gövdesiyle</b> yap. Bip öten tel = <b>GÖVDE teli</b> (GND). "
               "Genelde örgülü çıplak teldir."))
    p.append(kutu('not', "Jakta iki siyah halka varsa (3 parçalı stereo jak), ortadaki halkanın teli kullanılmaz: bantla.", 'Not:'))

    # ---------------- 4
    p.append('<h2 style="margin-top:18px">4. Breadboard\'u tanı</h2>')
    p.append(sekil(svg_bb_kurallar(), "Breadboard'u dik koy: sıra numaraları 1 üstte, 30 altta; harfler soldan sağa a…j."))
    p.append(tablo(['Kural', 'Ne demek'], [
        ['<b>1. Sıra</b>', "Aynı numaralı sırada <b>a-b-c-d-e</b> delikleri içeriden birbirine bağlıdır. "
                           "<b>f-g-h-i-j</b> delikleri de kendi aralarında bağlıdır. Max'teki gibi düşün: aynı sıraya "
                           "takılan her şey, görünmez bir patch kablosuyla bağlanmış olur."],
        ['<b>2. Oluk</b>', "Ortadaki oluk iki yarıyı <b>ayırır</b>. Sol yarı ile sağ yarı birbirine bağlı değildir."],
        ['<b>3. Raylar</b>', "Kenardaki uzun çizgiler <b>boydan boya</b> bağlıdır. Kırmızı çizgi = +, mavi çizgi = −. "
                             "Biz sadece <b>sol</b> rayları kullanacağız: + rayı = 3,3V, − rayı = GND."],
        ['<b>4. Teensy pini</b>', "“Teensy'nin X pinine bağla” demek: kabloyu, X pininin bulunduğu <b>sıradaki boş deliğe</b> tak. "
                                   "Örnek: GND pini 1c'deyse kablo 1a'ya girer."],
    ], genislik=['20%', '80%']))

    # ---------------- 5
    p.append('<div class="sayfa"></div><h2>5. Lehim <span class="etiket">hoca ya da elektronikçi</span></h2>')
    p.append("<p>Bu bölümü ve aşağıdaki Teensy çizimini <b>lehimi yapacak kişiye göster</b>.</p>")
    p.append(tablo(['#', 'Ne lehimlenecek', 'Nasıl'], [
        ['L1', 'Teensy 4.1: iki kenar, 24\'er pin (toplam 48)',
         "Düz pin şeritlerinden 24'er pin kes. Şeritlerin <b>uzun ucunu</b> breadboard'a tak: c ve g sütunu, 1–24. sıra. "
         "Teensy'yi <b>çip yukarı</b> bakacak şekilde üstüne oturt ve lehimle. Breadboard pinleri dik tutar."],
        ['L2', 'Teensy USB HOST: uzatma kablosunun dişi uçlu yarısındaki 4 tel',
         "Kartın içindeki 5'li <b>USB HOST</b> deliklerine: 5V ← kırmızı, D− ← beyaz, D+ ← yeşil, GND ← siyah "
         "(Bölüm 3a'daki tabloya göre). Teller kartın <b>ÜSTÜNDEN</b> çıksın. Buraya aşağı bakan pin "
         "<b>lehimlenmez</b>: breadboard'a girer ve kısa devre yapar."],
        ['L3', 'PCM5102A: 6 pin', "Modülle gelen 6'lı şerit. Pinler modülün altından çıksın (breadboard'a takılacak)."],
        ['L4', 'PCM5102A arka yüz köprüleri', "1 = L (FLT), 2 = L (DEMP), <b>3 = H (XSMT)</b>, 4 = L (FMT). "
                                              "Önce fotoğrafını çek; belki zaten doğrudur."],
        ['L5', 'Jak kablosunun 2 teli', "Her tele bir jumperın ucu ya da tek bir pin lehimlenir, üstü makaron ya da bantla kapatılır. "
                                         "Böylece breadboard'a takılabilir."],
    ], genislik=['6%', '30%', '64%']))
    p.append(kutu('uyari', "Ethernet deliklerine ve kartın içindeki diğer deliklere <b>hiçbir şey lehimlenmez</b>.", 'Dikkat:'))
    p.append('<div class="yan"><div style="flex:0 0 372px">' + sekil(svg_teensy_pin(),
             "Teensy 4.1 üstten (çip yukarı, USB yukarı). Sıra numaraları breadboard'daki sıralardır. "
             "İç parçaların yeri yaklaşıktır; kartın kendi yazılarına bak.") + '</div><div>'
             + tablo(['', 'Ne', 'Not'], [
        ['<b>1</b>', 'Kenar pinleri (2 × 24)', 'L1: düz pin, pinler aşağı bakar.'],
        ['<b>2</b>', 'USB HOST (5 delik: 5V, D−, D+, GND, GND)', 'L2: 4 tel üstten lehimlenir, pin değil.'],
        ['<b>3</b>', 'Ethernet', 'Boş kalır.'],
        ['<b>4</b>', 'Program düğmesi', 'Yükleme başlamazsa bir kez basılır.'],
        ['<b>5</b>', 'microSD yuvası', "Aşama 6'da çalgı kayıtları için."],
    ], sinif='lejant', genislik=['8%', '46%', '46%'])
             + tablo(['Renk', 'Anlamı'], [
        ['<span class="sw" style="background:#222"></span>siyah', 'GND'],
        ['<span class="sw" style="background:#d63a2f"></span>kırmızı', '3.3V (sol 15. sıra): giriş devresini besler'],
        ['<span class="sw" style="background:#e67e22"></span>turuncu', "VIN (5V): PCM5102A'yı besler"],
        ['<span class="sw" style="background:#8e44ad"></span>mor', 'ses çıkışı (I2S): 7, 20, 21'],
        ['<span class="sw" style="background:#c99700"></span>sarı', 'ses girişi: 16 (A2)'],
        ['<span class="sw" style="background:#138d75"></span>koyu yeşil', 'butonlar (sonra): 2, 3, 4, 5'],
        ['<span class="sw" style="background:#27ae60"></span>yeşil', 'kart üstündeki LED: 13'],
    ], sinif='lejant', genislik=['34%', '66%']) + '</div></div>')
    p.append(S("Lehimden sonra Teensy'yi tekrar bilgisayara tak. LED hâlâ hızlı yanıp sönüyorsa kart sağlam."))
    p.append(S("Teensy'nin <b>üstten ve yandan</b> fotoğrafını bana at."))

    # ---------------- 6
    p.append('<h2 style="margin-top:18px">6. Teensy\'yi tak, güç rayları</h2>')
    p.append("<p>Kabloları bundan sonra <b>küçük gruplar</b> hâlinde takacağız. Her kablonun bir adı var: <b>K1, K2, K3…</b> "
             "(K = kablo). Şekillerde kablonun <b>iki ucunda da aynı ad</b> yazar; yanındaki küçük yazı deliğin adıdır. "
             "Bir ucu <b>başlangıç</b>, öbür ucu <b>bitiş</b>.</p>")
    p.append(kutu('not', "<b>26c</b> = 26. sıra, c sütunu. <b>h</b> = Teensy'nin sağındaki ilk boş sütun. "
                  "<b>a</b> = Teensy'nin solundaki ilk boş sütun. <b>ray</b> = kenardaki uzun + ya da − çizgisi "
                  "(rayın herhangi bir deliği olur).", 'Delik adı nasıl okunur:'))
    p.append('<h3>Bütün kablolar (tablo)</h3>')
    p.append('@@KABLO_TABLOSU@@')
    p.append('<h3>Teensy\'yi yerleştir</h3>')
    p.append(S("Breadboard'u önüne <b>dik</b> koy: 1. sıra üstte, a sütunu solda."))
    p.append(S("Teensy'yi büyük siyah çip <b>yukarı</b>, USB ağzı <b>yukarı</b> bakacak şekilde tut."))
    p.append(S("Sol pinleri <b>c</b>, sağ pinleri <b>g</b> sütununa getir. En üstteki pinler <b>1. sıraya</b> girsin. "
               "USB ağzı breadboard'un üst kenarından taşar, bu normal."))
    p.append(S("İki başparmağınla yavaşça ve eşit bastır. Parmağını çekince kart kendi kendine durmalı."))
    p.append(S("Kontrol: solda <b>a, b</b>; sağda <b>h, i, j</b> delikleri boş kalmalı. USB HOST telleri breadboard'a değmemeli."))
    p.append(S("Yazıları kontrol et: sol 1. sıra <b>GND</b>, sol 15. sıra <b>3.3V</b> (kartta “3V”), "
               "sağ 1. sıra <b>VIN</b>, sağ 11. sıra <b>16</b>. Kartın alt yüzündeki yazılara ya da pin kartına bak."))
    p.append('<h3>Grup 1 – Güç (K1, K2)</h3>')
    p.append(grup_blok(1, (), [
        ['<b>K1</b> ' + sw('#1b1b1b'), '<b>1a</b> (Teensy GND)', 'sol <b>− ray</b>', 'toprak'],
        ['<b>K2</b> ' + sw('#d32f2f'), '<b>15a</b> (Teensy 3.3V)', 'sol <b>+ ray</b>', '3,3 volt'],
    ]))
    p.append(S("<b>K1</b> (siyah): <b>1a</b> → sol <b>− ray</b> (mavi çizgi). Teensy'nin GND'si artık − rayında.", 'gnd'))
    p.append(S("<b>K2</b> (kırmızı): <b>15a</b> → sol <b>+ ray</b> (kırmızı çizgi). Teensy'nin 3.3V'u artık + rayında.", 'v33'))
    p.append(kutu('uyari', "K2 <b>3.3V'a</b> (sol 15. sıra) gider, <b>VIN'e değil</b>. + rayına asla 5V bağlama.", 'Dikkat:'))
    p.append(S("(İsteğe bağlı) USB'yi tak. Multimetre DC V: siyah prob − ray, kırmızı prob + ray. "
               "<b>Yaklaşık 3,3V</b> görmelisin. USB'yi çıkar."))
    p.append(S("Fotoğraf at."))

    # ---------------- 7
    p.append('<h2 style="margin-top:18px">7. Ses çıkışı: PCM5102A <span class="etiket">→ Aşama 1</span></h2>')
    p.append("<p>Teensy sesi dijital olarak (I2S) gönderir. PCM5102A bunu kulaklığın duyabileceği analog sese çevirir.</p>")
    p.append(S("Önce modülün <b>iki yüzünün fotoğrafını</b> bana at: pin yazıları ve arkadaki köprüler görünsün."))
    p.append(S("Modülün 6 pinini <b>j sütununa, 25–30. sıralara</b> tak. Gövdesi sağa, breadboard'un dışına doğru dursun. "
               "Teensy'ye ve kablolara değmesin.", 'pcm'))
    p.append(S("Pin yazılarını yukarıdan aşağı oku: <b>VIN, GND, LCK, DIN, BCK, SCK</b> mi? Öyleyse aşağıdaki kablolar aynen geçerli. "
               "Sıra farklıysa <b>dur</b> ve fotoğraf at: tabloyu senin modülüne göre yeniden yazarım."))
    p.append('<h3>Grup 2 – Ses kartının beslemesi (K3, K4, K5)</h3>')
    p.append(grup_blok(2, (1,), [
        ['<b>K3</b> ' + sw('#d32f2f'), '<b>25h</b> (PCM VIN)', '<b>1h</b> (Teensy VIN)', '5V besleme'],
        ['<b>K4</b> ' + sw('#1b1b1b'), '<b>26h</b> (PCM GND)', '<b>2h</b> (Teensy GND)', 'toprak'],
        ['<b>K5</b> ' + sw('#6b6b6b'), '<b>30h</b> (PCM SCK)', '<b>15h</b> (Teensy GND)', 'modül kendi saatini kullanır'],
    ]))
    p.append(S("<b>K3</b> (kırmızı): <b>25h</b> → <b>1h</b>. PCM VIN → Teensy VIN.", 'vin'))
    p.append(S("<b>K4</b> (siyah): <b>26h</b> → <b>2h</b>. PCM GND → Teensy GND.", 'pgnd'))
    p.append(S("<b>K5</b> (gri): <b>30h</b> → <b>15h</b>. PCM SCK → Teensy GND.", 'sck'))
    p.append('<h3>Grup 3 – Ses sinyali (K6, K7, K8)</h3>')
    p.append(grup_blok(3, (1, 2), [
        ['<b>K6</b> ' + sw('#27ae60'), '<b>27h</b> (PCM LCK)', '<b>7h</b> (Teensy 20)', 'sol/sağ kanal saati'],
        ['<b>K7</b> ' + sw('#2e6fd8'), '<b>28h</b> (PCM DIN)', '<b>9a</b> (Teensy 7)', 'ses verisi'],
        ['<b>K8</b> ' + sw('#f1c40f'), '<b>29h</b> (PCM BCK)', '<b>6h</b> (Teensy 21)', 'bit saati'],
    ]))
    p.append(S("<b>K6</b> (yeşil): <b>27h</b> → <b>7h</b>. PCM LCK → Teensy 20.", 'lck'))
    p.append(S("<b>K7</b> (mavi): <b>28h</b> → <b>9a</b>. PCM DIN → Teensy 7. Kablo Teensy'nin üstünden sol tarafa geçer.", 'din'))
    p.append(S("<b>K8</b> (sarı): <b>29h</b> → <b>6h</b>. PCM BCK → Teensy 21.", 'bck'))
    p.append(S("K3–K8'i tablodaki başlangıç ve bitiş delikleriyle tek tek karşılaştır. Fotoğraf at."))
    p.append(S("Aşama 1: <b>asama1_ses_cikisi.ino</b> kodunu Blink'i yüklediğin gibi yükle. Kulaklığı modülün jakına tak, sesi kısık başlat."))
    p.append(kutu('beklenen', "Kulaklıkta temiz, sürekli bir “dııııt” sesi (La notası). LED saniyede bir yanıp söner.", 'Beklenen:'))
    p.append(kutu('not', "Ses yoksa: arka köprü 3 (XSMT) H mi? K3 ve K4 doğru mu? K6 ile K8 (LCK ve BCK) yer değiştirmiş olabilir. "
                  "Fotoğraf at, birlikte bakalım.", 'Olmazsa:'))

    # ---------------- 8
    p.append('<h2 style="margin-top:18px">8. Nektar\'ı bağla <span class="etiket">→ Aşama 2</span></h2>')
    p.append(S("USB HOST tellerinin breadboard'a ya da başka bir kabloya <b>değmediğini</b> kontrol et."))
    p.append(S("Teensy'yi USB'ye tak. Sonra Nektar'ı <b>kendi USB kablosuyla</b> dişi USB ucuna tak."))
    p.append(kutu('beklenen', "Nektar'ın ışıkları yanar. Yanmazsa <b>hemen çıkar</b> ve bana yaz.", 'Beklenen:'))
    p.append("<p>Notaları ekranda görmek Aşama 2'de, kodla olacak.</p>")
    p.append(kutu('not', "Işıklar sönük ya da titrek yanarsa: klavyenin arkasında güç adaptörü girişi varsa onu adaptörle beslemeyi deneriz. "
                  "Önce bana yaz.", 'Not:'))

    # ---------------- 9
    p.append('<h2 style="margin-top:22px">9. UMC22\'yi tek başına dene</h2>')
    p.append("<p>Bilgisayar yok. UMC22 burada sadece piezo için ön amfi.</p>")
    p.append(S("UMC22'yi <b>5V USB adaptöre</b> tak (bilgisayara değil). Işığı yanmalı."))
    p.append(S("Piezo kablosunu <b>2. girişe</b> (enstrüman girişi) tak. INST (enstrüman) düğmesi varsa açık olsun."))
    p.append(S("<b>Direct Monitor</b> düğmesini aç."))
    p.append(S("Kulaklığı UMC22'nin kulaklık çıkışına tak. Gain ve Output düğmelerini en kısıktan başlat."))
    p.append(S("Bağlamayı çal ve Gain'i yavaşça aç. Kulaklıkta bağlamayı duymalısın. Kırmızı (clip) ışık yanmasın."))
    p.append(S("Hoparlörü arkadaki çıkışlardan birine tak; ses geliyor mu bak. Sonra diğer çıkışta dene. "
               "Sesin geldiği çıkışı not et: <span class='bos'></span>", 'umc_cikis'))

    # ---------------- 10
    p.append('<h2 style="margin-top:18px">10. Ses girişi devresi: UMC22 → Teensy <span class="etiket">→ Aşama 3</span></h2>')
    p.append("<p><b>Ne işe yarar:</b> UMC22'nin sesi 0V'un etrafında artı ve eksi yönde salınır. Teensy ise sadece "
             "0 ile 3,3V arasını okuyabilir. Bu devre sesi <b>1,65V'un</b> (3,3V'un yarısı) etrafına taşır. "
             "Max'teki gibi düşün: sese sabit bir sayı eklemek.</p>")
    p.append(sekil(svg_giris_sema(), 'Giriş devresinin şeması.'))
    p.append(tablo(['Parça', 'Görevi'], [
        ['R1 + R2 (2 × 10 kΩ)', "3,3V'u ikiye böler. Ortadaki nokta (26. sıra) sessizken ≈ 1,65V olur."],
        ['C1 (10 µF)', "Sesi geçirir, doğru akımı (DC) geçirmez. Böylece ses 1,65V'un etrafında salınır."],
        ['R3 (1 kΩ)', "Teensy'nin A2 pinini fazla gerilime karşı korur."],
    ], genislik=['28%', '72%']))
    p.append('<h3>Grup 4 – Giriş devresi (R1, R2, K9, R3, C1, K10, K11)</h3>')
    p.append(grup_blok(4, (1, 2, 3), [
        ['<b>R1</b> 10 kΩ', 'sol <b>+ ray</b>', '<b>26a</b>', "girişi 1,65V'a oturtur"],
        ['<b>R2</b> 10 kΩ', '<b>26b</b>', 'sol <b>− ray</b>', 'R1 ile birlikte'],
        ['<b>K9</b> ' + sw('#ef7d10'), '<b>26c</b>', '<b>11h</b> (Teensy A2)', 'ses girişi'],
        ['<b>R3</b> 1 kΩ', '<b>26d</b>', '<b>28d</b>', "A2'yi korur"],
        ['<b>C1</b> 10 µF', '<b>28e</b> (+, uzun bacak)', '<b>30e</b> (−, kısa bacak)', 'sesi geçirir'],
        ['<b>K10</b>', 'jak UÇ teli', '<b>30a</b>', 'ses'],
        ['<b>K11</b>', 'jak GÖVDE teli', 'sol <b>− ray</b>', 'toprak'],
    ]))
    p.append(S("<b>R1 10 kΩ</b>: sol <b>+ ray</b> → <b>26a</b>.", 'r1'))
    p.append(S("<b>R2 10 kΩ</b>: <b>26b</b> → sol <b>− ray</b>.", 'r2'))
    p.append(S("<b>K9</b> (turuncu): <b>26c</b> → <b>11h</b> (Teensy A2 = pin 16). Kablo Teensy'nin üstünden geçer.", 'a2'))
    p.append(S("<b>R3 1 kΩ</b>: <b>26d</b> → <b>28d</b>.", 'r3'))
    p.append(S("<b>C1 10 µF</b>: uzun bacak (+) → <b>28e</b>; kısa bacak (−, şeritli taraf) → <b>30e</b>.", 'c1'))
    p.append(kutu('uyari', "Kondansatörün yönü önemli. Uzun bacak (+) R3'ün olduğu 28. sıraya gider. "
                  "Ters takılırsa devre çalışmaz, kondansatör de zarar görebilir.", 'Dikkat:'))
    p.append(S("<b>K10</b> (jakın UÇ teli) → <b>30a</b>. Kondansatörün kısa bacağıyla aynı sıradadır, yani birbirine bağlanır.", 'tip'))
    p.append(S("<b>K11</b> (jakın GÖVDE teli) → sol <b>− ray</b>.", 'sleeve'))
    p.append(S("<b>Ölçüm:</b> Teensy'yi USB'ye tak. Multimetre DC V: siyah prob <b>− ray</b>, kırmızı prob <b>26e</b>. "
               "USB'yi çıkar.", 'olc'))
    p.append(kutu('beklenen', "<b>1,6–1,7V</b> arası bir değer. 0V ya da 3,3V görürsen bir direnç yanlış yerde: bana yaz.", 'Beklenen:'))
    p.append(S("Jakı UMC22'nin sesin geldiği arka çıkışına tak (bkz. adım @@UMC@@). Çıkış (Output) düğmesi <b>düşük</b> olsun."))
    p.append(S("Fotoğraf at. Aşama 3'te (ses girişi testi) birlikte deneyeceğiz."))

    # ---------------- 11
    p.append('<h2 style="margin-top:22px">11. Butonlar <span class="etiket">sonra</span></h2>')
    p.append("<p>Butonlar Aşama 6–7'de lazım olacak: pin 2, 3, 4, 5 → buton → GND. Breadboard'da yer az kaldığı için "
             "yerlerini o zaman birlikte belirleyeceğiz. <b>Şimdi buton takma.</b></p>")

    # ---------------- 12
    p.append('<div class="sayfa"></div><h2>12. Bağlantı özeti</h2>')
    a = S.ad
    p.append('@@KABLO_TABLOSU@@')
    p.append("<p>Bunlara ek olarak Nektar'ın USB telleri Teensy'nin USB HOST deliklerine lehimlidir (L2).</p>")
    p.append('<h3>Bitince böyle görünür</h3>')
    p.append('@@BITMIS@@')
    p.append('<h3>Sorun giderme</h3>')
    p.append(tablo(['Belirti', 'Olası neden', 'Ne yap'], [
        ["Bilgisayar Teensy'yi görmüyor", 'Kablo sadece şarj ediyor', 'Başka bir micro USB kablo dene.'],
        ['Upload başlamıyor', 'Port seçili değil', 'Tools &gt; Port. Olmazsa beyaz düğmeye bir kez bas.'],
        ["Teensy breadboard'a girmiyor", 'Pinler eğri ya da sütun yanlış', 'Pinleri düzelt; sol c, sağ g sütunu.'],
        ["PCM5102A'dan ses yok", 'Köprü 3 (XSMT) H değil; VIN/GND; BCK ile LCK ters; DIN yanlış pinde', 'Kabloları özet tablosuyla karşılaştır, fotoğraf at.'],
        ['Seste cızırtı, kesilme', 'Gevşek kablo', 'Kabloları deliğe sonuna kadar bastır.'],
        ["26e'de 1,65V yok", 'R1 ya da R2 yanlış yerde; 3.3V kablosu yanlış', 'Şu adımları kontrol et: ' + str(a['v33']) + ', ' + str(a['r1']) + ', ' + str(a['r2']) + '.'],
        ["Nektar'ın ışıkları yanmıyor", 'USB HOST lehimi; 5V/GND', '<b>Hemen çıkar</b>, bana yaz.'],
        ["UMC22'den Teensy'ye ses gitmiyor", 'Yanlış çıkış; Direct Monitor kapalı', 'Bölüm 9\'u tekrar yap.'],
        ['Teensy ısınıyor', '<b>Kısa devre</b>', '<b>Hemen USB\'yi çıkar</b>, bana fotoğraf at.'],
    ], genislik=['28%', '38%', '34%']))
    p.append('<h3>Son kontrol</h3>')
    for t in ["Aşama 0 (Blink) çalıştı.", "Düz pinler alındı ve lehimlendi (L1–L5).",
              "PCM5102A'nın iki yüzünün fotoğrafı gönderildi.", "Ses çıkışı kablolandı (K3–K8).",
              "Nektar'ın ışıkları yandı.", "UMC22 tek başına çalıştı; sesin geldiği çıkış not edildi.",
              "Giriş devresi kuruldu; 26e'de ≈ 1,65V ölçüldü.", "Breadboard'un üstten fotoğrafı çekildi (bana ve tez için)."]:
        p.append(adim('✓', t))

    html_ = '\n'.join(p)
    html_ = html_.replace('@@UMC@@', str(S.ad['umc_cikis']))
    html_ = html_.replace('@@KABLO_TABLOSU@@', kablo_tablosu(S.ad))
    html_ = html_.replace('@@BITMIS@@', sekil(svg_tahta((1, 2, 3, 4), (), False, '360'),
                                              'Bitince breadboard böyle görünür (hepsi bir arada).'))
    return belge('Bağlama Synth – Devre Kurulumu', html_)


if __name__ == '__main__':
    import sys
    import os
    hedef = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    with open(os.path.join(hedef, 'devre_kurulumu.html'), 'w', encoding='utf-8') as f:
        f.write(uret())
    print('devre_kurulumu.html yazıldı')
