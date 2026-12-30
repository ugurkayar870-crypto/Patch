# -*- coding: utf-8 -*-
"""Patch rehberi (tek kaynak): Tema 0'dan (boş patch) çalgı moduna kadar bütün Max patch'i, sonra cihaza geçiş.
Tema 0–3 max_baslangic.py'den, Tema 4–6 max_rehberi.py'den gelir; Tema 7–11 burada.
Kullanım: python3 patch_rehberi.py → ../patch_rehberi.html
"""
import os
from cizim import belge, adim, kutu, sekil, tablo, Yama, svg_ac, T, R, ok_tanimi
from max_baslangic import tema0_3
from max_rehberi import tema4_6, gen_sekli

EK_CSS = """<style>
h2 { display:flex; justify-content:space-between; align-items:center; gap:10px; }
h2 .etiket { float:none; white-space:nowrap; margin-top:0; }
h4 { font-size:10.8pt; margin:10px 0 3px; color:#7a3d00; break-after: avoid; }
.kare { display:inline-block; width:11px; height:11px; border:1.5px solid #333; border-radius:2px; }
.birlikte { break-inside: avoid; }
.cizgi { display:inline-block; min-width:90px; border-bottom:1px solid #333; }
</style>"""


# ------------------------------------------------------------------ yardımcılar
def tema(no, ad, etiket):
    return f'<h2>Tema {no} – {ad}<span class="etiket">{etiket}</span></h2>'


def adimlar(liste, bas=1):
    return ''.join(adim(bas + i, m) for i, m in enumerate(liste))


def asama(baslik, liste, once='', sonra=''):
    return f'<div class="asama"><h3>{baslik}</h3>{once}{adimlar(liste)}{sonra}</div>'


def asama_yan(baslik, liste, sekil_html, sonra=''):
    return (f'<div class="asama"><h3>{baslik}</h3><div class="yan"><div>{adimlar(liste)}</div>'
            f'<div>{sekil_html}</div></div>{sonra}</div>')


def neden(m):
    return kutu('neden', m, 'Neden:')


def beklenen(m):
    return kutu('beklenen', m, 'Beklenen:')


def dikkat(m):
    return kutu('uyari', m, 'Dikkat:')


def notk(m, b='Not:'):
    return kutu('not', m, b)


def kaydet(m):
    return kutu('foto', m, 'Kaydet:')


# ------------------------------------------------------------------ çizimler
def sekil_akis():
    """Patch'in genel akışı: hangi parça hangi temada."""
    o = [svg_ac(700, 236), ok_tanimi('oka', '#333')]

    def k(x, y, w, h, ust, alt, renk):
        return (R(x, y, w, h, fill=renk, stroke='#333', sw=1.2, rx=7)
                + T(x + w / 2, y + h / 2 - 2, ust, 11, '#111', 'middle', 'bold')
                + T(x + w / 2, y + h / 2 + 12, alt, 9.5, '#333', 'middle'))

    def yol(*p):
        d = 'M' + ' L'.join(f'{x},{y}' for x, y in p)
        return f'<path d="{d}" stroke="#333" stroke-width="1.6" fill="none" marker-end="url(#oka)"/>'

    o.append(k(8, 52, 96, 62, 'Bağlama', 'piezo → UMC22', '#fff3d6'))
    o.append(k(8, 180, 96, 46, 'Nektar', 'klavye', '#fff3d6'))
    o.append(k(126, 62, 84, 42, 'adc~ 2', 'Tema 7', '#e3ecf8'))
    o.append(k(232, 16, 100, 44, 'fzero~ · split', 'Tema 8: perde', '#dcebff'))
    o.append(k(354, 16, 100, 44, 'koma / 12 ton', 'Tema 10', '#dcebff'))
    o.append(k(232, 104, 222, 44, 'peakamp~ · kapı', 'Tema 9: gürlük', '#ddf7e6'))
    o.append(k(126, 180, 328, 46, 'notein → mtof · hız / 127', 'Tema 5', '#f1e6ff'))
    o.append(k(484, 16, 92, 44, 'selector~', 'frekans', '#ffe9d6'))
    o.append(k(484, 104, 92, 44, 'selector~', 'gürlük', '#ffe9d6'))
    o.append(T(530, 172, 'Tema 11: mod 1 / 2', 10, '#7a3d00', 'middle', 'bold'))
    o.append(k(600, 38, 92, 90, 'gen~', 'Tema 1–4', '#f0c35a'))
    o.append(k(600, 180, 92, 46, 'ezdac~', 'hoparlör', '#e3ecf8'))
    o.append(yol((104, 83), (124, 83)))
    o.append(yol((210, 76), (220, 76), (220, 38), (230, 38)))
    o.append(yol((210, 90), (220, 90), (220, 126), (230, 126)))
    o.append(yol((332, 38), (352, 38)))
    o.append(yol((454, 38), (482, 38)))
    o.append(yol((454, 126), (482, 126)))
    o.append(yol((104, 203), (124, 203)))
    o.append(yol((454, 190), (466, 190), (466, 50), (482, 50)))
    o.append(yol((454, 214), (472, 214), (472, 138), (482, 138)))
    o.append(yol((576, 38), (588, 38), (588, 56), (598, 56)))
    o.append(yol((576, 126), (588, 126), (588, 114), (598, 114)))
    o.append(yol((646, 128), (646, 178)))
    o.append(T(604, 59, 'in 1', 8.5, '#5a4500') + T(604, 118, 'in 2', 8.5, '#5a4500'))
    o.append('</svg>')
    return ''.join(o)


def sekil_t7():
    y = Yama(gen=False)
    y.kutu('adc', 20, 15, 'adc~ 2', 1, 1, yeni=True)
    y.kutu('met', 20, 65, 'meter~', 1, 1, yeni=True)
    y.kablo('adc', 0, 'met', 0, sinyal=True, yeni=True)
    y.not_(85, 31, "← UMC22'nin 2. girişi (piezo)", 10)
    y.not_(85, 81, '← seviye göstergesi', 10)
    return y.ciz(olcek=0.95)


