# -*- coding: utf-8 -*-
"""Max gen~ başlangıç belgesi: Tema 0–3'ü baştan kurmak için, her aşama ayrı çizimli."""
from cizim import belge, adim, kutu, sekil, tablo, Yama
from max_rehberi import ana_tema1, ana_tema3

# Aşama kodu = tema*10 + aşama (örnek: 2.3 → 23). 3 = Tema 0'da gen~ penceresi açıldığında var olanlar.
# (kimlik, ilk aşama, son aşama, x, y, yazı, giriş, çıkış, genişlik, hayalet olduğu aşama)
KUTULAR = [
    ('in1', 3, 99, 100, 15, 'in 1', 0, 1, None, None),
    ('phasor', 11, 99, 100, 105, 'phasor', 2, 1, None, None),
    ('s_mul', 11, 99, 100, 150, '* 2', 2, 1, None, None),
    ('s_sub', 11, 99, 100, 195, '- 1', 2, 1, None, None),
    ('t_abs', 12, 99, 40, 245, 'abs', 1, 1, None, None),
    ('t_mul', 12, 99, 40, 290, '* 2', 2, 1, None, None),
    ('t_sub', 12, 99, 40, 335, '- 1', 2, 1, None, None),
    ('q_gt', 13, 99, 160, 195, '> 0.5', 2, 1, None, None),
    ('q_mul', 13, 99, 160, 245, '* 2', 2, 1, None, None),
    ('q_sub', 13, 99, 160, 290, '- 1', 2, 1, None, None),
    ('cycle', 14, 99, 290, 60, 'cycle', 2, 2, None, None),
    ('p_dalga', 15, 99, 260, 260, 'param dalga 1 @min 1 @max 4', 0, 1, None, None),
    ('sel', 15, 99, 100, 400, 'selector 4', 5, 1, 96, None),
    ('out1a', 15, 22, 100, 470, 'out 1', 1, 0, None, None),
    ('p_kesim', 22, 99, 480, 15, 'param kesim 3000 @min 20 @max 12000', 0, 1, None, None),
    ('f_mul', 22, 99, 480, 60, '* 6.283185', 2, 1, None, None),
    ('f_sr', 22, 99, 600, 95, 'samplerate', 0, 1, None, None),
    ('f_div', 22, 99, 480, 130, '/', 2, 1, None, None),
    ('f_neg', 22, 99, 480, 175, '* -1', 2, 1, None, None),
    ('f_exp', 22, 99, 480, 220, 'exp', 1, 1, None, None),
    ('f_rsub', 22, 99, 480, 265, '!- 1', 2, 1, None, None),
    ('hist', 23, 99, 20, 450, 'history', 1, 1, None, None),
    ('mix', 23, 99, 100, 500, 'mix', 3, 1, 72, None),
    ('out1b', 23, 32, 100, 590, 'out 1', 1, 0, None, 33),
    ('in2', 31, 99, 230, 400, 'in 2', 0, 1, None, None),
    ('p_atak', 31, 99, 300, 460, 'param atak 20 @min 1 @max 5000', 0, 1, None, None),
    ('p_bitis', 31, 99, 550, 460, 'param bitis 300 @min 1 @max 5000', 0, 1, None, None),
    ('msA', 31, 99, 300, 510, 'mstosamps', 1, 1, None, None),
    ('msB', 31, 99, 550, 510, 'mstosamps', 1, 1, None, None),
    ('slide', 31, 99, 300, 570, 'slide', 3, 1, 72, None),
    ('env', 31, 99, 150, 630, '*', 2, 1, None, None),
    ('out1c', 33, 99, 150, 690, 'out 1', 1, 0, None, None),
]
# (kaynak, çıkış, hedef, giriş, ilk aşama, silindiği aşama, ara noktalar)
KABLOLAR = [
    ('in1', 0, 'phasor', 0, 11, None, ()),
    ('phasor', 0, 's_mul', 0, 11, None, ()),
    ('s_mul', 0, 's_sub', 0, 11, None, ()),
    ('s_sub', 0, 't_abs', 0, 12, None, ()),
    ('t_abs', 0, 't_mul', 0, 12, None, ()),
    ('t_mul', 0, 't_sub', 0, 12, None, ()),
    ('phasor', 0, 'q_gt', 0, 13, None, ((150, 135),)),
    ('q_gt', 0, 'q_mul', 0, 13, None, ()),
    ('q_mul', 0, 'q_sub', 0, 13, None, ()),
    ('in1', 0, 'cycle', 0, 14, None, ()),
    ('p_dalga', 0, 'sel', 0, 15, None, ()),
    ('s_sub', 0, 'sel', 1, 15, None, ()),
    ('t_sub', 0, 'sel', 2, 15, None, ()),
    ('q_sub', 0, 'sel', 3, 15, None, ()),
    ('cycle', 0, 'sel', 4, 15, None, ()),
    ('sel', 0, 'out1a', 0, 15, 21, ()),
    ('p_kesim', 0, 'f_mul', 0, 22, None, ()),
    ('f_mul', 0, 'f_div', 0, 22, None, ()),
    ('f_sr', 0, 'f_div', 1, 22, None, ()),
    ('f_div', 0, 'f_neg', 0, 22, None, ()),
    ('f_neg', 0, 'f_exp', 0, 22, None, ()),
    ('f_exp', 0, 'f_rsub', 0, 22, None, ()),
    ('f_rsub', 0, 'mix', 2, 23, None, ()),
    ('sel', 0, 'mix', 1, 23, None, ()),
    ('hist', 0, 'mix', 0, 23, None, ()),
    ('mix', 0, 'hist', 0, 23, None, ((104.5, 535), (8, 535), (8, 440), (24.5, 440))),
    ('mix', 0, 'out1b', 0, 23, 33, ()),
    ('p_atak', 0, 'msA', 0, 32, None, ()),
    ('p_bitis', 0, 'msB', 0, 32, None, ()),
    ('in2', 0, 'slide', 0, 32, None, ()),
    ('msA', 0, 'slide', 1, 32, None, ()),
    ('msB', 0, 'slide', 2, 32, None, ()),
    ('slide', 0, 'env', 1, 32, None, ()),
    ('mix', 0, 'env', 0, 33, None, ()),
    ('env', 0, 'out1c', 0, 33, None, ()),
]
NOTLAR = {
    15: [(205, 415, '← sıra: seçim · testere · üçgen · kare · sinüs')],
    21: [(118, 452, '← bu kabloyu sil')],
    23: [(180, 516, '← sol: önceki · orta: yeni ses · sağ: katsayı')],
    32: [(380, 586, '← sol: hedef · orta: atak · sağ: bitiş')],
    33: [(96, 606, 'eski yer →', 'end'), (146, 706, 'yeni yer →', 'end'), (198, 706, '← out 1\'i buraya taşı')],
}


