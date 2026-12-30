# -*- coding: utf-8 -*-
"""Max gen~ rehberi: temalar ve aşamalar."""
from cizim import (belge, adim, kutu, sekil, tablo, svg_ac, T, R, L, ok_tanimi, ok, Yama, TEMA_RENK)

# ------------------------------------------------------------------ gen~ yamasının son hâli
# (kimlik, ilk tema, son tema, x, y, yazı, giriş sayısı, çıkış sayısı, genişlik)
GEN = [
    ('in1', 1, 9, 100, 15, 'in 1', 0, 1, None),
    ('cycle', 1, 9, 290, 60, 'cycle', 2, 2, None),
    ('phasor', 1, 9, 100, 105, 'phasor', 2, 1, None),
    ('s_mul', 1, 9, 100, 150, '* 2', 2, 1, None),
    ('s_sub', 1, 9, 100, 195, '- 1', 2, 1, None),
    ('q_gt', 1, 9, 160, 195, '> 0.5', 2, 1, None),
    ('t_abs', 1, 9, 40, 245, 'abs', 1, 1, None),
    ('t_mul', 1, 9, 40, 290, '* 2', 2, 1, None),
    ('t_sub', 1, 9, 40, 335, '- 1', 2, 1, None),
    ('q_mul', 1, 9, 160, 245, '* 2', 2, 1, None),
    ('q_sub', 1, 9, 160, 290, '- 1', 2, 1, None),
    ('p_dalga', 1, 9, 260, 260, 'param dalga 1 @min 1 @max 4', 0, 1, None),
    ('sel', 1, 9, 100, 400, 'selector 4', 5, 1, 96),
    ('out1_1', 1, 1, 100, 470, 'out 1', 1, 0, None),
    ('p_kesim', 2, 9, 480, 15, 'param kesim 3000 @min 20 @max 12000', 0, 1, None),
    ('f_mul', 2, 9, 480, 60, '* 6.283185', 2, 1, None),
    ('f_sr', 2, 9, 600, 95, 'samplerate', 0, 1, None),
    ('f_div', 2, 9, 480, 130, '/', 2, 1, None),
    ('f_neg', 2, 9, 480, 175, '* -1', 2, 1, None),
    ('f_exp', 2, 9, 480, 220, 'exp', 1, 1, None),
    ('f_rsub', 2, 9, 480, 265, '!- 1', 2, 1, None),
    ('hist', 2, 9, 20, 450, 'history', 1, 1, None),
    ('mix', 2, 9, 100, 500, 'mix', 3, 1, 72),
    ('out1_2', 2, 2, 100, 590, 'out 1', 1, 0, None),
    ('in2', 3, 9, 230, 400, 'in 2', 0, 1, None),
    ('p_atak', 3, 9, 300, 460, 'param atak 20 @min 1 @max 5000', 0, 1, None),
    ('p_bitis', 3, 9, 550, 460, 'param bitis 300 @min 1 @max 5000', 0, 1, None),
    ('msA', 3, 9, 300, 510, 'mstosamps', 1, 1, None),
    ('msB', 3, 9, 550, 510, 'mstosamps', 1, 1, None),
    ('slide', 3, 9, 300, 570, 'slide', 3, 1, 72),
    ('env', 3, 9, 100, 630, '*', 2, 1, None),
    ('out1_3', 3, 3, 100, 690, 'out 1', 1, 0, None),
    ('p_sev', 4, 9, 300, 650, 'param seviye 0.8 @min 0 @max 1', 0, 1, None),
    ('lvl', 4, 9, 100, 700, '*', 2, 1, None),
    ('clip', 4, 9, 100, 750, 'clip -1 1', 3, 1, None),
    ('out1_4', 4, 9, 100, 800, 'out 1', 1, 0, None),
]
# (kaynak, çıkış, hedef, giriş, ilk tema, son tema, ara noktalar)
GEN_K = [
    ('in1', 0, 'phasor', 0, 1, 9, ()),
    ('in1', 0, 'cycle', 0, 1, 9, ()),
    ('phasor', 0, 's_mul', 0, 1, 9, ()),
    ('s_mul', 0, 's_sub', 0, 1, 9, ()),
    ('s_sub', 0, 't_abs', 0, 1, 9, ()),
    ('t_abs', 0, 't_mul', 0, 1, 9, ()),
    ('t_mul', 0, 't_sub', 0, 1, 9, ()),
    ('phasor', 0, 'q_gt', 0, 1, 9, ((150, 135),)),
    ('q_gt', 0, 'q_mul', 0, 1, 9, ()),
    ('q_mul', 0, 'q_sub', 0, 1, 9, ()),
    ('p_dalga', 0, 'sel', 0, 1, 9, ()),
    ('s_sub', 0, 'sel', 1, 1, 9, ()),
    ('t_sub', 0, 'sel', 2, 1, 9, ()),
    ('q_sub', 0, 'sel', 3, 1, 9, ()),
    ('cycle', 0, 'sel', 4, 1, 9, ()),
    ('sel', 0, 'out1_1', 0, 1, 1, ()),
    ('p_kesim', 0, 'f_mul', 0, 2, 9, ()),
    ('f_mul', 0, 'f_div', 0, 2, 9, ()),
    ('f_sr', 0, 'f_div', 1, 2, 9, ()),
    ('f_div', 0, 'f_neg', 0, 2, 9, ()),
    ('f_neg', 0, 'f_exp', 0, 2, 9, ()),
    ('f_exp', 0, 'f_rsub', 0, 2, 9, ()),
    ('f_rsub', 0, 'mix', 2, 2, 9, ()),
    ('sel', 0, 'mix', 1, 2, 9, ()),
    ('hist', 0, 'mix', 0, 2, 9, ()),
    ('mix', 0, 'hist', 0, 2, 9, ((104.5, 535), (8, 535), (8, 440), (24.5, 440))),
    ('mix', 0, 'out1_2', 0, 2, 2, ()),
    ('p_atak', 0, 'msA', 0, 3, 9, ()),
    ('p_bitis', 0, 'msB', 0, 3, 9, ()),
    ('in2', 0, 'slide', 0, 3, 9, ()),
    ('msA', 0, 'slide', 1, 3, 9, ()),
    ('msB', 0, 'slide', 2, 3, 9, ()),
    ('mix', 0, 'env', 0, 3, 9, ()),
    ('slide', 0, 'env', 1, 3, 9, ()),
    ('env', 0, 'out1_3', 0, 3, 3, ()),
    ('env', 0, 'lvl', 0, 4, 9, ()),
    ('p_sev', 0, 'lvl', 1, 4, 9, ()),
    ('lvl', 0, 'clip', 0, 4, 9, ()),
    ('clip', 0, 'out1_4', 0, 4, 9, ()),
]