def sekil_t8():
    y = Yama(gen=False)
    y.kutu('adc', 20, 15, 'adc~ 2', 1, 1, eski=True)
    y.kutu('fz', 20, 60, 'fzero~', 1, 3, yeni=True)
    y.kutu('sp', 20, 105, 'split 50. 2000.', 3, 2, yeni=True)
    y.kutu('hz', 20, 150, '244.3', 1, 2, 'flo', yeni=True)
    y.kutu('sig', 20, 195, 'sig~', 1, 1, yeni=True)
    y.kutu('sl', 20, 240, 'slide~ 400 400', 3, 1, yeni=True)
    y.kutu('sigF', 180, 195, 'sig~', 1, 1, eski=True)
    y.kutu('m1', 330, 150, '1', 2, 1, 'msg', eski=True)
    y.kutu('sigG', 330, 195, 'sig~', 1, 1, eski=True)
    y.kutu('gen', 20, 300, 'gen~ @exportname baglama_synth', 2, 1, eski=True)
    y.kablo('adc', 0, 'fz', 0, sinyal=True, yeni=True)
    y.kablo('fz', 0, 'sp', 0, yeni=True)
    y.kablo('sp', 0, 'hz', 0, yeni=True)
    y.kablo('hz', 0, 'sig', 0, yeni=True)
    y.kablo('sig', 0, 'sl', 0, sinyal=True, yeni=True)
    y.kablo('sl', 0, 'gen', 0, sinyal=True, yeni=True)
    y.kablo('sigF', 0, 'gen', 0, sinyal=True, sil=True, via=((200, 282),))
    y.kablo('m1', 0, 'sigG', 0, eski=True)
    y.kablo('sigG', 0, 'gen', 1, sinyal=True, eski=True)
    y.not_(85, 76, '← sol çıkış: perde (Hz)', 10)
    y.not_(150, 121, '← 50–2000 Hz dışını at', 10)
    y.not_(85, 166, '← ölçülen Hz', 10)
    y.not_(142, 256, '← yumuşat', 10)
    y.not_(180, 189, "Nektar'dan", 10, '#bbbbbb')
    y.not_(355, 166, '← tıkla: gürlük 1', 10)
    return y.ciz(olcek=0.95)


def sekil_t9():
    y = Yama(gen=False)
    y.kutu('adc', 20, 15, 'adc~ 2', 1, 1, eski=True)
    y.kutu('pk', 200, 60, 'peakamp~ 20', 1, 1, yeni=True)
    y.kutu('mul', 200, 105, '* 3.', 2, 1, yeni=True)
    y.kutu('clip', 200, 150, 'clip 0. 1.', 3, 1, yeni=True)
    y.kutu('gate', 200, 195, 'if $f1 < 0.03 then 0. else $f1', 1, 1, yeni=True)
    y.kutu('gn', 200, 240, '0.42', 1, 2, 'flo', yeni=True)
    y.kutu('sigK', 200, 285, 'sig~', 1, 1, yeni=True)
    y.kutu('sl', 20, 285, 'slide~ 400 400', 3, 1, eski=True)
    y.kutu('sigG', 330, 285, 'sig~', 1, 1, eski=True)
    y.kutu('gen', 20, 345, 'gen~ @exportname baglama_synth', 2, 1, eski=True)
    y.kablo('adc', 0, 'pk', 0, sinyal=True, yeni=True)
    for a, b in (('pk', 'mul'), ('mul', 'clip'), ('clip', 'gate'), ('gate', 'gn'), ('gn', 'sigK')):
        y.kablo(a, 0, b, 0, yeni=True)
    y.kablo('sigK', 0, 'gen', 1, sinyal=True, yeni=True)
    y.kablo('sl', 0, 'gen', 0, sinyal=True, eski=True)
    y.kablo('sigG', 0, 'gen', 1, sinyal=True, sil=True, via=((330, 330),))
    y.not_(300, 76, "← tepe değer, 20 ms'de bir", 10)
    y.not_(250, 121, '← hassasiyet', 10)
    y.not_(293, 166, '← 0 ile 1 arası', 10)
    y.not_(437, 211, '← kapı', 10)
    y.not_(265, 256, '← gürlük', 10)
    y.not_(20, 279, "Tema 8'den", 10, '#bbbbbb')
    y.not_(330, 279, 'Nektar hızı ve 1/0', 10, '#bbbbbb')
    return y.ciz(olcek=0.95)