def sekil_asama(s, olcek=1.0, temiz=False):
    """s aşamasının sonundaki gen~ penceresi. Yeni olanlar yeşil, öncekiler soluk."""
    y = Yama(gen=True)
    for (k, a1, a2, x, yy, yazi, nin, nout, w, hay) in KUTULAR:
        if hay == s and not temiz:
            y.kutu(k, x, yy, yazi, nin, nout, w=w, hayalet=True)
        elif a1 <= s <= a2:
            y.kutu(k, x, yy, yazi, nin, nout, w=w, yeni=(a1 == s and not temiz),
                   eski=(a1 < s and not temiz), tema=a1 // 10 if a1 >= 10 else 1)
    for (a, ao, b, bi, a1, silinme, via) in KABLOLAR:
        if silinme == s and not temiz:
            y.kablo(a, ao, b, bi, via=via, sil=True)
        elif a1 <= s and (silinme is None or s < silinme):
            y.kablo(a, ao, b, bi, via=via, yeni=(a1 == s and not temiz), eski=(a1 < s and not temiz))
    if not temiz:
        for n in NOTLAR.get(s, []):
            y.not_(n[0], n[1], n[2], 10, '#9fd3ff', n[3] if len(n) > 3 else 'start')
    return y.ciz(olcek=olcek, tema_renk=temiz)


def ana_tema2():
    y = Yama(gen=False)
    y.kutu('num', 20, 15, '220', 1, 2, 'num', eski=True)
    for i, x in enumerate((100, 172, 244, 316)):
        y.kutu(f'm{i}', x, 15, f'dalga {i + 1}', 2, 1, 'msg', eski=True)
    for i, (x, t) in enumerate(((400, 'kesim 200'), (490, 'kesim 3000'), (586, 'kesim 12000'))):
        y.kutu(f'k{i}', x, 15, t, 2, 1, 'msg', yeni=True)
    y.kutu('sigF', 20, 70, 'sig~', 1, 1, eski=True)
    y.kutu('gen', 20, 140, 'gen~ @exportname baglama_synth', 1, 1)
    y.kutu('amp', 20, 195, '*~ 0.2', 2, 1, eski=True)
    y.kutu('dac', 20, 250, '', 2, 0, 'ezdac', eski=True)
    y.kablo('num', 0, 'sigF', 0, eski=True)
    for i in range(4):
        ox = y.cikis(f'm{i}', 0)[0]
        y.kablo(f'm{i}', 0, 'gen', 0, via=((ox, 118),), eski=True)
    for i in range(3):
        ox = y.cikis(f'k{i}', 0)[0]
        y.kablo(f'k{i}', 0, 'gen', 0, via=((ox, 118),), yeni=True)
    y.kablo('sigF', 0, 'gen', 0, sinyal=True, eski=True)
    y.kablo('gen', 0, 'amp', 0, sinyal=True, eski=True)
    y.kablo('amp', 0, 'dac', 0, sinyal=True, eski=True)
    y.kablo('amp', 0, 'dac', 1, sinyal=True, eski=True)
    return y.ciz(olcek=0.8)


def asama(baslik, adimlar, once='', sonra=''):
    govde = ''.join(adim(i + 1, a) for i, a in enumerate(adimlar))
    return f'<div class="asama"><h3>{baslik}</h3>{once}{govde}{sonra}</div>'


def asama_yan(baslik, adimlar, sekil_html, genislik, sonra=''):
    govde = ''.join(adim(i + 1, a) for i, a in enumerate(adimlar))
    return (f'<div class="asama"><h3>{baslik}</h3><div class="yan"><div>{govde}</div>'
            f'<div style="flex:0 0 {genislik}px">{sekil_html}</div></div>{sonra}</div>')


def neden(metin):
    return kutu('neden', metin, 'Neden:')


def kontrol(metin):
    return kutu('beklenen', metin, 'Kontrol:')


def tema0_3():
    """Tema 0–3 bölümleri (tek kaynaklı patch rehberi de kullanır)."""
    p = []
    # ---------------- Tema 0
    p.append('<h2 style="margin-top:20px">Tema 0 – Hazırlık</h2>')
    p.append(asama('Aşama 0.1 – Klasör', [
        "Masaüstünde <b>baglama_synth</b> adında bir klasör aç. USB bellek kullanıyorsan oraya aç.",
        "İçine <b>gen_export</b> adında boş bir klasör daha aç. Tema 6'da lazım olacak.",
    ]))
    p.append(asama('Aşama 0.2 – Patch\'i aç ve hemen kaydet', [
        "Max'i aç: <b>File &gt; New Patcher</b>.",
        "<b>File &gt; Save As…</b> → baglama_synth klasörünü seç → ad: <b>baglama_synth_test</b> → Kaydet.",
    ], sonra=kontrol("Pencerenin başlığında <b>baglama_synth_test.maxpat</b> yazıyor.")))
    p.append(asama('Aşama 0.3 – gen~ kutusu', [
        "Boş bir yere tıkla ve <b>N</b>'ye bas.",
        "Kutuya <code>gen~ @exportname baglama_synth</code> yaz. Boş bir yere tıkla.",
        "Kilitle (Ctrl/Cmd+E) ve gen~ kutusuna çift tıkla. gen~ penceresi açılır.",
        "Kilidi aç. İçeride hazır kutular olabilir: <code>in 1</code>, <code>in 2</code>, <code>out 1</code>, <code>out 2</code>. "
        "<code>in 1</code>, <code>in 2</code> ve <code>out 1</code> kalsın. <code>out 2</code> varsa sil. Aralarında kablo varsa onları da sil.",
    ], sonra=kontrol("gen~ kutusunun çizgisi düz (kesik değil). gen~ penceresinde en az <code>in 1</code> ve <code>out 1</code> var, aralarında kablo yok.")
        + neden("gen~ içinde her şey <b>tek tek örnek</b> (sample) üzerinde çalışır. Bu yüzden nesnelerin adında <code>~</code> yoktur: "
                "gen~'deki <code>phasor</code>, MSP'deki <code>phasor~</code> ile aynı işi yapar. <code>@exportname</code> ise Tema 6'da "
                "üretilecek C++ dosyalarının adıdır.")))

    # ---------------- Tema 1
    p.append('<h2 style="margin-top:20px">Tema 1 – Dalgalar</h2>')
    p.append("<p><b>Amaç:</b> 4 dalga üretmek (testere, üçgen, kare, sinüs) ve <code>dalga</code> ayarıyla birini seçmek. "
             "Bu temada her şey gen~ penceresinde yapılır; sadece son aşama (deneme) ana patch'te.</p>")
    p.append(asama_yan('Aşama 1.1 – Testere', [
        "<b>N</b> → <code>phasor</code>. <code>in 1</code>'in altına koy.",
        "<b>N</b> → <code>* 2</code>. <code>phasor</code>'un altına.",
        "<b>N</b> → <code>- 1</code>. <code>* 2</code>'nin altına.",
        "Kablo: <code>in 1</code> → <code>phasor</code> (sol giriş).",
        "Kablo: <code>phasor</code> → <code>* 2</code> (sol giriş).",
        "Kablo: <code>* 2</code> → <code>- 1</code> (sol giriş).",
    ], sekil_asama(11, olcek=1.1), 130,
        sonra=neden("<code>phasor</code> 0'dan 1'e çıkan bir rampa verir. <code>* 2</code> ve <code>- 1</code> bu rampayı −1 ile +1 arasına taşır. "
                    "Bu son <code>- 1</code>'in çıkışı <b>testere</b> dalgasıdır.")))
    p.append(asama_yan('Aşama 1.2 – Üçgen', [
        "<b>N</b> → <code>abs</code>. Testerenin <code>- 1</code>'inin sol altına koy.",
        "Altına <b>N</b> → <code>* 2</code>, onun altına <b>N</b> → <code>- 1</code>.",
        "Kablo: testerenin <code>- 1</code> çıkışı → <code>abs</code>.",
        "Kablo: <code>abs</code> → <code>* 2</code> → <code>- 1</code> (ikisi de sol giriş).",
    ], sekil_asama(12, olcek=1.0), 190,
        sonra=neden("<code>abs</code> eksi değerleri artıya çevirir. Rampa önce iner, sonra çıkar: <b>üçgen</b> olur.")))
    p.append(asama_yan('Aşama 1.3 – Kare', [
        "<b>N</b> → <code>&gt; 0.5</code>. Testerenin <code>- 1</code>'inin sağına koy.",
        "Altına <code>* 2</code>, onun altına <code>- 1</code>.",
        "Kablo: <code>phasor</code> → <code>&gt; 0.5</code> (sol giriş). Bu, phasor'dan çıkan <b>ikinci</b> kablo.",
        "Kablo: <code>&gt; 0.5</code> → <code>* 2</code> → <code>- 1</code>.",
    ], sekil_asama(13, olcek=1.0), 230,
        sonra=neden("<code>&gt; 0.5</code> rampanın ilk yarısında 0, ikinci yarısında 1 verir. <code>* 2</code> ve <code>- 1</code> ile −1/+1 olur: <b>kare</b> dalga.")))
    p.append(asama_yan('Aşama 1.4 – Sinüs', [
        "<b>N</b> → <code>cycle</code>. Sağ üste koy.",
        "Kablo: <code>in 1</code> → <code>cycle</code> (<b>sol</b> giriş). Bu, in 1'den çıkan ikinci kablo.",
    ], sekil_asama(14, olcek=0.9), 300,
        sonra=kontrol("<code>in 1</code>'in çıkışından iki kablo çıkıyor: biri <code>phasor</code>'a, biri <code>cycle</code>'a.")
        + neden("<code>cycle</code>, MSP'deki <code>cycle~</code> ile aynıdır: frekansı alır, <b>sinüs</b> üretir. İki çıkışı var; sol çıkışı kullanacağız.")))
    p.append(asama('Aşama 1.5 – Seçici', [
        "<b>N</b> → <code>param dalga 1 @min 1 @max 4</code>. Sağ tarafa koy.",
        "<b>N</b> → <code>selector 4</code>. Hepsinin altına koy.",
        "<code>selector 4</code>'ün 5 girişine aşağıdaki tabloya göre kablo bağla.",
        "Kablo: <code>selector 4</code> → <code>out 1</code>. Bu kablo geçici, Tema 2'de değişecek.",
    ], once=sekil(sekil_asama(15, olcek=0.95), 'Aşama 1.5 sonunda gen~ penceresi.'),
        sonra=tablo(['selector 4 girişi (soldan)', 'Bağlanan'], [
            ['1 (en sol)', '<code>param dalga</code>: hangi dalga çalsın'], ['2', 'testere (Aşama 1.1\'in son <code>- 1</code>\'i)'],
            ['3', 'üçgen (Aşama 1.2\'nin son <code>- 1</code>\'i)'], ['4', 'kare (Aşama 1.3\'ün son <code>- 1</code>\'i)'],
            ['5', 'sinüs (<code>cycle</code>\'ın sol çıkışı)']], genislik=['35%', '65%'])
        + kontrol("<code>selector 4</code>'ün 5 girişinin hepsine kablo geliyor. Fareyi girişlerin üstünde bekletip sırayı kontrol et.")
        + neden("<code>param</code>, gen~'in dışından değiştirilebilen bir ayardır; ana patch'teki bir sayı kutusunun gen~'e açılan kapısı gibi. "
                "<code>selector 4</code>, Max'teki <code>selector~</code> gibi: 4 girişten birini çıkışa verir.")))
    p.append(asama('Aşama 1.6 – Deneme (ana patch)', [
        "gen~ penceresini kapat. İçindekiler kaybolmaz.",
        "Ana patch'te <b>I</b> → tam sayı kutusu. <b>N</b> → <code>sig~</code>. Kablo: sayı kutusu → <code>sig~</code> → gen~ <b>sol</b> giriş.",
        "<b>N</b> → <code>*~ 0.2</code>. Kablo: gen~ çıkışı → <code>*~ 0.2</code>.",
        "<b>N</b> → <code>ezdac~</code>. Kablo: <code>*~ 0.2</code> → <code>ezdac~</code>'ın <b>iki</b> girişine de.",
        "<b>M</b> ile 4 mesaj kutusu: <code>dalga 1</code>, <code>dalga 2</code>, <code>dalga 3</code>, <code>dalga 4</code>. Hepsi → gen~ <b>sol</b> giriş.",
        "Bilgisayarın sesini kıs. Kilitle. <code>ezdac~</code>'a tıkla. Sayı kutusuna <b>220</b> yaz, Enter.",
        "<code>dalga 1</code>'den <code>dalga 4</code>'e kadar sırayla tıkla.",
    ], once=sekil(ana_tema1(), 'Aşama 1.6 için ana patch.'),
        sonra=kutu('beklenen', "1 testere: parlak, vızıltılı · 2 üçgen: daha yumuşak · 3 kare: boğuk, oyun konsolu gibi · 4 sinüs: düz, flüt gibi. "
                               "Sayıyı 440 yapınca perde yükselir.", 'Beklenen:')
        + kutu('foto', "Ctrl/Cmd+S. gen~ penceresinin ekran görüntüsünü al (tema1_dalgalar.png).", 'Kaydet:')))

    # ---------------- Tema 2
    p.append('<div class="sayfa"></div><h2>Tema 2 – Filtre</h2>')
    p.append("<p><b>Amaç:</b> Tiz sesleri kısmak. Ses <code>kesim</code> frekansının üstünde boğuklaşır. Max'teki <code>onepole~</code> ile aynı iş.</p>")
    p.append(kutu('neden', "Her yeni örnek, bir önceki çıkıştan yeni sese doğru <b>biraz</b> ilerler:<br>"
                  "<b>y[n] = y[n−1] + a · (x[n] − y[n−1])</b>, &nbsp; <b>a = 1 − e<sup>−2π · kesim / samplerate</sup></b><br>"
                  "a büyükse ses parlak kalır, küçükse boğuklaşır.", 'Formül:'))
    p.append(asama('Aşama 2.1 – Eski kabloyu sil', [
        "Kilitliyken gen~'e çift tıkla, gen~ penceresini aç. Kilidi aç.",
        "<code>selector 4</code> → <code>out 1</code> kablosuna tıkla ve <b>Delete</b>'e bas.",
    ], once=sekil(sekil_asama(21, olcek=0.85), 'Kırmızı kesik çizgili kablo silinecek.')))
    p.append(asama('Aşama 2.2 – Katsayı zinciri', [
        "Sağ tarafa, alt alta 6 obje aç: <code>param kesim 3000 @min 20 @max 12000</code>, <code>* 6.283185</code>, <code>/</code>, "
        "<code>* -1</code>, <code>exp</code>, <code>!- 1</code>.",
        "<code>/</code>'ın sağ üstüne bir obje daha: <code>samplerate</code>.",
        "Kablo: <code>param kesim</code> → <code>* 6.283185</code>.",
        "Kablo: <code>* 6.283185</code> → <code>/</code> (<b>sol</b> giriş).",
        "Kablo: <code>samplerate</code> → <code>/</code> (<b>sağ</b> giriş).",
        "Kablo: <code>/</code> → <code>* -1</code> → <code>exp</code> → <code>!- 1</code>.",
    ], once=sekil(sekil_asama(22, olcek=0.85), 'Aşama 2.2 sonunda gen~ penceresi.'),
        sonra=neden("Bu zincir formüldeki <b>a</b> katsayısını hesaplar. <code>6.283185</code> = 2π. <code>samplerate</code> örnekleme hızını (44100) verir. "
                    "<code>!- 1</code> “1'den çıkar” demektir: gelen x ise sonuç 1 − x.")))
    p.append(asama('Aşama 2.3 – mix ve history', [
        "<code>out 1</code>'i biraz aşağı kaydır, yer aç.",
        "<code>selector 4</code>'ün altına <b>N</b> → <code>mix</code>. <code>mix</code>'in sol üstüne <b>N</b> → <code>history</code>.",
        "Kabloları aşağıdaki tabloya göre bağla (5 kablo).",
    ], once=sekil(sekil_asama(23, olcek=0.85), 'Aşama 2.3 sonunda gen~ penceresi.'),
        sonra=tablo(['Kaynak', 'Hedef'], [
            ['<code>selector 4</code> çıkışı', '<code>mix</code> <b>orta</b> giriş (yeni ses)'],
            ['<code>history</code> çıkışı', '<code>mix</code> <b>sol</b> giriş (önceki çıkış)'],
            ['<code>!- 1</code> çıkışı', '<code>mix</code> <b>sağ</b> giriş (katsayı)'],
            ['<code>mix</code> çıkışı', '<code>history</code> girişi (geri dönen kablo)'],
            ['<code>mix</code> çıkışı', '<code>out 1</code>'],
        ], genislik=['45%', '55%'])
        + kontrol("<code>mix</code>'in çıkışından <b>iki</b> kablo çıkıyor: biri yukarı, <code>history</code>'ye geri dönüyor; biri <code>out 1</code>'e gidiyor.")
        + neden("<code>history</code> bir örnek öncesini hatırlar; gen~'de bir çıkışı kendi girişine geri beslemenin (feedback) tek yolu budur. "
                "<code>mix</code> sol ile orta giriş arasında, sağ girişteki oran kadar karışım yapar.")))
    p.append(asama('Aşama 2.4 – Deneme', [
        "gen~ penceresini kapat. Ana patch'te <b>M</b> ile 3 mesaj kutusu: <code>kesim 200</code>, <code>kesim 3000</code>, <code>kesim 12000</code>. Hepsi → gen~ <b>sol</b> giriş.",
        "Kilitle. <code>ezdac~</code> açık olsun. Sayı kutusu 220, <code>dalga 1</code>'e (testere) tıkla.",
        "Kesim mesajlarına sırayla tıkla.",
    ], once=sekil(ana_tema2(), 'Aşama 2.4 için ana patch.'),
        sonra=kutu('beklenen', "200: çok boğuk · 3000: orta · 12000: parlak. Sinüste (dalga 4) fark az duyulur; bu normal.", 'Beklenen:')
        + kutu('foto', "Ctrl/Cmd+S. gen~ penceresinin ekran görüntüsü (tema2_filtre.png).", 'Kaydet:')))

    # ---------------- Tema 3
    p.append('<div class="sayfa"></div><h2>Tema 3 – Zarf</h2>')
    p.append("<p><b>Amaç:</b> Ses aniden değil, yavaşça açılsın ve kapansın. Bundan sonra <code>in 2</code> 1 olunca ses çalar, 0 olunca susar. "
             "<b>atak</b> = açılma süresi, <b>bitis</b> = kapanma süresi (milisaniye).</p>")
    p.append(asama('Aşama 3.1 – Objeleri aç', [
        "<code>in 2</code>: pencerede zaten varsa yenisini açma, <code>selector 4</code>'ün sağına taşı. Yoksa <b>N</b> → <code>in 2</code>.",
        "<b>N</b> → <code>param atak 20 @min 1 @max 5000</code>. Yanına <b>N</b> → <code>param bitis 300 @min 1 @max 5000</code>.",
        "İkisinin altına birer <b>N</b> → <code>mstosamps</code>.",
        "Onların altına <b>N</b> → <code>slide</code>.",
        "<code>mix</code>'in altına <b>N</b> → <code>*</code> (sadece yıldız, sayı yok).",
    ], once=sekil(sekil_asama(31, olcek=0.8), 'Aşama 3.1: yeni objeler, henüz kablo yok.')))
    p.append(asama('Aşama 3.2 – Zarf kabloları', [
        "Kablo: <code>param atak</code> → soldaki <code>mstosamps</code>.",
        "Kablo: <code>param bitis</code> → sağdaki <code>mstosamps</code>.",
        "Kablo: <code>in 2</code> → <code>slide</code> <b>sol</b> giriş.",
        "Kablo: atak'ın <code>mstosamps</code>'ı → <code>slide</code> <b>orta</b> giriş.",
        "Kablo: bitis'in <code>mstosamps</code>'ı → <code>slide</code> <b>sağ</b> giriş.",
        "Kablo: <code>slide</code> → <code>*</code> <b>sağ</b> giriş.",
    ], once=sekil(sekil_asama(32, olcek=0.8), 'Aşama 3.2 sonunda gen~ penceresi.')))
    p.append(asama('Aşama 3.3 – Sesi zarftan geçir', [
        "<code>mix</code> → <code>out 1</code> kablosunu sil. <code>mix</code> → <code>history</code> kablosuna <b>dokunma</b>.",
        "<code>out 1</code>'i <code>*</code>'ın altına taşı.",
        "Kablo: <code>mix</code> → <code>*</code> <b>sol</b> giriş.",
        "Kablo: <code>*</code> → <code>out 1</code>.",
    ], once=sekil(sekil_asama(33, olcek=0.8), 'Aşama 3.3: kırmızı kablo silinir, out 1 aşağı taşınır.'),
        sonra=neden("<code>mstosamps</code> milisaniyeyi örnek sayısına çevirir (20 ms ≈ 882 örnek); <code>slide</code> süreyi örnek sayısı olarak ister. "
                    "<code>slide</code> gelen değere yavaşça kayar, Max'teki <code>slide~</code> gibi: orta giriş yükselirken, sağ giriş alçalırken ne kadar "
                    "yavaş gideceğini belirler. <code>*</code> sesi zarfla çarpar: zarf 0 ise ses 0, zarf 1 ise ses tam çıkar.")))
    p.append(asama('Aşama 3.4 – Ana patch: gürlük girişi', [
        "gen~ penceresini kapat. gen~ kutusunda artık <b>2 giriş</b> var.",
        "<b>M</b> ile 2 mesaj kutusu: <code>1</code> ve <code>0</code>. <b>N</b> → yeni bir <code>sig~</code>.",
        "Kablo: <code>1</code> ve <code>0</code> → yeni <code>sig~</code> → gen~ <b>sağ</b> giriş.",
        "<b>M</b> ile 2 mesaj kutusu daha: <code>atak 2000</code> ve <code>bitis 2000</code>. İkisi → gen~ <b>sol</b> giriş.",
    ], once=sekil(ana_tema3(), 'Aşama 3.4 için ana patch.')))
    p.append(asama('Aşama 3.5 – Deneme', [
        "Kilitle, sesi aç. Önce <b>sessizlik</b> olmalı: <code>in 2</code> şu an 0. Bu normal.",
        "<code>1</code>'e tıkla: ses açılır. <code>0</code>'a tıkla: ses kısa sürede kapanır.",
        "<code>atak 2000</code> ve <code>bitis 2000</code>'e tıkla, sonra yine <code>1</code> ve <code>0</code>.",
    ], sonra=kutu('beklenen', "Son denemede ses 2 saniyede yavaşça açılır, 2 saniyede yavaşça kapanır.", 'Beklenen:')
        + kutu('foto', "Ctrl/Cmd+S. gen~ penceresinin ekran görüntüsü (tema3_zarf.png). <b>Bana da at</b>, birlikte kontrol edelim.", 'Kaydet:')))

    return p


def uret():
    p = []
    p.append("""
<div class="kapak">
<h1>Max gen~ Başlangıç</h1>
<div style="font-size:13.5pt">Tema 0–3 baştan: hazırlık, dalgalar, filtre, zarf</div>
<p class="kucuk" style="margin-top:8px">Kaybolan patch'i yeniden kurmak için · her aşamanın kendi çizimi var · Aralık 2026</p>
</div>""")
    p.append(kutu('not', "Sırayla git. Her aşamada önce objeleri aç, sonra kabloları bağla. Çizimdeki <b>yeşil</b> kutular ve kablolar "
                  "o aşamada ekleyeceğin şeylerdir; <b>soluk</b> olanlar önceden kurduğun şeylerdir. Max'te kablolar gri olur, yeşil sadece bu "
                  "PDF'te. Takılırsan bana yeri yaz, örneğin <b>“Aşama 2.3, adım 3”</b>, bir de ekran görüntüsü at.", 'Nasıl kullanılır:'))

    p.append('<h2>Önce: kaybolan patch\'i ara</h2>')
    p.append(asama('İki dakikalık arama', [
        "Max'te <b>File &gt; Open Recent</b> menüsüne bak. Listede <b>baglama_synth_test</b> ya da kaydettiğin başka bir patch var mı? Varsa tıkla.",
        "Bilgisayarda ara. Windows: Dosya Gezgini'nin arama kutusuna <code>.maxpat</code> yaz. Mac: Finder'da Cmd+F, sonra <code>maxpat</code> yaz.",
        "Bulursan aç ve gen~'in içine bak. Bu PDF'teki çizimlerle karşılaştır, hangi aşamadaysan oradan devam et.",
        "Bulamazsan sorun değil: Tema 0'dan başla.",
    ]))
    p.append(kutu('uyari', """<ul>
<li>Patch hiç kaydedilmediyse (adı <b>Untitled</b> idi) Max kapanınca kaybolur. Bu sefer <b>en başta</b> kaydedeceğiz.</li>
<li>Okul bilgisayarlarının bazıları yeniden başlayınca kaydedilen dosyaları siler. Patch'i <b>USB belleğe</b> kaydet ya da her gün sonunda kendine <b>e-postayla</b> gönder.</li>
<li>Her temanın sonunda <b>Ctrl/Cmd+S</b> ve gen~ penceresinin <b>ekran görüntüsü</b>: hem yedek olur hem tezde kullanırsın.</li>
</ul>""", 'Bu sefer kaybolmasın:'))
    p.append('<h3>Kısayollar ve kurallar</h3>')
    p.append('<div class="yan"><div>' + tablo(['Tuş', 'Ne yapar'], [
        ['<b>N</b>', 'obje kutusu'], ['<b>M</b>', 'mesaj kutusu'], ['<b>I</b>', 'tam sayı kutusu'],
        ['<b>Ctrl/Cmd + E</b>', 'kilit aç / kapa'], ['<b>Delete</b>', 'seçili kutuyu ya da kabloyu sil'],
        ['<b>Ctrl/Cmd + S</b>', 'kaydet'],
    ], genislik=['45%', '55%']) + '</div><div>' + kutu('uyari', """<ul>
<li>Kutuları açmak, taşımak ve bağlamak için kilit <b>açık</b> olmalı. Ses denemek ve mesaja tıklamak için <b>kilitli</b>.</li>
<li>gen~ içinde mesaj kutusu yok: her şey <b>N</b> ile obje kutusu.</li>
<li>İşaret ile sayı arasında <b>boşluk</b>: <code>* 2</code> doğru, <code>*2</code> yanlış.</li>
<li>Adlarda Türkçe harf yok: <code>bitis</code> doğru, <code>bitiş</code> yanlış.</li>
<li>Kablo çekmek: bir kutunun <b>altındaki</b> çıkıştan başla, öbür kutunun <b>üstündeki</b> girişe bırak.</li>
<li>Fareyi bir girişin üstünde beklet: Max o girişin ne olduğunu yazar.</li>
</ul>""", 'Kurallar') + '</div></div>')

    p += tema0_3()

    # ---------------- Son
    p.append('<div class="sayfa"></div><h2>Karşılaştırma: Tema 3 sonunda gen~</h2>')
    p.append(sekil(sekil_asama(33, olcek=0.78, temiz=True),
                   'Renkler temaları gösterir: <span style="color:#4aa3ff"><b>mavi</b></span> Tema 1, '
                   '<span style="color:#ff9f43"><b>turuncu</b></span> Tema 2, <span style="color:#2ecc71"><b>yeşil</b></span> Tema 3. '
                   'Kendi yamanla karşılaştır: kutuların yeri farklı olabilir, kablolar aynı olmalı.'))
    p.append('<h3>Sık sorunlar</h3>')
    p.append(tablo(['Sorun', 'Ne yap'], [
        ['Hiç ses yok', "<code>ezdac~</code> açık mı? <b>Options &gt; Audio Status</b>'ta çıkış aygıtı doğru mu? Tema 3'ten sonra: <code>1</code>'e tıkladın mı?"],
        ['Obje kutusu kesik çizgili', "Yazım hatası: boşluk, Türkçe harf ya da yanlış ad. Max Console'a bak (Ctrl/Cmd+Shift+M)."],
        ['Kablo bağlanmıyor ya da yanlış yere gidiyor', 'Fareyi girişin üstünde beklet, adını oku. Kabloyu sil, yeniden çek.'],
        ['gen~ penceresi açılmıyor', 'Patch kilitli mi? <b>Window</b> menüsünde gen~ penceresi var mı?'],
        ['Kaydedemiyorum', "Max lisansı sorunu olabilir. Okuldaki lisanslı bilgisayarda dene, Console'daki hatayı bana yaz."],
    ], genislik=['32%', '68%']))
    p.append(kutu('not', "Tema 3 bitince <b>max_gen_rehberi.pdf</b>'teki <b>Tema 4 (Çıkış)</b> ile devam et. Sonra Tema 5 (Nektar) ve Tema 6 (dışa aktarma) gelecek.",
                  'Sonra:'))
    return belge('Max gen~ Başlangıç', '\n'.join(p))


if __name__ == '__main__':
    import sys
    import os
    hedef = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    with open(os.path.join(hedef, 'max_baslangic.html'), 'w', encoding='utf-8') as f:
        f.write(uret())
    print('max_baslangic.html yazıldı')