def gen_sekli(tema, son=False, olcek=0.82):
    y = Yama(gen=True)
    for (k, t1, t2, x, yy, yazi, nin, nout, w) in GEN:
        if t1 <= tema <= t2:
            yeni = (t1 == tema) and not son and not k.startswith('out1')
            eski = (t1 < tema) and not son
            y.kutu(k, x, yy, yazi, nin, nout, w=w, yeni=yeni, eski=eski, tema=t1)
    for (a, ao, b, bi, t1, t2, via) in GEN_K:
        if t1 <= tema <= t2:
            yeni = (t1 == tema) and not son
            eski = (t1 < tema) and not son
            y.kablo(a, ao, b, bi, via=via, yeni=yeni, eski=eski)
    if tema == 1 and not son:
        y.not_(205, 415, '← sıra: seçim · testere · üçgen · kare · sinüs', 10)
    if tema == 2 and not son:
        y.not_(180, 516, '← sol: önceki · orta: yeni ses · sağ: katsayı', 10)
    if tema == 3 and not son:
        y.not_(380, 586, '← sol: hedef · orta: atak · sağ: bitiş', 10)
    return y.ciz(tema_renk=son, olcek=olcek)


def ana_tema1():
    y = Yama(gen=False)
    y.kutu('num', 20, 15, '220', 1, 2, 'num', yeni=True)
    for i, x in enumerate((100, 172, 244, 316)):
        y.kutu(f'm{i}', x, 15, f'dalga {i + 1}', 2, 1, 'msg', yeni=True)
    y.kutu('sigF', 20, 70, 'sig~', 1, 1, yeni=True)
    y.kutu('gen', 20, 140, 'gen~ @exportname baglama_synth', 1, 1)
    y.kutu('amp', 20, 195, '*~ 0.2', 2, 1, yeni=True)
    y.kutu('dac', 20, 250, '', 2, 0, 'ezdac', yeni=True)
    y.kablo('num', 0, 'sigF', 0, yeni=True)
    for i in range(4):
        ox = y.cikis(f'm{i}', 0)[0]
        y.kablo(f'm{i}', 0, 'gen', 0, via=((ox, 118),), yeni=True)
    y.kablo('sigF', 0, 'gen', 0, sinyal=True, yeni=True)
    y.kablo('gen', 0, 'amp', 0, sinyal=True, yeni=True)
    y.kablo('amp', 0, 'dac', 0, sinyal=True, yeni=True)
    y.kablo('amp', 0, 'dac', 1, sinyal=True, yeni=True)
    y.not_(80, 265, '← ezdac~ (hoparlör düğmesi)', 10)
    y.not_(140, 212, '← sesi kısar', 10)
    return y.ciz(olcek=0.8)


def ana_tema3():
    y = Yama(gen=False)
    y.kutu('num', 20, 15, '220', 1, 2, 'num', eski=True)
    y.kutu('sigF', 20, 70, 'sig~', 1, 1, eski=True)
    y.kutu('m1', 150, 15, '1', 2, 1, 'msg', yeni=True)
    y.kutu('m0', 190, 15, '0', 2, 1, 'msg', yeni=True)
    y.kutu('sigG', 150, 70, 'sig~', 1, 1, yeni=True)
    y.kutu('mA', 260, 15, 'atak 2000', 2, 1, 'msg', yeni=True)
    y.kutu('mB', 350, 15, 'bitis 2000', 2, 1, 'msg', yeni=True)
    y.kutu('gen', 20, 140, 'gen~ @exportname baglama_synth', 2, 1)
    y.kutu('amp', 20, 195, '*~ 0.2', 2, 1, eski=True)
    y.kutu('dac', 20, 250, '', 2, 0, 'ezdac', eski=True)
    y.kablo('num', 0, 'sigF', 0, eski=True)
    y.kablo('sigF', 0, 'gen', 0, sinyal=True, eski=True)
    y.kablo('m1', 0, 'sigG', 0, yeni=True)
    y.kablo('m0', 0, 'sigG', 0, yeni=True)
    y.kablo('sigG', 0, 'gen', 1, sinyal=True, yeni=True)
    for k in ('mA', 'mB'):
        ox = y.cikis(k, 0)[0]
        y.kablo(k, 0, 'gen', 0, via=((ox, 118),), yeni=True)
    y.kablo('gen', 0, 'amp', 0, sinyal=True, eski=True)
    y.kablo('amp', 0, 'dac', 0, sinyal=True, eski=True)
    y.kablo('amp', 0, 'dac', 1, sinyal=True, eski=True)
    y.not_(262, 160, '← artık 2 giriş var: sağ giriş = gürlük', 10)
    return y.ciz(olcek=0.8)


def ana_tema5a():
    y = Yama(gen=False)
    y.kutu('notein', 20, 15, 'notein', 1, 3, yeni=True)
    y.kutu('mtof', 20, 65, 'mtof', 1, 1, yeni=True)
    y.kutu('div', 110, 65, '/ 127.', 2, 1, yeni=True)
    y.kutu('num', 400, 15, '220', 1, 2, 'num', eski=True)
    y.kutu('m1', 470, 15, '1', 2, 1, 'msg', eski=True)
    y.kutu('m0', 505, 15, '0', 2, 1, 'msg', eski=True)
    y.kutu('sigF', 20, 125, 'sig~', 1, 1, eski=True)
    y.kutu('sigG', 110, 125, 'sig~', 1, 1, eski=True)
    y.kutu('gen', 20, 185, 'gen~ @exportname baglama_synth', 2, 1)
    y.kutu('amp', 20, 245, '*~ 0.2', 2, 1, eski=True)
    y.kutu('dac', 20, 295, '', 2, 0, 'ezdac', eski=True)
    y.kablo('notein', 0, 'mtof', 0, yeni=True)
    y.kablo('notein', 1, 'div', 0, yeni=True)
    y.kablo('mtof', 0, 'sigF', 0, yeni=True)
    y.kablo('div', 0, 'sigG', 0, yeni=True)
    y.kablo('num', 0, 'sigF', 0, eski=True)
    y.kablo('m1', 0, 'sigG', 0, eski=True)
    y.kablo('m0', 0, 'sigG', 0, eski=True)
    y.kablo('sigF', 0, 'gen', 0, sinyal=True, eski=True)
    y.kablo('sigG', 0, 'gen', 1, sinyal=True, eski=True)
    y.kablo('gen', 0, 'amp', 0, sinyal=True, eski=True)
    y.kablo('amp', 0, 'dac', 0, sinyal=True, eski=True)
    y.kablo('amp', 0, 'dac', 1, sinyal=True, eski=True)
    y.not_(88, 28, '← Nektar', 10)
    y.not_(170, 80, '← hız / 127', 10)
    y.not_(400, 8, 'klavyesiz test (eski)', 10, '#bbbbbb')
    return y.ciz(olcek=0.9)


AYAR = [('dalga', 'num', '1', 'dalga (1–4)'), ('kesim', 'flo', '3000.', 'kesim (Hz)'),
        ('atak', 'flo', '20.', 'atak (ms)'), ('bitis', 'flo', '300.', 'bitis (ms)'),
        ('seviye', 'flo', '0.8', 'seviye (0–1)')]