def sekil_t10():
    y = Yama(gen=False)
    y.kutu('sp', 20, 15, 'split 50. 2000.', 3, 2, eski=True)
    y.kutu('e1', 150, 60, 'expr 69. + 12. * log($f1 / 440.) / log(2.)', 1, 1, yeni=True)
    y.kutu('n1', 150, 105, '58.81', 1, 2, 'flo', yeni=True)
    y.kutu('e2', 150, 150, 'expr int($f1 + 0.5)', 1, 1, yeni=True)
    y.kutu('e3', 330, 150, 'expr ($f1 - int($f1 + 0.5)) * 100.', 1, 1, yeni=True)
    y.kutu('cent', 330, 195, '-18.6', 1, 2, 'flo', yeni=True)
    y.kutu('mt', 150, 195, 'mtof', 1, 1, yeni=True)
    y.kutu('mod', 220, 195, '% 12', 2, 1, yeni=True)
    y.kutu('zl', 220, 240, 'zl lookup Do Do# Re Re# Mi Fa Fa# Sol Sol# La La# Si', 2, 2, yeni=True)
    y.kutu('nota', 220, 285, 'Si', 2, 1, 'msg', yeni=True, w=40)
    y.kutu('tog', 30, 240, '', 1, 1, 'tog', yeni=True)
    y.kutu('add', 30, 285, '+ 1', 2, 1, yeni=True)
    y.kutu('sw', 20, 330, 'switch 2 1', 3, 1, yeni=True)
    y.kutu('sig', 20, 380, 'sig~', 1, 1, eski=True)
    for a, ao, b, bi in (('sp', 0, 'e1', 0), ('e1', 0, 'n1', 0), ('n1', 0, 'e2', 0), ('n1', 0, 'e3', 0),
                         ('e2', 0, 'mt', 0), ('e2', 0, 'mod', 0), ('e3', 0, 'cent', 0), ('mod', 0, 'zl', 0),
                         ('zl', 0, 'nota', 1), ('tog', 0, 'add', 0), ('add', 0, 'sw', 0), ('mt', 0, 'sw', 2),
                         ('sw', 0, 'sig', 0)):
        y.kablo(a, ao, b, bi, yeni=True)
    y.kablo('sp', 0, 'sw', 1, yeni=True, via=((10, 48), (10, 318), (63, 318)))
    y.not_(473, 76, '← Hz → nota no (küsuratlı)', 10)
    y.not_(215, 121, '← ör. 58.81', 10)
    y.not_(603, 166, '← cent', 10)
    y.not_(395, 211, '← ör. −18.6 cent: koma!', 10)
    y.not_(602, 256, '← nota adı', 10)
    y.not_(268, 301, '← en yakın nota', 10)
    y.not_(30, 233, '12 tona yuvarla', 10)
    y.not_(113, 346, '← 1: koma (ham Hz)  2: 12 ton', 10)
    y.not_(70, 396, "→ slide~ → gen~ (Tema 8'deki sig~)", 10, '#bbbbbb')
    return y.ciz(olcek=0.95)


def sekil_t11():
    y = Yama(gen=False)
    y.kutu('slC', 90, 15, 'slide~ 400 400', 3, 1, eski=True)
    y.kutu('sigF', 220, 15, 'sig~', 1, 1, eski=True)
    y.kutu('sigK', 330, 15, 'sig~', 1, 1, eski=True)
    y.kutu('sigG', 430, 15, 'sig~', 1, 1, eski=True)
    y.kutu('rF', 20, 80, 'r mod', 0, 1, yeni=True)
    y.kutu('rG', 260, 80, 'r mod', 0, 1, yeni=True)
    y.kutu('selF', 20, 130, 'selector~ 2 1', 3, 1, yeni=True)
    y.kutu('selG', 260, 130, 'selector~ 2 1', 3, 1, yeni=True)
    y.kutu('gen', 20, 200, 'gen~ @exportname baglama_synth', 2, 1, eski=True)
    y.kutu('lb', 540, 15, 'loadbang', 1, 1, yeni=True)
    y.kutu('m1', 540, 80, '1', 2, 1, 'msg', yeni=True)
    y.kutu('m2', 575, 80, '2', 2, 1, 'msg', yeni=True)
    y.kutu('smod', 540, 130, 's mod', 1, 0, yeni=True)
    y.kablo('slC', 0, 'selF', 1, sinyal=True, yeni=True)
    y.kablo('sigF', 0, 'selF', 2, sinyal=True, yeni=True)
    y.kablo('sigK', 0, 'selG', 1, sinyal=True, yeni=True)
    y.kablo('sigG', 0, 'selG', 2, sinyal=True, yeni=True)
    y.kablo('rF', 0, 'selF', 0, yeni=True)
    y.kablo('rG', 0, 'selG', 0, yeni=True)
    y.kablo('selF', 0, 'gen', 0, sinyal=True, yeni=True)
    y.kablo('selG', 0, 'gen', 1, sinyal=True, yeni=True)
    for a, b in (('lb', 'm1'), ('m1', 'smod'), ('m2', 'smod')):
        y.kablo(a, 0, b, 0, yeni=True)
    y.not_(90, 8, 'çalgı: frekans', 10, '#bbbbbb')
    y.not_(220, 8, 'Nektar: frekans', 10, '#bbbbbb')
    y.not_(330, 8, 'çalgı: gürlük', 10, '#bbbbbb')
    y.not_(430, 8, 'Nektar: gürlük', 10, '#bbbbbb')
    y.not_(540, 168, '1 = çalgı, 2 = klavye', 10)
    y.not_(540, 183, 'Teensy butonu da buraya', 10)
    return y.ciz(olcek=0.95)


# ------------------------------------------------------------------ belge
def baslik_duzelt(parcalar):
    """max_baslangic'ten gelen Tema 0–3 başlıklarına PDF adımı etiketi ekler."""
    degis = {
        '<h2 style="margin-top:20px">Tema 0 – Hazırlık</h2>':
            '<h2 style="margin-top:20px">Tema 0 – Hazırlık<span class="etiket">başlangıç</span></h2>',
        '<h2 style="margin-top:20px">Tema 1 – Dalgalar</h2>':
            '<h2 style="margin-top:20px">Tema 1 – Dalgalar<span class="etiket">PDF Adım 1</span></h2>',
        '<div class="sayfa"></div><h2>Tema 2 – Filtre</h2>':
            '<div class="sayfa"></div><h2>Tema 2 – Filtre<span class="etiket">PDF Adım 2</span></h2>',
        '<div class="sayfa"></div><h2>Tema 3 – Zarf</h2>':
            '<div class="sayfa"></div><h2>Tema 3 – Zarf<span class="etiket">PDF Adım 3</span></h2>',
    }
    return [degis.get(x, x) for x in parcalar]


def tema6_notu(parcalar):
    """Tema 6 başlığının hemen altına lisans uyarısı ekler."""
    sonuc = []
    for x in parcalar:
        sonuc.append(x)
        if 'Tema 6 – Dışa aktarma' in x and x.startswith('<div class="sayfa"></div><h2>'):
            sonuc.append(dikkat("Evdeki Max'te bu tema çalışmaz (Max Console: “gen is not authorized”, yani Gen lisansı yok). "
                                "Tema 6'yı <b>okuldaki lisanslı Max'te</b> yap. Beklemeden Tema 7'ye geçebilirsin."))
    return sonuc


def giris():
    p = []
    k = '<span class="kare"></span>'
    p.append('<div class="kapak"><h1>Patch rehberi: bağlamadan synth\'e</h1>'
             '<p style="font-size:12pt;margin:2px 0 10px">Tek belge: boş patch\'ten (Tema 0) çalgı moduna (Tema 11), sonra cihaz</p>'
             "<p>Patch'i sıfırdan kuruyorsun: <b>Tema 0'dan başla, sırayla git</b>. Her tema bir öncekinin üstüne kurulur. "
             "Sonunda Max'te cihazın yapacağı her şeyi yapan bir patch'in olacak: bağlamayı çalarsın, synth aynı perdede ve aynı "
             "gürlükte çalar, komalar korunur, bir tıkla Nektar'a geçersin. Son sayfada aynı parçaları Teensy'ye nasıl "
             "taşıyacağımız var.</p>"
             "<p>Başka Max belgesine gerek yok: hepsi burada.</p></div>")
    p.append(tablo(['Tema', 'Konu', 'Senin PDF\'inde / cihazda', '✓'], [
        ['0', 'Hazırlık: klasör, patch, gen~ kutusu', '—', k],
        ['1', 'Dalgalar: testere, üçgen, kare, sinüs', 'PDF Adım 1', k],
        ['2', 'Filtre', 'PDF Adım 2', k],
        ['3', 'Zarf: atak, bitiş', 'PDF Adım 3', k],
        ['4', 'Çıkış: seviye, clip', 'PDF Adım 4', k],
        ['5', 'Nektar ile çalma, ayar kutuları', 'PDF Adım 5 · cihazda Aşama 2', k],
        ['6', 'Dışa aktarma (C++) – <b>okulda</b>', 'PDF Adım 6 · cihazda Aşama 2b', k],
        ['7', "Bağlamanın sesi Max'e", 'cihazda Aşama 3', k],
        ['8', 'Perde: fzero~', 'cihazda Aşama 4', k],
        ['9', 'Gürlük ve gürültü kapısı', 'cihazda Aşama 5', k],
        ['10', 'Koma mı, 12 ton mu?', 'tezin ana noktası', k],
        ['11', 'İki mod: çalgı ve klavye', 'cihazda Aşama 7', k],
        ['—', "Patch'ten cihaza", 'son sayfa', k],
    ], genislik=['8%', '50%', '34%', '8%']))
    p.append(sekil(sekil_akis(), "Patch'in genel akışı: gen~ (sarı) Tema 1–4, Nektar (mor) Tema 5, bağlama kısmı Tema 7–11."))
    p.append(kutu('not', "Sırayla git. Her aşamada önce kutuları aç, sonra kabloları bağla. Çizimlerde "
                  "<span style='color:#1e7d32'><b>yeşil</b></span> = o aşamada eklediğin, soluk = önceden kurduğun, "
                  "<span style='color:#c0392b'><b>kırmızı kesik</b></span> = silinecek kablo. Max'te kablolar gri olur; yeşil sadece "
                  "bu belgede. Kutuların yeri senin patch'inde farklı olabilir; kablolar aynı olmalı. Takılırsan yeri yaz "
                  "(örneğin <b>“Aşama 8.3, adım 2”</b>) ve ekran görüntüsü at.", 'Nasıl kullanılır:'))
    p.append(kutu('uyari', "<ul style='margin:2px 0'>"
                  "<li>Patch'i <b>en başta</b> kaydet (Tema 0). Adı Untitled kalırsa Max kapanınca kaybolur.</li>"
                  "<li>Okul bilgisayarı dosyaları silebilir: patch'i <b>USB belleğe</b> kaydet ya da gün sonunda kendine <b>e-postayla</b> gönder.</li>"
                  "<li>Her temanın sonunda <b>Cmd+S</b> ve bir <b>ekran görüntüsü</b>: hem yedek hem tez için.</li></ul>",
                  'Bu sefer kaybolmasın:'))
    p.append('<div class="birlikte"><h3>Kısayollar ve kurallar</h3>')
    p.append('<div class="yan"><div>' + tablo(['Tuş', 'Ne yapar'], [
        ['<b>N</b>', 'obje kutusu'], ['<b>M</b>', 'mesaj kutusu'], ['<b>I</b> / <b>F</b>', 'tam / ondalıklı sayı kutusu'],
        ['<b>T</b>', 'toggle (aç-kapa düğmesi)'], ['<b>C</b>', 'yorum (açıklama yazısı)'],
        ['<b>Cmd + E</b>', 'kilit aç / kapa'], ['<b>Cmd + I</b>', 'Inspector'],
        ['<b>Cmd + Shift + M</b>', 'Max Console'], ['<b>Cmd + S</b>', 'kaydet'], ['<b>Delete</b>', 'seçili kutuyu ya da kabloyu sil'],
    ], genislik=['42%', '58%']) + '</div><div>' + kutu('uyari', "<ul style='margin:2px 0'>"
        "<li>Kutu açmak, taşımak, bağlamak için kilit <b>açık</b>; ses denemek ve mesaja tıklamak için <b>kilitli</b>.</li>"
        "<li>gen~ içinde mesaj kutusu yok: her şey <b>N</b> ile obje kutusu.</li>"
        "<li>İşaret ile sayı arasında <b>boşluk</b>: <code>* 2</code> doğru, <code>*2</code> yanlış.</li>"
        "<li>Adlarda <b>Türkçe harf yok</b>: <code>bitis</code> doğru, <code>bitiş</code> yanlış.</li>"
        "<li>param adlarını sonradan <b>değiştirme</b>: Teensy kodu bu adları kullanacak.</li>"
        "<li>Kablo: kutunun <b>altındaki</b> çıkıştan başla, öbür kutunun <b>üstündeki</b> girişe bırak. Fareyi bir girişin "
        "üstünde beklet: Max o girişin ne olduğunu yazar.</li></ul>", 'Kurallar') + '</div></div></div>')
    p.append(neden("Cihazın mantığını önce Max'te kurup kulakla denersin; kapı eşiği, hassasiyet gibi sayıları burada bulursun ve "
                   "Teensy'de aynılarını kullanırız. Tez için akış: <b>Max'te tasarım → C++ → Teensy'de bilgisayarsız cihaz</b>."))
    return p