def ana_tema5b():
    y = Yama(gen=False)
    for i, (ad, tur, deger, etiket) in enumerate(AYAR):
        x = 20 + i * 125
        y.not_(x, 12, etiket, 10.5, '#dcdcdc')
        y.kutu(f'n{i}', x, 22, deger, 1, 2, tur, yeni=True)
        y.kutu(f'p{i}', x, 70, f'prepend {ad}', 1, 1, yeni=True)
        y.kutu(f's{i}', x, 118, 's ayar', 1, 0, yeni=True)
        y.kablo(f'n{i}', 0, f'p{i}', 0, yeni=True)
        y.kablo(f'p{i}', 0, f's{i}', 0, yeni=True)
    y.kutu('r', 20, 180, 'r ayar', 0, 1, yeni=True)
    y.kutu('gen', 20, 230, 'gen~ @exportname baglama_synth', 2, 1)
    y.kablo('r', 0, 'gen', 0, yeni=True)
    y.not_(100, 196, '← s ayar ile r ayar arasında kablo yok: kablosuz bağlantı', 10)
    return y.ciz(olcek=0.9)


def ana_tema5c():
    y = Yama(gen=False)
    y.kutu('ctl', 20, 15, 'ctlin', 1, 3, yeni=True)
    y.kutu('nv', 20, 70, '64', 1, 2, 'num', yeni=True)
    y.kutu('nc', 100, 70, '74', 1, 2, 'num', yeni=True)
    y.kablo('ctl', 0, 'nv', 0, yeni=True)
    y.kablo('ctl', 1, 'nc', 0, yeni=True)
    y.not_(20, 112, 'değer', 10)
    y.not_(100, 112, 'CC numarası', 10)
    y.kutu('c74', 260, 15, 'ctlin 74', 1, 2, yeni=True)
    y.kutu('scl', 260, 65, 'scale 0 127 100 8000', 6, 1, yeni=True)
    y.kutu('pk', 260, 115, 'prepend kesim', 1, 1, yeni=True)
    y.kutu('sa', 260, 165, 's ayar', 1, 0, yeni=True)
    y.kablo('c74', 0, 'scl', 0, yeni=True)
    y.kablo('scl', 0, 'pk', 0, yeni=True)
    y.kablo('pk', 0, 'sa', 0, yeni=True)
    y.not_(340, 30, '← 74 yerine kendi potunun numarası', 10)
    y.not_(20, 150, 'Önce: numarayı bul', 10.5, '#ffd27f')
    y.not_(260, 205, 'Sonra: potu bağla', 10.5, '#ffd27f')
    return y.ciz(olcek=0.9)


def ana_tema6():
    y = Yama(gen=False)
    y.kutu('ex', 20, 15, 'exportcode', 2, 1, 'msg', yeni=True)
    y.kutu('r', 130, 15, 'r ayar', 0, 1, eski=True)
    y.kutu('gen', 20, 70, 'gen~ @exportname baglama_synth', 2, 1)
    y.kablo('ex', 0, 'gen', 0, yeni=True)
    y.kablo('r', 0, 'gen', 0, eski=True)
    return y.ciz(olcek=0.9)


def ana_son():
    y = Yama(gen=False)
    y.kutu('notein', 20, 15, 'notein', 1, 3)
    y.kutu('mtof', 20, 65, 'mtof', 1, 1)
    y.kutu('div', 110, 65, '/ 127.', 2, 1)
    y.kutu('num', 400, 15, '220', 1, 2, 'num')
    y.kutu('m1', 470, 15, '1', 2, 1, 'msg')
    y.kutu('m0', 505, 15, '0', 2, 1, 'msg')
    y.kutu('sigF', 20, 125, 'sig~', 1, 1)
    y.kutu('sigG', 110, 125, 'sig~', 1, 1)
    y.kutu('r', 300, 125, 'r ayar', 0, 1)
    y.kutu('ex', 380, 125, 'exportcode', 2, 1, 'msg')
    y.kutu('gen', 20, 185, 'gen~ @exportname baglama_synth', 2, 1)
    y.kutu('amp', 20, 245, '*~ 0.2', 2, 1)
    y.kutu('dac', 20, 295, '', 2, 0, 'ezdac')
    for a, ao, b, bi, sig in (('notein', 0, 'mtof', 0, 0), ('notein', 1, 'div', 0, 0), ('mtof', 0, 'sigF', 0, 0),
                              ('div', 0, 'sigG', 0, 0), ('num', 0, 'sigF', 0, 0), ('m1', 0, 'sigG', 0, 0),
                              ('m0', 0, 'sigG', 0, 0), ('r', 0, 'gen', 0, 0), ('ex', 0, 'gen', 0, 0),
                              ('sigF', 0, 'gen', 0, 1), ('sigG', 0, 'gen', 1, 1), ('gen', 0, 'amp', 0, 1),
                              ('amp', 0, 'dac', 0, 1), ('amp', 0, 'dac', 1, 1)):
        y.kablo(a, ao, b, bi, sinyal=bool(sig))
    for i, (ad, tur, deger, etiket) in enumerate(AYAR):
        x = 100 + i * 120
        y.not_(x, 362, etiket, 10, '#dcdcdc')
        y.kutu(f'n{i}', x, 372, deger, 1, 2, tur)
        y.kutu(f'p{i}', x, 415, f'prepend {ad}', 1, 1)
        y.kutu(f's{i}', x, 460, 's ayar', 1, 0)
        y.kablo(f'n{i}', 0, f'p{i}', 0)
        y.kablo(f'p{i}', 0, f's{i}', 0)
    y.not_(88, 28, '← Nektar', 10)
    y.not_(400, 8, 'klavyesiz test', 10, '#bbbbbb')
    return y.ciz(olcek=0.9)


def svg_genel():
    o = [svg_ac(700, 260), ok_tanimi('okg')]
    def kutu_(x, y, w, h, ust, alt, renk):
        return (R(x, y, w, h, fill=renk, stroke='#333', sw=1.2, rx=7)
                + T(x + w / 2, y + 19, ust, 11.5, '#111', 'middle', 'bold')
                + T(x + w / 2, y + 35, alt, 10, '#333', 'middle'))
    o.append(kutu_(8, 30, 92, 46, 'in 1', 'frekans (Hz)', '#e3ecf8'))
    o.append(kutu_(126, 30, 104, 46, 'Tema 1', 'dalgalar', '#dcebff'))
    o.append(kutu_(256, 30, 104, 46, 'Tema 2', 'filtre', '#ffe9d6'))
    o.append(kutu_(386, 30, 64, 46, '×', 'zarf', '#ddf7e6'))
    o.append(kutu_(476, 30, 110, 46, 'Tema 4', '× seviye, clip', '#f1e6ff'))
    o.append(kutu_(612, 30, 80, 46, 'out 1', 'ses', '#e3ecf8'))
    o.append(kutu_(8, 112, 92, 46, 'in 2', 'gürlük (0–1)', '#e3ecf8'))
    o.append(kutu_(256, 112, 104, 46, 'Tema 3', 'zarf (slide)', '#ddf7e6'))
    for x1, x2 in ((100, 124), (230, 254), (360, 384), (450, 474), (586, 610)):
        o.append(ok(x1, 53, x2, 53, 'okg'))
    o.append(ok(100, 135, 254, 135, 'okg'))
    o.append(f'<path d="M360,135 L418,135 L418,80" stroke="#333" stroke-width="1.6" fill="none" marker-end="url(#okg)"/>')
    o.append(T(350, 20, 'gen~ içi: Tema 1–4', 12, '#1f3b57', 'middle', 'bold'))
    o.append(R(4, 8, 692, 160, fill='none', stroke='#1f3b57', sw=1.5, rx=10, ek='stroke-dasharray="6 4"'))
    o.append(R(8, 190, 330, 58, fill='#fff7e0', stroke='#333', sw=1.2, rx=7))
    o.append(T(173, 212, 'Tema 5 – ana patch', 11.5, '#111', 'middle', 'bold'))
    o.append(T(173, 230, 'Nektar → notein → gen~ → hoparlör; ayar kutuları', 10, '#333', 'middle'))
    o.append(R(362, 190, 330, 58, fill='#fff7e0', stroke='#333', sw=1.2, rx=7))
    o.append(T(527, 212, 'Tema 6 – dışa aktarma', 11.5, '#111', 'middle', 'bold'))
    o.append(T(527, 230, 'gen~ → exportcode → C++ dosyaları → Teensy', 10, '#333', 'middle'))
    o.append('</svg>')
    return ''.join(o)