def tema7_11():
    p = []
    # ---------------- Tema 7
    p.append('<div class="birlikte">' + tema(7, "Bağlamanın sesi Max'e", 'cihazda Aşama 3'))
    p.append("<p><b>Amaç:</b> Max'in bağlamayı duyması. Buradan sonrası ana patch'te; gen~'in içine dokunmuyoruz.</p>")
    p.append(neden("UMC22'yi şimdilik USB ile bilgisayara bağlıyoruz. Cihazda UMC22'nin çıkışı Teensy'nin A2 girişine gidecek.") + '</div>')
    p.append(asama('Aşama 7.1 – Bağla', [
        "Piezonun jakını UMC22'nin <b>2. girişine</b> (enstrüman girişi) tak. GAIN düğmesi ortada başlasın.",
        "UMC22'yi USB ile <b>bilgisayara</b> bağla.",
        "Max: <b>Options &gt; Audio Status</b>. Input Device ve Output Device: <b>UMC22</b> (adı “USB Audio CODEC” olabilir).",
        "Mac mikrofon izni sorarsa <b>izin ver</b>.",
    ]))
    p.append(asama_yan('Aşama 7.2 – Seviyeyi gör', [
        "<b>N</b> → <code>adc~ 2</code> (2 = UMC22'nin 2. girişi).",
        "<b>N</b> → <code>meter~</code>. <code>adc~ 2</code> → <code>meter~</code>.",
        "ezdac~'ı aç, bağlamayı çal.",
    ], sekil(sekil_t7()), sonra=beklenen("Çaldıkça meter~ yeşil yanar. Kırmızıya giriyorsa UMC22'nin GAIN düğmesini kıs. "
                                         "Hiç oynamıyorsa: Audio Status'taki giriş aygıtına bak, <code>adc~ 1</code> dene.")
        + notk("Bağlamanın kendi sesini UMC22'nin <b>Direct Monitor</b> düğmesiyle kulaklıktan duyarsın. Hoparlör yerine "
               "<b>kulaklık</b> kullan: hoparlörün sesi piezoya geri dönebilir.")))

    # ---------------- Tema 8
    p.append('<div class="birlikte">' + tema(8, 'Perde: fzero~', 'cihazda Aşama 4'))
    p.append(neden("<code>fzero~</code> sesin temel frekansını (Hz) ölçer. Teensy'deki karşılığı <code>AudioAnalyzeNoteFrequency</code>."))
    p.append(sekil(sekil_t8(), 'Tema 8 sonunda. 244.3 Hz örneği: La teli 220 Hz iken segah perdesi (Si koma bemol).') + '</div>')
    p.append(asama('Aşama 8.1 – Ölç', [
        "<b>N</b> → <code>fzero~</code>. <code>adc~ 2</code> → <code>fzero~</code>.",
        "Fareyi <code>fzero~</code>'nun <b>sol çıkışının</b> üstünde beklet: frekans (frequency) yazmalı. "
        "Başka bir çıkışta yazıyorsa o çıkışı kullan.",
        "<b>F</b> → sayı kutusu. <code>fzero~</code>'nun sol çıkışı → sayı kutusu.",
        "Bağlamada tek bir teli çal, sayıya bak. Telefondaki akort uygulamasıyla karşılaştır.",
    ]))
    p.append(asama('Aşama 8.2 – Saçma ölçümleri at', [
        "<b>N</b> → <code>split 50. 2000.</code>. <code>fzero~</code> → split. split'in <b>sol</b> çıkışı → sayı kutusu "
        "(kutuyu split'in altına taşı).",
    ], sonra=neden("50–2000 Hz dışındaki ölçümler hatadır (örneğin tel susarken). <code>split</code> onları sağ çıkışa yollar; "
                   "sağ çıkışı boş bırakıyoruz.")))
    p.append(asama('Aşama 8.3 – Synth\'e ver', [
        "<b>N</b> → <code>sig~</code> → <b>N</b> <code>slide~ 400 400</code>. Sayı kutusu → <code>sig~</code>.",
        "Frekans <code>sig~</code>'i (Tema 1'den, Nektar'ın mtof'u da buna bağlı) → gen~ <b>sol</b> giriş kablosunu <b>sil</b>. "
        "Tema 11'de geri gelecek.",
        "<code>slide~</code> → gen~ <b>sol</b> giriş.",
        "Tema 3'teki <code>1</code> mesajına tıkla: gürlük 1 olur, synth sürekli çalar.",
    ], sonra=beklenen("Bağlamada perde değiştirdikçe synth aynı perdeye kayar. Tel susunca synth son perdede kalır; bunu Tema 9 "
                      "düzeltecek. <code>0</code>'a tıklayınca susar.")
        + neden("Perde ölçümü küçük zıplamalar yapar; <code>slide~</code> bunları yumuşatır (400 örnek ≈ 9 ms). "
                "Perde titriyorsa 400'ü büyüt (ör. 2000).")))

    # ---------------- Tema 9
    p.append('<div class="birlikte">' + tema(9, 'Gürlük ve gürültü kapısı', 'cihazda Aşama 5'))
    p.append(neden("Synth bağlama kadar gür çalsın, bağlama susunca sussun. <code>peakamp~</code> sesin tepe değerini ölçer; "
                   "Teensy'deki karşılığı <code>AudioAnalyzePeak</code>."))
    p.append(sekil(sekil_t9(), 'Tema 9 sonunda.') + '</div>')
    p.append(asama('Aşama 9.1 – Ölç', [
        "<b>N</b> → <code>peakamp~ 20</code>. <code>adc~ 2</code> → <code>peakamp~</code>.",
        "Altına bir <b>F</b> sayı kutusu koy ve çal: sessizken ~0.01, gür çalınca ~0.3 gibi sayılar görürsün.",
    ]))
    p.append(asama('Aşama 9.2 – 0–1 arası ve kapı', [
        "<b>N</b> → <code>* 3.</code> (hassasiyet). peakamp~ → <code>* 3.</code>.",
        "<b>N</b> → <code>clip 0. 1.</code> (0 ile 1 arasında tutar). <code>* 3.</code> → clip.",
        "<b>N</b> → <code>if $f1 &lt; 0.03 then 0. else $f1</code> (kapı). clip → kapı. Kapının altına bir <b>F</b> sayı kutusu.",
    ], sonra=neden("Kapı, 0.03'ün altındaki değerleri (uğultu, parazit) 0 yapar: synth susar. Sayıları değiştirmek için kutuya "
                   "çift tıklayıp yeniden yaz.")))
    p.append(asama('Aşama 9.3 – Synth\'e ver', [
        "<b>N</b> → yeni bir <code>sig~</code>. Kapının altındaki sayı kutusu → yeni <code>sig~</code>.",
        "Gürlük <code>sig~</code>'i (Tema 3'ten; 1/0 mesajları ve Nektar hızı buna bağlı) → gen~ <b>sağ</b> giriş kablosunu "
        "<b>sil</b>. Tema 11'de geri gelecek.",
        "Yeni <code>sig~</code> → gen~ <b>sağ</b> giriş.",
    ], sonra=beklenen("Bağlamayı çalınca synth çalar, susunca bitiş süresinde (300 ms) kapanır. Sessizken açılıyorsa eşiği büyüt "
                      "(0.05). Geç açılıyorsa ya da hiç açılmıyorsa hassasiyeti büyüt (<code>* 6.</code>).")))

    # ---------------- Tema 10
    p.append('<div class="birlikte">' + tema(10, 'Koma mı, 12 ton mu?', 'tezin ana noktası'))
    p.append(neden("Klavye her perdeyi en yakın 12 tonlu notaya yuvarlar. Bizim synth yuvarlamaz: bağlamanın komalı perdesi aynen "
                   "çalınır. Bu temada farkı ekranda görür, kulakla duyarsın."))
    p.append(sekil(sekil_t10(), "Tema 10 sonunda. Örnek: segah (244.3 Hz) en yakın nota olan Si'den 18.6 cent pes.") + '</div>')
    p.append(asama('Aşama 10.1 – Kaç cent sapıyor?', [
        "<b>N</b> → <code>expr 69. + 12. * log($f1 / 440.) / log(2.)</code>. split'in sol çıkışı → bu expr. "
        "Altına bir <b>F</b> sayı kutusu (nota numarası, küsuratlı: ör. 58.81).",
        "<b>N</b> → <code>expr int($f1 + 0.5)</code> (en yakın nota). Sayı kutusu → bu expr.",
        "<b>N</b> → <code>expr ($f1 - int($f1 + 0.5)) * 100.</code> (cent). Sayı kutusu → bu expr → <b>F</b> sayı kutusu.",
    ], sonra=beklenen("Tam notada cent 0'a yakın; komalı perdede −50 ile +50 arasında bir sayı (segahta ≈ −19).")))
    p.append(asama('Aşama 10.2 – Nota adı (isteğe bağlı)', [
        "<b>N</b> → <code>% 12</code>. “En yakın nota” expr'i → <code>% 12</code>.",
        "<b>N</b> → <code>zl lookup Do Do# Re Re# Mi Fa Fa# Sol Sol# La La# Si</code>. <code>% 12</code> → zl.",
        "<b>M</b> → boş mesaj kutusu. zl'nin sol çıkışı → mesajın <b>sağ</b> girişi.",
    ]))
    p.append(asama('Aşama 10.3 – Yuvarlama düğmesi', [
        "<b>N</b> → <code>mtof</code>. “En yakın nota” expr'i → <code>mtof</code> (12 tonlu Hz).",
        "<b>N</b> → <code>switch 2 1</code>. split'in sol çıkışı → switch <b>orta</b> giriş; <code>mtof</code> → switch <b>sağ</b> giriş.",
        "<b>T</b> → toggle → <b>N</b> <code>+ 1</code> → switch <b>sol</b> giriş.",
        "Aşama 8.3'teki sayı kutusu → <code>sig~</code> kablosunu sil. switch → <code>sig~</code>.",
    ], sonra=beklenen("Toggle kapalı: synth bağlamanın komalı perdesini çalar. Açık: en yakın piyano notasını çalar. "
                      "Segah gibi komalı bir perdede aç-kapa yap: farkı duyarsın.")
        + kutu('neden', "Komalı perdelerde ölçtüğün değerleri not al: perde adı, akort uygulamasındaki Hz, fzero~'nun Hz'i ve cent. "
               "Bu tablo tezin “perde doğruluğu” bölümüne girecek. Toggle'ı aç-kapa yaptığın kısa bir video, tezin ana fikrini "
               "en iyi gösteren şey olur.", 'Tez için:')))

    # ---------------- Tema 11
    p.append('<div class="birlikte">' + tema(11, 'İki mod: çalgı ve klavye', 'cihazda Aşama 7'))
    p.append(neden("Cihazda bir düğmeyle bağlama ile Nektar arasında geçeceğiz. Max'te bu işi <code>selector~</code> yapar: "
                   "sol girişe gelen sayı (1 ya da 2) hangi girişin geçeceğini seçer."))
    p.append(sekil(sekil_t11(), 'Tema 11 sonunda. Üstteki slide~ ve üç sig~ önceki temalardan.') + '</div>')
    p.append(asama('Aşama 11.1 – Frekans seçici', [
        "<b>N</b> → <code>selector~ 2 1</code>. Aşama 8.3'teki <code>slide~</code> → <b>orta</b> giriş; frekans <code>sig~</code>'i "
        "(Tema 1'deki, Nektar'ın mtof'u bağlı) → <b>sağ</b> giriş.",
        "<code>slide~</code> → gen~ kablosunu sil. selector~ → gen~ <b>sol</b> giriş.",
    ]))
    p.append(asama('Aşama 11.2 – Gürlük seçici', [
        "<b>N</b> → ikinci <code>selector~ 2 1</code>. Kapının <code>sig~</code>'i → <b>orta</b>; gürlük <code>sig~</code>'i "
        "(Tema 3'teki, Nektar hızı bağlı) → <b>sağ</b> giriş.",
        "Kapının <code>sig~</code>'i → gen~ kablosunu sil. İkinci selector~ → gen~ <b>sağ</b> giriş.",
    ]))
    p.append(asama('Aşama 11.3 – Mod mesajları', [
        "<b>N</b> → <code>r mod</code> iki kez: biri birinci, öteki ikinci selector~'ın <b>sol</b> girişine.",
        "<b>M</b> → <code>1</code> ve <code>2</code> mesajları → <b>N</b> <code>s mod</code>.",
        "<b>N</b> → <code>loadbang</code> → <code>1</code> mesajı.",
    ], sonra=beklenen("<code>1</code>'e tıklayınca bağlama synth'i çalar; <code>2</code>'ye tıklayınca Nektar çalar. "
                      "Patch'i açınca çalgı modunda (1) başlar.")
        + notk("Teensy'ye bağlı butonla mod değiştirmek için <b>ders_max_teensy.pdf</b>, Adım 9: o patch <code>s mod</code> gönderir, "
               "buradaki <code>r mod</code>'lar alır.", 'İstersen:')
        + kaydet("Patch'in tamamının ekran görüntüsü (<code>tema11_tam_patch.png</code>). Patch bitti!")))
    return p


def kapanis():
    p = []
    b = '<span class="cizgi"></span>'
    p.append('<div class="birlikte"><h2>Senin ayarların<span class="etiket">Teensy\'de kullanacağız</span></h2>')
    p.append(tablo(['Ayar', 'Nerede', 'Başlangıç', 'Senin değerin'], [
        ['Hassasiyet', '<code>* 3.</code> (Tema 9)', '3', b],
        ['Kapı eşiği', '<code>if … 0.03 …</code> (Tema 9)', '0.03', b],
        ['Yumuşatma', '<code>slide~ 400 400</code> (Tema 8)', '400', b],
        ['dalga · kesim', 'ayar kutuları (Tema 5)', '1 · 3000 Hz', b],
        ['atak · bitis', 'ayar kutuları (Tema 5)', '20 ms · 300 ms', b],
        ['seviye', 'ayar kutusu (Tema 5)', '0.8', b],
        ['UMC22 GAIN', 'düğmenin konumu', 'orta', b],
    ], genislik=['20%', '38%', '18%', '24%']) + '</div>')
    p.append('<h3>Tez için kayıt</h3>')
    p.append(tablo(['Ne', 'Ne zaman', 'Dosya adı'], [
        ['gen~ penceresi: dalgalar · filtre · zarf', 'Tema 1, 2, 3 sonu', '<code>tema1_dalgalar.png</code> …'],
        ['gen~ penceresi: tam yama (tezin ana şekli)', 'Tema 4 sonu', '<code>tema4_gen_tam.png</code>'],
        ['Ana patch ve Nektar ile çalma videosu (20–30 sn)', 'Tema 5 sonu', '<code>tema5_ana_patch.png</code>, <code>tema5_nektar.mp4</code>'],
        ['Inspector export ayarı ve gen_export klasörü', 'Tema 6 sonu', '<code>tema6_export.png</code>'],
        ['meter~ ve Hz kutusu (akort uygulamasıyla)', 'Tema 7, 8 sonu', '<code>tema8_perde.png</code>'],
        ['Cent kutusu (komalı perde) ve 12 ton aç-kapa videosu', 'Tema 10 sonu', '<code>tema10_koma.png</code>, <code>tema10_koma.mp4</code>'],
        ['Patch\'in tamamı', 'Tema 11 sonu', '<code>tema11_tam_patch.png</code>'],
    ], genislik=['50%', '20%', '30%']))
    p.append("<p class='kucuk'>Her görüntünün altına kısa bir not yaz: ne yaptın, hangi nesneler, neden. <b>Neden</b> kutuları tez metni "
             "için hazır özetlerdir.</p>")
    p.append('<h3>Sık sorunlar</h3>')
    p.append(tablo(['Sorun', 'Ne yap'], [
        ['Hiç ses yok', "<code>ezdac~</code> açık mı? Audio Status'ta çıkış aygıtı doğru mu? Tema 3'ten sonra: <code>1</code>'e tıkladın mı? "
                        "<code>seviye</code> 0 mı? Tema 11'den sonra: mod doğru mu?"],
        ['Kesik çizgili kutu', "Yazım hatası (boşluk, nokta, Türkçe harf, yanlış ad). Max Console'a bak (Cmd+Shift+M)."],
        ['Kablo bağlanmıyor', 'Yanlış giriş. Fareyi girişin üstünde beklet, adını oku.'],
        ['gen~ penceresi açılmıyor', 'Patch kilitli mi? <b>Window</b> menüsünde gen~ penceresi var mı?'],
        ['exportcode çalışmıyor', "“gen is not authorized”: Gen lisansı yok. Okuldaki lisanslı Max'te yap."],
        ["Nektar'dan nota gelmiyor", '<b>Options &gt; MIDI Setup</b>: Impact LX88+ açık mı? Kabloyu çıkarıp tak.'],
        ['meter~ oynamıyor', "Audio Status'ta giriş UMC22 mi? <b>System Settings &gt; Privacy &amp; Security &gt; Microphone</b>'da "
                             "Max açık mı? <code>adc~ 1</code> dene, GAIN'i aç."],
        ['Hz kutusu boş ya da saçma', "Tek tel çal, biraz gür çal. Sayı kutusu split'in <b>sol</b> çıkışında mı?"],
        ['Synth hep çalıyor / hiç çalmıyor', "Kapı eşiğini büyüt (0.05) / hassasiyeti büyüt (<code>* 6.</code>). Tema 3'teki "
                                            "<code>1</code> açık kalmış olabilir: <code>0</code>'a tıkla."],
        ["Synth'in perdesi titriyor", '<code>slide~ 400 400</code> → <code>slide~ 2000 2000</code>.'],
        ['12 ton düğmesi bir şey yapmıyor', "<code>switch 2 1</code> mi? Toggle → <code>+ 1</code> → switch'in <b>sol</b> girişi mi?"],
        ['Uğultu, çınlama', 'Hoparlör piezoya yakın: kulaklık kullan, sesi kıs.'],
    ], genislik=['30%', '70%']))
    p.append(notk("Hazır örnekler: <code>max/baglama_synth.maxpat</code> (Tema 1–5'in karşılığı) ve "
                  "<code>max/baglama_synth_demo.maxpat</code> (Tema 7–11'in karşılığı; düzeni ve birkaç kutusu farklı, mantığı aynı).",
                  'Takılırsan:'))
    p.append('<div class="sayfa"></div><h2>Ek – gen~ yamasının tamamı<span class="etiket">Tema 1–4</span></h2>')
    p.append(sekil(gen_sekli(4, son=True, olcek=0.86),
                   'Renkler temaları gösterir: <span style="color:#4aa3ff"><b>mavi</b></span> Tema 1, '
                   '<span style="color:#ff9f43"><b>turuncu</b></span> Tema 2, <span style="color:#2ecc71"><b>yeşil</b></span> Tema 3, '
                   '<span style="color:#c084fc"><b>mor</b></span> Tema 4. Kendi yamanla karşılaştır: yerler farklı olabilir, kablolar aynı olmalı.'))
    # ---------------- cihaza geçiş
    p.append('<div class="sayfa"></div><div class="birlikte">')
    p.append('<h2>Patch\'ten cihaza<span class="etiket">sonraki iş</span></h2>')
    p.append('<p>Patch\'teki her parçanın Teensy\'de bir karşılığı var. Cihazı bu sırayla, aşama aşama kuracağız: '
             'kodu ben yazarım, sen yükleyip denersin, sonucu yazarsın.</p>')
    p.append(tablo(['Max\'te (prototip)', 'Teensy\'de (cihaz)', 'Aşama'], [
        ['<code>ezdac~</code>', '<code>AudioOutputI2S</code> → PCM5102A → kulaklık', '1'],
        ['<code>notein</code> (Nektar)', '<code>USBHost_t36</code> + <code>MIDIDevice</code>', '2'],
        ['gen~ synth (Tema 1–4)', '<code>exportcode</code> → <code>AudioGenSynth</code> (C++)', '2b'],
        ['<code>adc~ 2</code> (UMC22 → USB)', '<code>AudioInputAnalog</code> (A2); UMC22 çıkışı → giriş devresi', '3'],
        ['<code>fzero~</code> + <code>split 50. 2000.</code>', '<code>AudioAnalyzeNoteFrequency</code> + aynı sınırlar', '4'],
        ['<code>peakamp~</code>, <code>* 3.</code>, kapı, <code>slide~</code>', '<code>AudioAnalyzePeak</code> + senin sayıların', '5'],
        ['—', 'kayıtlı çalgı sesleri (SD kart): zurna, ney…', '6'],
        ['<code>selector~</code> + mod 1/2, <code>switch</code> (12 ton)', 'butonlar (pin 2–5), LED', '7'],
        ['ayar kutuları', 'Nektar\'ın potları', '2, 7'],
    ], genislik=['36%', '52%', '12%']))
    p.append('<h3>Cihaz için senden lazım olanlar</h3>')
    p.append(adimlar([
        "<b>Lehim:</b> PCM5102A'nın pinleri ve arka yüzdeki köprüler, Nektar için USB host telleri, Teensy'nin pinleri.",
        "<b>Okulda:</b> Tema 6 (exportcode) → <code>gen_export</code> klasörünü zip'le, bana gönder.",
        "<b>Sonra:</b> Aşama 1 (440 Hz testi) → 2 → 2b → 3 → 4 → 5 → 6 → 7. Her aşamanın sonunda ne duyduğunu yaz.",
    ]))
    p.append('</div>')
    return p


def uret():
    p = [EK_CSS] + giris()
    p += baslik_duzelt(tema0_3())
    p += tema6_notu(tema4_6())
    p += tema7_11()
    p += kapanis()
    return belge('Patch rehberi: bağlamadan synth\'e', '\n'.join(p))


if __name__ == '__main__':
    import sys
    hedef = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    with open(os.path.join(hedef, 'patch_rehberi.html'), 'w', encoding='utf-8') as f:
        f.write(uret())
    print('patch_rehberi.html yazıldı')