# ------------------------------------------------------------------ belge


def asama(baslik, adimlar, ek_once='', ek_sonra=''):
    govde = ''.join(adim(i + 1, a) for i, a in enumerate(adimlar))
    return f'<div class="asama"><h3>{baslik}</h3>{ek_once}{govde}{ek_sonra}</div>'


def tema4_6():
    """Tema 4–6 bölümleri (tek kaynaklı patch rehberi de kullanır)."""
    p = []
    # ---------------- Tema 4
    p.append('<div class="sayfa"></div><h2>Tema 4 – Çıkış <span class="etiket">PDF Adım 4</span></h2>')
    p.append("<p><b>Amaç:</b> Ana ses seviyesi ve taşma koruması. Bu temadan sonra gen~ yaması <b>tamam</b>.</p>")
    p.append(sekil(gen_sekli(4), 'Tema 4 sonunda gen~ penceresi: yamanın son hâli.'))
    p.append(asama('Aşama 4.1 – Objeleri aç', [
        "<code>param seviye 0.8 @min 0 @max 1</code>.",
        "İkinci bir <code>*</code>.",
        "<code>clip -1 1</code>.",
    ]))
    p.append(asama('Aşama 4.2 – Kablolar', [
        "Tema 3'teki <code>*</code> → <code>out 1</code> kablosunu sil.",
        "Tema 3'teki <code>*</code> → yeni <code>*</code> <b>sol</b> giriş.",
        "<code>param seviye</code> → yeni <code>*</code> <b>sağ</b> giriş.",
        "Yeni <code>*</code> → <code>clip -1 1</code> (sol giriş).",
        "<code>clip -1 1</code> → <code>out 1</code>.",
    ], ek_sonra=kutu('neden', "<code>clip -1 1</code> sesin −1 ile +1 dışına taşmasını engeller. Teensy'de taşan ses "
                               "cızırtılı bir bozulmaya (dijital distorsiyon) yol açar.", 'Neden:')))
    p.append(asama('Aşama 4.3 – Deneme', [
        "Ana patch'e 3 mesaj kutusu: <code>seviye 0.2</code>, <code>seviye 1</code>, <code>seviye 0</code> → gen~ <b>sol</b> giriş.",
        "<code>1</code>'e tıkla (ses açılsın), sonra seviye mesajlarına sırayla tıkla.",
    ], ek_sonra=kutu('beklenen', "0.2: kısık · 1: yüksek · 0: ses yok.", 'Beklenen:')
        + kutu('foto', "gen~ yaması bitti. gen~ penceresinin <b>tam ekran görüntüsünü</b> al: tezin ana şekli bu olacak.", 'Tez için:')))

    # ---------------- Tema 5
    p.append('<div class="sayfa"></div><h2>Tema 5 – Max\'te Nektar ile çalma <span class="etiket">PDF Adım 5</span></h2>')
    p.append("<p><b>Amaç:</b> Klavyeyle çalmak ve ayarları canlı değiştirmek. Bu tema ana patch'te yapılır, gen~ içine dokunmuyoruz.</p>")
    p.append(asama('Aşama 5.1 – Nektar\'ı Max\'e tanıt', [
        "Nektar'ı USB ile bilgisayara tak.",
        "Max'te <b>Options &gt; MIDI Setup…</b> aç. Listede <b>Impact LX88+</b> satırları <b>On</b> (açık) olsun. Pencereyi kapat.",
    ]))
    p.append(asama('Aşama 5.2 – Nota → frekans', [
        "<b>N</b> → <code>notein</code>. Altına <code>mtof</code>.",
        "<code>notein</code> <b>sol</b> çıkış → <code>mtof</code>.",
        "<code>mtof</code> → frekans <code>sig~</code>'i (Tema 1'deki; yeni <code>sig~</code> açma).",
    ], ek_once=sekil(ana_tema5a(), 'Nektar bağlantısı. Eski test kutuları kalabilir.')))
    p.append(asama('Aşama 5.3 – Hız → gürlük', [
        "<b>N</b> → <code>/ 127.</code> (127'den sonra nokta koy: ondalıklı bölme).",
        "<code>notein</code> <b>orta</b> çıkış → <code>/ 127.</code>.",
        "<code>/ 127.</code> → gürlük <code>sig~</code>'i (Tema 3'teki).",
    ], ek_sonra=kutu('neden', "Tuşa basınca hız 1–127 gelir; 127'ye bölünce 0–1 olur. Tuşu bırakınca hız 0 gelir, ses <code>bitis</code> süresinde kapanır.", 'Neden:')))
    p.append(asama('Aşama 5.4 – Ayar kutuları', [
        "Bir tam sayı kutusu (<b>I</b>): dalga. Dört ondalıklı kutu (<b>F</b>): kesim, atak, bitis, seviye. Üstlerine <b>C</b> ile adlarını yaz.",
        "Her kutunun altına: <code>prepend dalga</code>, <code>prepend kesim</code>, <code>prepend atak</code>, <code>prepend bitis</code>, <code>prepend seviye</code>.",
        "Her <code>prepend</code>'in altına bir <code>s ayar</code>.",
        "gen~'in yanına <code>r ayar</code> → gen~ <b>sol</b> giriş.",
        "İstersen eski <code>dalga 1</code>, <code>kesim 200</code> gibi mesaj kutularını sil.",
    ], ek_once=sekil(ana_tema5b(), 'Ayar kutuları.'),
        ek_sonra=kutu('neden', "<code>prepend</code> sayının önüne adı ekler: 3000 → <code>kesim 3000</code>. <code>s ayar</code> / <code>r ayar</code> "
                               "kablosuz bağlantıdır: <code>s</code>'ye giren her şey <code>r</code>'den çıkar.", 'Neden:')))
    p.append(asama('Aşama 5.5 – Deneme', [
        "Kilitle, <code>ezdac~</code>'ı aç. Nektar'da bir tuşa bas ve basılı tut.",
        "Tuşu bırak.",
        "Ayar kutularını fareyle sürükle.",
    ], ek_sonra=kutu('beklenen', "Tuşun perdesinden ses çıkar; bırakınca <code>bitis</code> süresinde kapanır; kutuları sürükleyince ses değişir.", 'Beklenen:')
        + kutu('not', "<b>Tek tuşla çal.</b> Bu test tek seslidir (monofonik): iki tuşa basıp ilkini bırakırsan ses kesilir. Bu normal; "
                      "Teensy'de çok sesli yapacağız.<br>Kutular açılışta 0 gösterir. Dokunmazsan gen~ kendi başlangıç değerlerini kullanır. "
                      "<code>seviye</code> kutusu 0'da kalırsa ses gelmez.", 'Bil:')))
    p.append(asama('Aşama 5.6 – (İsteğe bağlı) Potlar ve CC numaraları', [
        "<code>ctlin</code> → iki tam sayı kutusu: sol çıkış = değer, orta çıkış = CC numarası.",
        "Nektar'daki her potu ve faderi biraz çevir. Görünen CC numarasını aşağıdaki tabloya yaz.",
        "Padler genelde nota gönderir: <code>notein</code>'in sol çıkışına bir sayı kutusu bağla, pada vur, nota numarasını yaz.",
        "Bir potu bağla: <code>ctlin 74</code> (74 yerine kendi numaran) → <code>scale 0 127 100 8000</code> → <code>prepend kesim</code> → <code>s ayar</code>.",
    ], ek_once=sekil(ana_tema5c(), 'Solda numarayı bulmak, sağda bir potu kesime bağlamak.'),
        ek_sonra=kutu('not', "Pot çevirince sayı değişmiyorsa Nektar'ın <b>Mixer</b>, <b>Inst</b> ya da <b>Preset</b> düğmelerinden birine basıp tekrar dene. "
                             "Olmazsa bana yaz. Bu numaralar <b>Teensy Aşama 2</b>'de lazım olacak.", 'Not:')
        + tablo(['Kontrol', 'Numara', 'Kontrol', 'Numara', 'Kontrol', 'Numara'],
                [[f'Pot {i}', '<span class="bos" style="min-width:40px"></span>',
                  f'Fader {i}', '<span class="bos" style="min-width:40px"></span>',
                  (f'Pad {i}' if i <= 4 else ('Fader 9' if i == 5 else '')),
                  ('<span class="bos" style="min-width:40px"></span>' if i <= 5 else '')] for i in range(1, 9)])))
    p.append(kutu('foto', "Ana patch'in ekran görüntüsünü al. Nektar'la çalarken telefonla 20–30 saniyelik bir video çek.", 'Tez için:'))

    # ---------------- Tema 6
    p.append('<div class="sayfa"></div><h2>Tema 6 – Dışa aktarma (C++) <span class="etiket">PDF Adım 6</span></h2>')
    p.append("<p><b>Amaç:</b> gen~ yamasını Teensy'nin anlayacağı C++ koduna çevirmek.</p>")
    p.append(kutu('neden', "Teensy Max'i çalıştıramaz, ama gen~'in ürettiği C++ kodunu çalıştırabilir. Aşama 2b'de bu kodu "
                  "<code>AudioGenSynth</code> adlı bir Teensy ses nesnesinin içine yerleştireceğim. Tezdeki akış: "
                  "<b>Max gen~'de tasarım → C++ → Teensy'de bilgisayarsız çalışma</b>.", 'Neden:'))
    p.append(asama('Aşama 6.1 – Klasör hazır mı?', [
        "baglama_synth klasörünün içinde boş bir <b>gen_export</b> klasörü olsun (Tema 0). Yoksa şimdi aç.",
        "gen~ kutusunun yazısı tam olarak şu olmalı: <code>gen~ @exportname baglama_synth</code>.",
    ]))
    p.append(asama('Aşama 6.2 – Export Folder\'ı seç', [
        "Kilidi aç (Ctrl/Cmd+E). gen~ kutusuna <b>bir kez</b> tıkla (seç).",
        "Inspector'ı aç (Ctrl/Cmd+I). Arama kutusuna <b>export</b> yaz.",
        "<b>Export Folder</b> satırında <b>Choose</b>'a tıkla ve <b>gen_export</b> klasörünü seç.",
        "<b>Export Name</b> satırında <b>baglama_synth</b> yazdığını gör.",
    ], ek_sonra='<div class="inspector"><b>Inspector – gen~</b> (örnek görünüm)<table>'
        '<tr><td style="width:32%">Export Folder</td><td><span class="btn">Choose…</span> …/baglama_synth/gen_export</td></tr>'
        '<tr><td>Export Name</td><td>baglama_synth</td></tr></table></div>'
        '<p class="kucuk">Satır adları Max sürümüne göre biraz farklı olabilir.</p>'))
    p.append(asama('Aşama 6.3 – exportcode', [
        "Ana patch'e bir mesaj kutusu: <code>exportcode</code> → gen~ <b>sol</b> giriş.",
        "Kilitle ve <code>exportcode</code>'a tıkla.",
        "Max Console'u aç (Ctrl/Cmd+Shift+M). Kırmızı hata olmamalı.",
    ], ek_once=sekil(ana_tema6(), 'exportcode mesajı.')))
    p.append(asama('Aşama 6.4 – Klasörü kontrol et', [
        "gen_export klasörünü aç. İçinde şunlar olmalı:",
    ], ek_sonra="""<pre>gen_export/
├── baglama_synth.cpp
├── baglama_synth.h
└── gen_dsp/
    ├── genlib.cpp, genlib.h
    ├── genlib_common.h, genlib_exportfunctions.h, genlib_ops.h
    └── json.c, json.h, json_builder.c, json_builder.h …</pre>
<p class="kucuk">Adlar Max sürümüne göre biraz farklı olabilir. Önemli olan <code>baglama_synth.cpp</code>, <code>baglama_synth.h</code> ve <code>gen_dsp</code> klasörü.</p>"""))
    p.append(asama('Aşama 6.5 – Bana gönder', [
        "gen_export klasörünü sıkıştır. Windows: sağ tık &gt; Gönder &gt; Sıkıştırılmış klasör. Mac: sağ tık &gt; Sıkıştır.",
        "Zip dosyasını bu sohbete ekle. Olmazsa GitHub'daki <b>Patch</b> deposuna <b>Add file &gt; Upload files</b> ile yükle.",
        "Patch'i kaydet (Ctrl/Cmd+S).",
    ], ek_sonra=kutu('not', "gen~'de sonradan bir şey değiştirirsen <code>exportcode</code>'a tekrar tıkla ve klasörü yeniden gönder.", 'Not:')
        + kutu('foto', "Inspector'daki Export ayarının ve gen_export klasörünün ekran görüntüsünü al.", 'Tez için:')))

    return p


def uret():
    p = []
    p.append("""
<div class="kapak">
<h1>Max gen~ Rehberi</h1>
<div style="font-size:13.5pt">Temalar ve aşamalar: Bağlama Synth'in sesini Max'te kurmak, denemek ve Teensy'ye göndermek</div>
<p class="kucuk" style="margin-top:8px">Senin PDF'indeki Bölüm 1 (Adım 1–6) ile aynı sıra · Aralık 2026</p>
</div>""")
    p.append(kutu('not', "Temaları sırayla yap. Her aşamada birkaç kısa adım var. Aşamanın sonundaki <b>deneme</b> kısmını mutlaka yap. "
                  "Takılırsan bana yeri yaz, örneğin <b>“Tema 3, Aşama 3.2, adım 4”</b>. Bir ekran görüntüsü de at.", 'Nasıl kullanılır:'))
    p.append('<h3>Temalar</h3>')
    p.append(tablo(['Tema', 'Konu', 'Senin PDF\'inde', 'Bitti mi?'], [
        ['0', 'Hazırlık', '–', '☐'],
        ['1', 'Dalgalar', 'Adım 1', '☐'],
        ['2', 'Filtre', 'Adım 2', '☐'],
        ['3', 'Zarf', 'Adım 3', '☐'],
        ['4', 'Çıkış (seviye, clip)', 'Adım 4', '☐'],
        ['5', "Max'te Nektar ile çalma", 'Adım 5', '☐'],
        ['6', 'Dışa aktarma (C++)', 'Adım 6', '☐'],
        ['7', 'Tez için kayıt', '–', 'her temada'],
    ], genislik=['10%', '42%', '20%', '28%']))
    p.append(kutu('not', "Patch'i baştan kuruyorsan Tema 0–3 için <b>max_baslangic.pdf</b>'i kullan: orada her aşamanın ayrı çizimi var. "
                  "Sonra bu rehberde Tema 4'ten devam et.", 'Baştan mı kuruyorsun?'))
    p.append(kutu('neden', "<b>Şu an önce Max'i bitirmen daha mantıklı.</b> Devre için Teensy'ye düz pin lehimlenmesi gerekiyor; "
                  "o bitene kadar breadboard'da ilerleyemeyiz. Bu arada Max'teki temaları bitir. Teensy'deki Aşama 2b, Tema 6'da "
                  "dışa aktaracağın dosyaları kullanacak. Aşama 0 (Blink) ise lehimsiz, istediğin an yapılabilir.",
                  'Önce Max mi, önce devre mi?'))
    p.append('<h3>Ne kuruyoruz?</h3>')
    p.append(sekil(svg_genel(), "gen~ sadece sesi üretir. Perde takibi, Nektar, butonlar ve ses girişi/çıkışı Teensy'de yapılacak."))
    p.append('<h3>Kısayollar ve kurallar</h3>')
    p.append('<div class="yan"><div>' + tablo(['Tuş', 'Ne yapar'], [
        ['<b>N</b>', 'obje kutusu'], ['<b>M</b>', 'mesaj kutusu'], ['<b>I</b>', 'tam sayı kutusu'],
        ['<b>F</b>', 'ondalıklı sayı kutusu'], ['<b>C</b>', 'yorum (açıklama yazısı)'],
        ['<b>Ctrl/Cmd + E</b>', 'kilit aç / kapa'], ['<b>Ctrl/Cmd + I</b>', 'Inspector'],
        ['<b>Ctrl/Cmd + Shift + M</b>', 'Max Console'], ['<b>Ctrl/Cmd + S</b>', 'kaydet'],
    ], genislik=['45%', '55%']) + '</div><div>' + kutu('uyari', """<ul>
<li>gen~ içinde <b>mesaj kutusu yok</b>. Her şey obje kutusudur (<b>N</b>).</li>
<li>İşaret ile sayı arasında <b>boşluk</b>: <code>* 2</code> doğru, <code>*2</code> yanlış.</li>
<li>Adlarda <b>Türkçe harf yok</b>: <code>bitis</code> doğru, <code>bitiş</code> yanlış. Bu adlar C++ koduna geçecek.</li>
<li>param adlarını sonradan <b>değiştirme</b>: Teensy kodu bu adları kullanacak.</li>
<li>Kabloyu hangi girişe bağladığını görmek için fareyi girişin üstünde beklet.</li>
<li>Sık sık kaydet.</li>
</ul>""", 'Kurallar') + '</div></div>')
    p.append(kutu('not', "Şekillerde <b>yeşil çerçeve ve yeşil kablo</b> o temada ekleyeceğin şeyleri gösterir. "
                  "<b>Soluk</b> olanlar önceki temalardan kalanlardır. Max'te kablolar gri olur; yeşil sadece bu rehberde.", 'Şekiller:'))

    # ---------------- Tema 0
    p.append('<h2 style="margin-top:20px">Tema 0 – Hazırlık</h2>')
    p.append(asama('Aşama 0.1 – Klasör ve patch', [
        "Masaüstünde (ya da Belgeler'de) <b>baglama_synth</b> adında bir klasör aç. İçine <b>gen_export</b> adında boş bir klasör daha aç. Tema 6'da lazım olacak.",
        "Max'te <b>File &gt; New Patcher</b>.",
        "Hemen kaydet: <b>File &gt; Save As…</b> → baglama_synth klasörü → ad: <b>baglama_synth_test.maxpat</b>.",
    ]))
    p.append(asama('Aşama 0.2 – gen~ kutusu', [
        "Boş bir yere tıkla ve <b>N</b>'ye bas. Kutuya <code>gen~ @exportname baglama_synth</code> yaz. Boş bir yere tıkla.",
        "Kilitle (Ctrl/Cmd+E) ve gen~ kutusuna çift tıkla. gen~ penceresi açılır.",
        "İçeride <code>out 2</code> varsa sil. <code>in 1</code> ve <code>out 1</code> kalsın.",
    ], ek_sonra=kutu('neden', "gen~ içinde her şey <b>tek tek örnek</b> (sample) üzerinde çalışır. Bu yüzden nesnelerin adında "
                               "<code>~</code> yoktur: gen~'deki <code>phasor</code>, MSP'deki <code>phasor~</code> ile aynı işi yapar.", 'Neden:')))

    # ---------------- Tema 1
    p.append('<h2 style="margin-top:20px">Tema 1 – Dalgalar <span class="etiket">PDF Adım 1</span></h2>')
    p.append('<p><b>Amaç:</b> 4 dalga üretmek ve <code>dalga</code> param\'ıyla birini seçmek.</p>')
    p.append(sekil(gen_sekli(1), 'Tema 1 sonunda gen~ penceresi.'))
    p.append(asama('Aşama 1.1 – Testere', [
        "<code>in 1</code> → <code>phasor</code> (sol giriş).",
        "<code>phasor</code> → <code>* 2</code> → <code>- 1</code>. Bu <code>- 1</code>'in çıkışı <b>testere</b> dalgasıdır.",
    ], ek_sonra=kutu('neden', "<code>phasor</code> 0'dan 1'e çıkan bir rampa verir. <code>* 2</code> ve <code>- 1</code> bu rampayı −1 ile +1 arasına taşır. "
                               "Ses dalgası −1 ile +1 arasında olmalı.", 'Neden:')))
    p.append(asama('Aşama 1.2 – Üçgen', [
        "Testerenin <code>- 1</code> çıkışı → <code>abs</code> → <code>* 2</code> → <code>- 1</code>. Son <code>- 1</code> <b>üçgen</b> dalgadır.",
    ], ek_sonra=kutu('neden', "<code>abs</code> eksi değerleri artıya çevirir. Rampa önce iner, sonra çıkar: üçgen olur.", 'Neden:')))
    p.append(asama('Aşama 1.3 – Kare', [
        "<code>phasor</code> → <code>&gt; 0.5</code> → <code>* 2</code> → <code>- 1</code>. Son <code>- 1</code> <b>kare</b> dalgadır.",
    ], ek_sonra=kutu('neden', "<code>&gt; 0.5</code> rampanın ilk yarısında 0, ikinci yarısında 1 verir. Bu bir kare dalgadır.", 'Neden:')))
    p.append(asama('Aşama 1.4 – Sinüs', [
        "<code>in 1</code> → <code>cycle</code> (sol giriş). <code>cycle</code>'ın <b>sol</b> çıkışını kullan.",
    ], ek_sonra=kutu('neden', "<code>cycle</code>, MSP'deki <code>cycle~</code> ile aynıdır: sinüs üretir.", 'Neden:')))
    p.append(asama('Aşama 1.5 – Seçici', [
        "<code>param dalga 1 @min 1 @max 4</code> objesini aç.",
        "<code>selector 4</code> objesini aç ve girişlerini aşağıdaki tabloya göre bağla.",
        "Şimdilik <code>selector 4</code> → <code>out 1</code>. Bu kablo geçici, Tema 2'de değişecek.",
    ], ek_sonra=tablo(['selector 4 girişi (soldan)', 'Bağlanan'], [
        ['1', '<code>param dalga</code> (hangi dalga çalsın)'], ['2', 'testere'], ['3', 'üçgen'], ['4', 'kare'],
        ['5', 'sinüs (<code>cycle</code> sol çıkış)']], genislik=['40%', '60%'])))
    p.append(asama('Aşama 1.6 – Deneme (ana patch)', [
        "gen~ penceresini kapat. Ana patch'te şekildeki objeleri kur: <b>I</b> ile sayı kutusu (220), <code>sig~</code>, <code>*~ 0.2</code>, <code>ezdac~</code>.",
        "4 mesaj kutusu (<b>M</b>): <code>dalga 1</code> … <code>dalga 4</code>. Hepsini gen~'in <b>sol</b> girişine bağla.",
        "Bilgisayarın sesini kıs. Kilitle, <code>ezdac~</code>'a tıkla. Sayı kutusuna 220 yaz.",
        "<code>dalga 1</code>'den <code>dalga 4</code>'e kadar tıkla.",
    ], ek_once=sekil(ana_tema1(), 'Tema 1 denemesi için ana patch.'),
        ek_sonra=kutu('beklenen', "1 testere: parlak, vızıltılı · 2 üçgen: daha yumuşak · 3 kare: boğuk, oyun konsolu gibi · "
                                  "4 sinüs: düz, flüt gibi. Sayıyı 440 yapınca perde yükselir.", 'Beklenen:')))

    # ---------------- Tema 2
    p.append('<div class="sayfa"></div><h2>Tema 2 – Filtre <span class="etiket">PDF Adım 2</span></h2>')
    p.append('<p><b>Amaç:</b> Tiz sesleri kısmak. <code>kesim</code> frekansının üstü boğuklaşır. Max\'teki <code>onepole~</code> ile aynı iş.</p>')
    p.append(kutu('neden', "Her yeni örnek, bir önceki çıkıştan yeni sese doğru <b>biraz</b> ilerler:<br>"
                  "<b>y[n] = y[n−1] + a · (x[n] − y[n−1])</b>, &nbsp; <b>a = 1 − e<sup>−2π · kesim / samplerate</sup></b><br>"
                  "a büyükse ses parlak kalır, küçükse boğuklaşır.", 'Formül:'))
    p.append(sekil(gen_sekli(2), 'Tema 2 sonunda gen~ penceresi.'))
    p.append(asama('Aşama 2.1 – Eski kabloyu sil', [
        "<code>selector 4</code> → <code>out 1</code> kablosuna tıkla ve Delete'e bas.",
    ]))
    p.append(asama('Aşama 2.2 – Katsayı zinciri', [
        "Alt alta 7 obje aç: <code>param kesim 3000 @min 20 @max 12000</code>, <code>* 6.283185</code>, <code>/</code>, <code>samplerate</code>, <code>* -1</code>, <code>exp</code>, <code>!- 1</code>.",
        "Bağla: <code>param kesim</code> → <code>* 6.283185</code> → <code>/</code> (<b>sol</b> giriş).",
        "<code>samplerate</code> → <code>/</code> (<b>sağ</b> giriş).",
        "<code>/</code> → <code>* -1</code> → <code>exp</code> → <code>!- 1</code>. Bu son çıkış <b>katsayı</b>dır.",
    ], ek_sonra=kutu('neden', "<code>samplerate</code> örnekleme hızını (44100) verir. <code>!- 1</code> “1'den çıkar” demektir: gelen x ise sonuç 1 − x.", 'Neden:')))
    p.append(asama('Aşama 2.3 – mix ve history', [
        "<code>mix</code> ve <code>history</code> objelerini aç.",
        "Kabloları tabloya göre bağla.",
    ], ek_sonra=tablo(['Kaynak', 'Hedef'], [
        ['<code>selector 4</code> çıkışı', '<code>mix</code> <b>orta</b> giriş (yeni ses)'],
        ['<code>history</code> çıkışı', '<code>mix</code> <b>sol</b> giriş (önceki çıkış)'],
        ['<code>!- 1</code> çıkışı', '<code>mix</code> <b>sağ</b> giriş (katsayı)'],
        ['<code>mix</code> çıkışı', '<code>history</code> girişi <b>ve</b> <code>out 1</code>'],
    ], genislik=['45%', '55%']) + kutu('neden', "<code>history</code> bir örnek öncesini hatırlar. gen~'de bir çıkışı kendi girişine geri "
                                               "beslemenin (feedback) tek yolu budur. <code>mix</code> sol ile orta giriş arasında, sağ girişteki oran kadar karışım yapar.", 'Neden:')))
    p.append(asama('Aşama 2.4 – Deneme', [
        "Ana patch'e 3 mesaj kutusu: <code>kesim 200</code>, <code>kesim 3000</code>, <code>kesim 12000</code> → gen~ <b>sol</b> giriş.",
        "<code>dalga 1</code>'e (testere) tıkla, sonra kesim mesajlarına sırayla tıkla.",
    ], ek_sonra=kutu('beklenen', "200: çok boğuk · 3000: orta · 12000: parlak. Sinüste (dalga 4) fark az duyulur; bu normal.", 'Beklenen:')))

    # ---------------- Tema 3
    p.append('<div class="sayfa"></div><h2>Tema 3 – Zarf <span class="etiket">PDF Adım 3</span></h2>')
    p.append("<p><b>Amaç:</b> Ses aniden değil, yavaşça açılsın ve kapansın. Bundan sonra <code>in 2</code> 1 olunca ses çalar, "
             "0 olunca susar. <b>atak</b> = açılma süresi, <b>bitis</b> = kapanma süresi (ms).</p>")
    p.append(sekil(gen_sekli(3), 'Tema 3 sonunda gen~ penceresi. Yeşil olanlar bu temada eklenecek.'))
    p.append(asama('Aşama 3.1 – Objeleri aç', [
        "<code>in 2</code> (pencerede zaten varsa yenisini açma).",
        "<code>param atak 20 @min 1 @max 5000</code> ve <code>param bitis 300 @min 1 @max 5000</code>.",
        "İki tane <code>mstosamps</code>: biri atak'ın, biri bitis'in altına.",
        "<code>slide</code> ve <code>*</code> (sadece yıldız, sayı yok).",
    ]))
    p.append(asama('Aşama 3.2 – Zarf kabloları', [
        "<code>param atak</code> → soldaki <code>mstosamps</code>.",
        "<code>param bitis</code> → sağdaki <code>mstosamps</code>.",
        "<code>in 2</code> → <code>slide</code> <b>sol</b> giriş.",
        "atak'ın <code>mstosamps</code>'ı → <code>slide</code> <b>orta</b> giriş.",
        "bitis'in <code>mstosamps</code>'ı → <code>slide</code> <b>sağ</b> giriş.",
        "<code>slide</code> → <code>*</code> <b>sağ</b> giriş.",
    ]))
    p.append(asama('Aşama 3.3 – Sesi zarftan geçir', [
        "<code>mix</code> → <code>out 1</code> kablosunu sil. <code>mix</code> → <code>history</code> kablosuna dokunma.",
        "<code>mix</code> → <code>*</code> <b>sol</b> giriş.",
        "<code>*</code> → <code>out 1</code>.",
    ], ek_sonra=kutu('neden', "<code>mstosamps</code> milisaniyeyi örnek sayısına çevirir (20 ms ≈ 882 örnek); <code>slide</code> süreyi örnek "
                               "sayısı olarak ister. <code>slide</code> gelen değere yavaşça kayar, Max'teki <code>slide~</code> gibi. "
                               "<code>*</code> sesi zarfla çarpar: zarf 0 ise ses 0, zarf 1 ise ses tam çıkar.", 'Neden:')))
    p.append(asama('Aşama 3.4 – Ana patch: gürlük girişi', [
        "gen~ penceresini kapat. gen~ kutusunda artık <b>2 giriş</b> var.",
        "2 mesaj kutusu: <code>1</code> ve <code>0</code>. Yeni bir <code>sig~</code>. <code>1</code> ve <code>0</code> → <code>sig~</code> → gen~ <b>sağ</b> giriş.",
        "2 mesaj kutusu daha: <code>atak 2000</code> ve <code>bitis 2000</code> → gen~ <b>sol</b> giriş.",
    ], ek_once=sekil(ana_tema3(), 'Tema 3 denemesi için ana patch.')))
    p.append(asama('Aşama 3.5 – Deneme', [
        "Sesi aç. Önce <b>sessizlik</b> olmalı: <code>in 2</code> şu an 0. Bu normal.",
        "<code>1</code>'e tıkla: ses açılır. <code>0</code>'a tıkla: ses kısa sürede kapanır.",
        "<code>atak 2000</code> ve <code>bitis 2000</code>'e tıkla, sonra yine <code>1</code> ve <code>0</code>.",
    ], ek_sonra=kutu('beklenen', "Son denemede ses 2 saniyede yavaşça açılır, 2 saniyede yavaşça kapanır.", 'Beklenen:')))

    p += tema4_6()

    # ---------------- Tema 7
    p.append('<h2 style="margin-top:20px">Tema 7 – Tez için kayıt <span class="etiket">her temada</span></h2>')
    p.append(tablo(['Ne', 'Ne zaman', 'Dosya adı önerisi'], [
        ['gen~ penceresi: dalgalar', 'Tema 1 sonu', 'tema1_dalgalar.png'],
        ['gen~ penceresi: filtre', 'Tema 2 sonu', 'tema2_filtre.png'],
        ['gen~ penceresi: zarf', 'Tema 3 sonu', 'tema3_zarf.png'],
        ['gen~ penceresi: tam yama', 'Tema 4 sonu', 'tema4_gen_tam.png'],
        ['Ana patch', 'Tema 5 sonu', 'tema5_ana_patch.png'],
        ['Nektar ile çalma videosu (20–30 sn)', 'Tema 5 sonu', 'tema5_nektar.mp4'],
        ['Inspector export ayarı ve gen_export klasörü', 'Tema 6 sonu', 'tema6_export.png'],
    ], genislik=['50%', '20%', '30%']))
    p.append("<p>Her ekran görüntüsünün altına kısa bir not yaz: ne yaptın, hangi nesneler, neden. Bu rehberdeki "
             "<b>Neden</b> kutuları tez metni için hazır özetlerdir.</p>")

    # ---------------- Ekler
    p.append('<div class="sayfa"></div><h2>Ek A – gen~ yamasının tamamı</h2>')
    p.append(sekil(gen_sekli(4, son=True, olcek=0.86),
                   'Renkler temaları gösterir: <span style="color:#4aa3ff"><b>mavi</b></span> Tema 1, '
                   '<span style="color:#ff9f43"><b>turuncu</b></span> Tema 2, <span style="color:#2ecc71"><b>yeşil</b></span> Tema 3, '
                   '<span style="color:#c084fc"><b>mor</b></span> Tema 4. Kendi yamanla karşılaştır: yerler farklı olabilir, kablolar aynı olmalı.'))
    p.append('<div class="sayfa"></div><h2>Ek B – Ana patch\'in tamamı</h2>')
    p.append(sekil(ana_son(), 'Tema 5 ve 6 sonunda ana patch. Sarı-siyah kablolar ses (sinyal), gri kablolar mesaj taşır.'))
    p.append('<h3>Sık sorunlar</h3>')
    p.append(tablo(['Sorun', 'Ne yap'], [
        ['Hiç ses yok', "<code>ezdac~</code> açık mı? <b>Options &gt; Audio Status</b>'ta çıkış aygıtı doğru mu? Tema 3'ten sonra: <code>1</code>'e tıkladın mı? <code>seviye</code> 0 mı?"],
        ['Obje kutusu kesik çizgili', 'Yazım hatası: boşluk, Türkçe harf, yanlış ad. Max Console\'a bak.'],
        ['Kablo bağlanmıyor', 'Yanlış giriş. Fareyi girişin üstünde beklet, adını oku.'],
        ['gen~ açılmıyor', 'Patch kilitli mi? <b>Window</b> menüsünde gen~ penceresi var mı?'],
        ['Kaydedemiyorum / exportcode çalışmıyor', 'Max lisansı sorunu olabilir. Okuldaki lisanslı bilgisayarda dene ve Console\'daki hatayı bana yaz.'],
        ['Nektar\'dan nota gelmiyor', '<b>Options &gt; MIDI Setup</b>: Impact LX88+ açık mı? Kabloyu çıkarıp tak.'],
    ], genislik=['30%', '70%']))
    p.append(kutu('not', "Tema 6'daki zip'i gönderince Teensy tarafında <b>Aşama 2b</b>'ye geçeceğiz: gen~ kodunu Teensy'de "
                  "Nektar'la çalacağız. Devre kurulumu için <b>devre_kurulumu.pdf</b>'e bak.", 'Sonra ne olacak?'))
    return belge('Max gen~ Rehberi', '\n'.join(p))


if __name__ == '__main__':
    import sys
    import os
    hedef = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    with open(os.path.join(hedef, 'max_gen_rehberi.html'), 'w', encoding='utf-8') as f:
        f.write(uret())
    print('max_gen_rehberi.html yazıldı')
