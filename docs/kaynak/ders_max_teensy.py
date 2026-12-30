# -*- coding: utf-8 -*-
"""Ders: 'Max + Arduino' videoları (oliver thurley, 1. ve 2. bölüm) Teensy 4.1'e ve
Bağlama Synth projesine uyarlanmış hâli. Kodlar ders1_max_arduino/ klasöründen okunur.
Kullanım: python3 ders_max_teensy.py → ../ders_max_teensy.html
"""
import os
import re
from cizim import belge, adim, kutu, sekil, tablo, Yama, esc, T, C, ok_tanimi, ok, kablo, rozet
from devre_kurulumu import svg_tahta, X_, _Y

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')

EK_CSS = """<style>
.video { border-left:4px solid #7f8c8d; background:#f2f4f5; }
.fark { border-left:4px solid #e67e22; background:#fff3e3; }
.kare { display:inline-block; width:11px; height:11px; border:1.5px solid #333; border-radius:2px; }
pre .y { color:#7a7a7a; }
pre .a { color:#1f4fa3; font-weight:bold; }
.dosya { font-size:9pt; color:#444; margin:2px 0 0; }
h4 { font-size:10.8pt; margin:10px 0 3px; color:#7a3d00; break-after: avoid; }
h2 { display:flex; justify-content:space-between; align-items:center; gap:10px; }
h2 .etiket { float:none; white-space:nowrap; margin-top:0; }
.birlikte { break-inside: avoid; }
</style>"""


# ------------------------------------------------------------------ yardımcılar
def kod_html(metin):
    """C++ kodunu renklendirir: yorumlar gri, anahtar sözcükler mavi."""
    satirlar = []
    for s in metin.rstrip('\n').split('\n'):
        i = s.find('//')
        govde, yorum = (s, '') if i < 0 else (s[:i], s[i:])
        govde = re.sub(r'\b(void|int|if|else)\b', r'<span class="a">\1</span>', esc(govde))
        if yorum:
            govde += f'<span class="y">{esc(yorum)}</span>'
        satirlar.append(govde)
    return '<pre>' + '\n'.join(satirlar) + '</pre>'


def ino(ad):
    with open(os.path.join(KOK, 'ders1_max_arduino', ad, ad + '.ino'), encoding='utf-8') as f:
        return (kod_html(f.read())
                + f'<p class="dosya">Hazırı: <code>ders1_max_arduino/{ad}/{ad}.ino</code></p>')


def baslik(no, ad, zaman):
    return f'<h2>Adım {no} – {ad}<span class="etiket">{zaman}</span></h2>'


def video(m):
    return kutu('video', m, 'Videoda:')


def fark(m):
    return kutu('fark', m, 'Bizde:')


def beklenen(m):
    return kutu('beklenen', m, 'Beklenen:')


def adimlar(liste, bas=1):
    return ''.join(adim(bas + i, m) for i, m in enumerate(liste))


# ------------------------------------------------------------------ çizimler
def sekil_tahta():
    """Breadboard'un üst kısmı: 4a'daki kablo-buton ve mavi (−) ray."""
    s = svg_tahta(aktif=(1,), soluk=(2, 3, 4), rozetli=True, genislik='430')
    s = s.replace('viewBox="0 0 450 705"', 'viewBox="0 8 372 250"', 1)
    mor = '#8e44ad'
    uc = (68, 222)
    ek = [ok_tanimi('okMor', mor)]
    ek.append(T(X_['c'] + 9, _Y(4) + 3.2, '2', 8.5, '#fff', 'start', 'bold'))
    ek.append(kablo((X_['a'], _Y(4)), uc, mor, (120, 150), (100, 226)))
    ek.append(C(X_['a'], _Y(4), 8, stroke='#e74c3c', sw=2.2))
    ek.append(C(48, _Y(9), 7, stroke='#e74c3c', sw=2, ek='stroke-dasharray="3 2"'))
    ek.append(ok(uc[0] - 5, uc[1] - 6, 53, _Y(9) + 6, 'okMor', mor, 1.8))
    ek.append(rozet(X_['a'] - 18, _Y(4) + 14, '1', fill=mor))
    ek.append(rozet(uc[0] + 16, uc[1] + 12, '2', fill=mor))
    return s[:-6] + ''.join(ek) + '</svg>'


def sekil_okuma():
    y = Yama(gen=False)
    y.kutu('tog', 20, 15, '', 1, 1, 'tog')
    y.kutu('qm', 20, 55, 'qmetro 10', 2, 1)
    y.kutu('print', 130, 55, 'print', 2, 1, 'msg')
    y.kutu('port', 185, 55, 'port b', 2, 1, 'msg')
    y.kutu('ser', 20, 100, 'serial a 9600', 1, 2)
    y.kutu('ham', 250, 140, '48', 2, 1, 'msg', w=40)
    y.kutu('sel', 20, 160, 'sel 10 13', 2, 3)
    y.kutu('zl', 20, 210, 'zl group 100', 2, 2)
    y.kutu('itoa', 20, 255, 'itoa', 1, 1)
    y.kutu('fs', 20, 300, 'fromsymbol', 1, 1)
    y.kutu('num', 20, 345, '1', 1, 2, 'num')
    for a, b in [('tog', 'qm'), ('qm', 'ser'), ('print', 'ser'), ('port', 'ser'), ('ser', 'sel'),
                 ('zl', 'itoa'), ('itoa', 'fs'), ('fs', 'num')]:
        y.kablo(a, 0, b, 0)
    y.kablo('ser', 0, 'ham', 1)
    y.kablo('sel', 0, 'zl', 0)
    y.kablo('sel', 2, 'zl', 0)
    y.not_(52, 30, '← aç / kapat', 10)
    y.not_(130, 48, '① tıkla', 10)
    y.not_(185, 48, '② senin harfin', 10)
    y.not_(140, 116, "Teensy'nin portu", 10)
    y.not_(298, 156, '← 6a: ham bayt', 10)
    y.not_(110, 176, '← 10 = satır sonu', 10)
    y.not_(130, 226, '← harfleri toplar', 10)
    y.not_(75, 271, '← harf kodu → yazı', 10)
    y.not_(118, 316, '← yazı → sayı', 10)
    y.not_(90, 361, '← 0 ya da 1', 10)
    return y.ciz(olcek=0.95)


def sekil_ses_video():
    y = Yama(gen=False)
    y.kutu('cyc', 20, 15, 'cycle~ 220', 2, 1, yeni=True)
    y.kutu('num', 150, 15, '1', 1, 2, 'num', eski=True)
    y.kutu('amp', 20, 70, '*~ 0.', 2, 1, yeni=True)
    y.kutu('vol', 20, 120, '*~ 0.2', 2, 1, yeni=True)
    y.kutu('dac', 20, 170, '', 2, 0, 'ezdac', yeni=True)
    y.kablo('cyc', 0, 'amp', 0, sinyal=True, yeni=True)
    y.kablo('num', 0, 'amp', 1, yeni=True)
    y.kablo('amp', 0, 'vol', 0, sinyal=True, yeni=True)
    y.kablo('vol', 0, 'dac', 0, sinyal=True, yeni=True)
    y.kablo('vol', 0, 'dac', 1, sinyal=True, yeni=True)
    y.not_(215, 30, '← buton (Adım 6)', 10)
    y.not_(80, 86, '← amfi: × 0 sessiz, × 1 ses', 10)
    y.not_(80, 136, '← ses seviyesi', 10)
    return y.ciz(olcek=0.95)


def sekil_ses_gen():
    y = Yama(gen=False)
    y.kutu('sig1', 20, 15, 'sig~ 220', 1, 1, yeni=True)
    y.kutu('num', 190, 15, '1', 1, 2, 'num', eski=True)
    y.kutu('sig2', 190, 60, 'sig~', 1, 1, yeni=True)
    y.kutu('gen', 20, 105, 'gen~ @exportname baglama_synth', 2, 1)
    y.kutu('amp', 20, 170, '*~ 0.5', 2, 1, yeni=True)
    y.kutu('dac', 20, 215, '', 2, 0, 'ezdac', yeni=True)
    y.kablo('sig1', 0, 'gen', 0, sinyal=True, yeni=True)
    y.kablo('num', 0, 'sig2', 0, yeni=True)
    y.kablo('sig2', 0, 'gen', 1, sinyal=True, yeni=True)
    y.kablo('gen', 0, 'amp', 0, sinyal=True, yeni=True)
    y.kablo('amp', 0, 'dac', 0, sinyal=True, yeni=True)
    y.kablo('amp', 0, 'dac', 1, sinyal=True, yeni=True)
    y.not_(34, 60, 'frekans: 220 Hz', 10)
    y.not_(255, 31, '← buton', 10)
    y.not_(240, 76, '← gürlük', 10)
    y.not_(34, 146, "↑ test patch'ten kopyala", 10)
    y.not_(78, 186, '← ses seviyesi', 10)
    return y.ciz(olcek=0.95)


def sekil_unpack():
    y = Yama(gen=False)
    y.kutu('fs', 20, 15, 'fromsymbol', 1, 1, eski=True)
    y.kutu('up', 20, 60, 'unpack 0 0 0', 1, 3, yeni=True)
    y.kutu('n1', 20, 115, '0', 1, 2, 'num', yeni=True)
    y.kutu('n2', 110, 115, '127', 1, 2, 'num', yeni=True)
    y.kutu('n3', 200, 115, '254', 1, 2, 'num', yeni=True)
    y.kablo('fs', 0, 'up', 0, yeni=True)
    for i, n in enumerate(('n1', 'n2', 'n3')):
        y.kablo('up', i, n, 0, yeni=True)
    y.not_(118, 31, "← Adım 6'daki sayı kutusu yerine", 10)
    y.not_(20, 155, 'buton', 10)
    y.not_(110, 155, 'sensör (A2)', 10)
    y.not_(200, 155, 'sensör × 2', 10)
    y.not_(20, 170, "→ Adım 7'deki sese", 10)
    return y.ciz(olcek=0.95)


def sekil_mod():
    y = Yama(gen=False)
    y.kutu('n1', 20, 15, '1', 1, 2, 'num', eski=True)
    y.kutu('chg', 20, 60, 'change', 1, 3, yeni=True)
    y.kutu('sel', 20, 105, 'sel 1', 2, 2, yeni=True)
    y.kutu('tog', 20, 150, '', 1, 1, 'tog', yeni=True)
    y.kutu('add', 20, 190, '+ 1', 2, 1, yeni=True)
    y.kutu('nm', 20, 235, '2', 1, 2, 'num', yeni=True)
    y.kutu('smod', 20, 280, 's mod', 1, 0, yeni=True)
    zincir = ['n1', 'chg', 'sel', 'tog', 'add', 'nm', 'smod']
    for a, b in zip(zincir, zincir[1:]):
        y.kablo(a, 0, b, 0, yeni=True)
    y.not_(90, 31, "← buton (unpack'in ilk çıkışı)", 10)
    y.not_(90, 76, '← sadece değişince geçirir', 10)
    y.not_(90, 121, '← 1 gelince (basınca) bang', 10)
    y.not_(90, 166, "← her bang'de 0 ↔ 1", 10)
    y.not_(90, 206, '← 0/1 → 1/2', 10)
    y.not_(90, 251, '← mod', 10)
    y.not_(90, 296, "← demo patch'teki r mod: 1 çalgı, 2 klavye", 10)
    return y.ciz(olcek=0.95)


# ------------------------------------------------------------------ belge
def uret():
    p = [EK_CSS]
    # ---------------- kapak
    p.append('<div class="kapak"><h1>Max + Arduino → Teensy</h1>'
             '<p style="font-size:11.5pt;margin:2px 0 10px">İki videonun (oliver thurley, <i>Max + Arduino</i> 1. ve 2. bölüm) '
             'Bağlama Synth projesine uyarlanmış hâli · adım adım</p>'
             "<p>Teensy 4.1 de Arduino IDE ile, aynı kodla programlanır. Videoyu izlerken bu belgeyi yanında aç. "
             "Her adımda önce <b>Videoda</b> ne yapıldığını, sonra <b>Bizde</b> neyin farklı olduğunu görürsün.</p>"
             "<p>Kodları <b>kendin yaz</b>: öğrenmenin en iyi yolu bu. Takılırsan hazırları "
             "<code>ders1_max_arduino/</code> klasöründe; Max patch'inin hazırı <code>max/ders1_teensy_max.maxpat</code>.</p></div>")
    k = '<span class="kare"></span>'
    p.append(tablo(['Adım', 'Video · zaman', 'Ne yapıyoruz', 'Dosya', '✓'], [
        ['1', '1 · 00:00–05:02', 'Kart: Arduino Uno ↔ Teensy (okuma)', '—', k],
        ['2', '1 · 05:02–18:50', 'IDE ve ilk program: LED yanıp söner', '<code>adim2_blink</code>', k],
        ['3', '1 · 18:50–24:37', 'Breadboard ve dış LED: <b>bizde atla</b>', '—', k],
        ['4', '1 · 24:37–35:29', 'Buton: basınca LED yanar', '<code>adim4_buton</code>', k],
        ['5', '2 · 00:01–04:49', "Teensy'den bilgisayara: Serial Monitor", '<code>adim5_seri</code>', k],
        ['6', '2 · 04:49–09:46', "Max'te okuma: <code>serial</code>", "Max patch · Teensy'de <code>adim5_seri</code> kalır", k],
        ['7', '2 · 09:46–11:48', 'Butonla ses: <code>cycle~</code> ve bizim gen~', "Max patch · Teensy'de <code>adim5_seri</code> kalır", k],
        ['8', '2 · 11:48–19:25', 'Analog değer (A2), üç sayı, <code>unpack</code>', '<code>adim8_uc_deger</code>', k],
        ['9', '2 · 19:25–son', 'Bizim projede: buton → demo patch\'in modu', "Max patch · Teensy'de <code>adim8_uc_deger</code> kalır", k],
    ], genislik=['7%', '17%', '47%', '23%', '6%']))
    p.append(kutu('neden', "Video 1'in ilk dakikası tezin çıkış noktasıyla aynı: klavye “12 ton eşit tampere bir dizi çalmak için iyi” "
                  "ama “bizi sınırlıyor”; çözüm “kendi kontrolcümüzü yapmak” (V1 00:00–00:58). Bizim projede kontrolcü "
                  "<b>bağlamanın kendisi</b>: perde yuvarlanmadan ölçüldüğü için komalar korunuyor. Bu fikri tezin giriş "
                  "bölümünde kaynak göstererek kullanabilirsin (oliver thurley, <i>Introduction to Arduino (Max + Arduino, part 1)</i>, YouTube).",
                  'Tez için:'))

    # ---------------- Adım 1
    p.append('<div class="birlikte">')
    p.append(baslik(1, 'Kart: Arduino Uno ↔ Teensy 4.1', 'Video 1 · 01:25–05:02'))
    p.append(video("Arduino = kart (donanım) + IDE (yazılım). Kartın kalbi bir mikrodenetleyici. USB'den güç alır, "
                   "program yüklenir, seri haberleşme yapılır. Pinlerden giriş okunur, çıkış verilir."))
    p.append(tablo(['', 'Videoda: Arduino Uno', 'Bizde: Teensy 4.1'], [
        ['Kalbi', 'ATmega çipi', 'i.MX RT1062, 600 MHz: ses işlemek için çok daha hızlı'],
        ['USB', 'güç + program yükleme + seri haberleşme', 'aynı'],
        ['Güç', '9 V pil girişi (bilgisayarsız çalışma)', '5 V USB adaptör: son üründe bilgisayar yok'],
        ['Pin gerilimi', '5 V', '<b>3,3 V. Pinler 5 V’a dayanıklı değil!</b>'],
        ['Kart üstü LED', 'pin 13', 'pin 13'],
        ['Analog giriş', 'A0–A5, kartın altında', 'A0–A17; bizimki <b>A2 = pin 16</b>'],
        ['Seri haberleşme pinleri', '0 ve 1 (başka işe kullanılamaz)', 'USB ayrı; 0 ve 1 serbest'],
    ], genislik=['22%', '36%', '42%']))
    p.append(kutu('uyari', "Videoda her şey 5 V. Teensy'de bir pine asla 5 V (VIN) bağlama. "
                  "Videoda 5 V'a giden her şey bizde <b>3,3 V</b>'a gider.", 'Dikkat:'))
    p.append('</div>')

    # ---------------- Adım 2
    p.append(baslik(2, 'IDE ve ilk program', 'Video 1 · 05:02–18:50'))
    p.append(video("İlk program “Hello blinking light”. Yeni sketch: <code>void setup</code> (bir kez çalışır) ve <code>void loop</code> (sürekli tekrar eder). "
                   "Kart üstündeki LED (pin 13) 100 ms yanar, 500 ms söner. <b>✓ Verify</b> ile denetlenir, <b>→ Upload</b> ile yüklenir."))
    p.append(fark("Board olarak Arduino Uno yerine <b>Teensy 4.1</b> seçilir. Yüklerken küçük bir <b>Teensy Loader</b> penceresi "
                  "açılabilir, bu normal. Gerisi aynı: Teensy'de de LED pin 13'te."))
    p.append(adimlar([
        "Arduino IDE'de <b>File &gt; New Sketch</b>.",
        "<b>Tools &gt; Board &gt; Teensy 4.1</b>. <b>Tools &gt; Port</b>: Teensy'nin portu.",
        "Aşağıdaki kodu <b>kendin yaz</b>. Yorumları (<code>//</code> ile başlayan gri yazılar) yazmasan da olur.",
        "<b>✓</b>'ye bas. Kaydetmeni ister: adını <code>adim2_blink</code> koy. Alttaki konsolda hata yoksa <b>→</b> ile yükle.",
    ]))
    p.append(ino('adim2_blink'))
    p.append('<h4>C++ ↔ Max</h4>')
    p.append(tablo(['C++ (Teensy)', "Max'teki karşılığı"], [
        ['<code>void setup() { … }</code>', '<code>loadbang</code>: açılışta bir kez'],
        ['<code>void loop() { … }</code>', 'hiç durmayan bir <code>metro</code>'],
        ['<code>int ledPin = 13;</code>', 'içinde 13 yazan, adı <code>ledPin</code> olan bir kutu'],
        ['<code>pinMode(ledPin, OUTPUT);</code>', '“bu pin bir çıkış”, <code>outlet</code> gibi'],
        ['<code>digitalWrite(ledPin, HIGH);</code>', 'toggle’ı 1 yapmak: pine 3,3 V verilir'],
        ['<code>delay(100);</code>', '<code>delay 100</code>: 100 ms bekle'],
        ['<code>// yorum</code> ve satır sonundaki <code>;</code>', 'comment kutusu ve cümlenin sonundaki nokta'],
        ['sağ tık &gt; <b>Find in Reference</b>', 'nesnenin help dosyası'],
    ], genislik=['45%', '55%']))
    p.append(beklenen("LED kısa yanar (0,1 s), uzun söner (0,5 s). Örnekteki Blink'ten farkı bu ritim."))

    # ---------------- Adım 3
    p.append(baslik(3, 'Breadboard ve dış LED: bizde atla', 'Video 1 · 18:50–24:37'))
    p.append(video("220 Ω direnç ve LED breadboard'a takılır, pin 3'e bağlanır; kodda 13 yerine 3 yazılır."))
    p.append(fark("Bu adımı yapmıyoruz. Breadboard'umuz dolu (Teensy, ses kartı, giriş devresi). Projede LED olarak kart üstündeki "
                  "pin 13 kullanılıyor (durum göstergesi). Pin 3, 4 ve 5 bizde butonlara ayrıldı."))
    p.append('<h4>Videodan aklında kalsın</h4><ul>'
             "<li>Breadboard'da 5'li sıralar (a–e ve f–j) kendi içinde bağlı; kenardaki raylar boydan boya. Bizde de öyle: "
             "26a–26e aynı nokta, R1, R2, K9 ve R3 orada birleşiyor.</li>"
             "<li>LED'in <b>uzun</b> bacağı <b>+</b> (anot), <b>kısa</b> bacağı <b>−</b> (katot). Videoda 22:40'ta ters söyleniyor; bağlantının kendisi doğru.</li>"
             "<li>Teensy'de (3,3 V) LED direnci olarak setteki 1 kΩ yeter.</li></ul>")

    # ---------------- Adım 4
    p.append(baslik(4, 'Buton: basınca LED yansın', 'Video 1 · 24:37–35:29'))
    p.append(video("Buton breadboard'un ortasına takılır: bir bacağı 3,3 V'a, öteki pin 1'e; ayrıca 10 kΩ direnç pin tarafından GND'ye "
                   "(pull-down). Basınca HIGH okunur. Kodda <code>digitalRead</code> ve <code>if … else</code>."))
    p.append(fark("Buton <b>pin 2</b>'de ve dış direnç yok: Teensy'nin içindeki direnç açılır (<code>INPUT_PULLUP</code>). "
                  "Butonun öteki ucu <b>GND</b>'ye gider. Bu yüzden mantık ters: <b>basınca LOW</b>. Projedeki butonlar "
                  "(pin 2–5, Aşama 7) da böyle bağlanacak.<br>Breadboard'da buton takacak yer yok. Butonun işi iki noktayı birbirine "
                  "değdirmek; şimdilik bunu <b>bir kabloyla</b> yapıyoruz."))
    p.append(adimlar([
        "Bir jumper kabloyu <b>4a</b> deliğine tak (sol taraf, 4. sıra: Teensy'nin pin 2'si).",
        "Kablonun öteki ucu boşta kalsın. <b>Basmak</b> = o ucu sol <b>mavi (−)</b> raya değdirmek. <b>Bırakmak</b> = çekmek.",
    ]))
    p.append(sekil(sekil_tahta(), "<b>①</b> Mor kabloyu 4a'ya tak (Teensy'nin pin 2'si). <b>②</b> Boştaki ucu kırmızı "
                                 "kesik çemberdeki gibi mavi (−) raya değdir = butona bas. − ray, K1 kablosuyla Teensy'nin GND'sine bağlı."))
    p.append(kutu('uyari', "Kablonun ucunu sadece mavi (−) raya değdir. Sağ taraftaki 1. sıraya (VIN, 5 V) asla değdirme: pin 2 zarar görür.",
                  'Dikkat:'))
    p.append(adimlar(["Kodu yaz, adını <code>adim4_buton</code> koy ve yükle."], bas=3))
    p.append(ino('adim4_buton'))
    p.append(tablo(['C++ (Teensy)', "Max'teki karşılığı"], [
        ['<code>if (buttonState == LOW) { … } else { … }</code>',
         '<code>sel 0</code>: 0 gelirse sol çıkış, gelmezse sağ çıkış'],
        ['<code>==</code> “eşit mi?”, <code>=</code> “değer ver”', '<code>== 0</code> nesnesi ve bir sayı kutusuna sayı yazmak'],
    ], genislik=['50%', '50%']))
    p.append(beklenen("Kablo mavi (−) raya değince LED yanar, çekince söner."))
    p.append(kutu('not', "Teensy'nin pinleri lehimsiz olduğu için temas bazen kopar. LED tepki vermezse Teensy'yi hafifçe bastır. "
                  "Lehimden sonra bu sorun kalmaz.<br><b>İstersen dene (V1 34:04):</b> basılıyken yanıp sönsün: "
                  "<code>if</code>'in içine Adım 2'deki dört satırı koy.", 'Not:'))

    # ---------------- Adım 5
    p.append(baslik(5, "Teensy'den bilgisayara: Serial Monitor", 'Video 2 · 00:01–04:49'))
    p.append(video("<code>Serial.begin(9600)</code> ile seri haberleşme başlar; <code>Serial.println(buttonState)</code> her döngüde "
                   "durumu yazar. Serial Monitor'de 0'lar akar, basınca 1. Uno'da pin 0 ve 1 seri haberleşmeye ayrıldığı için buton pin 2'ye, "
                   "LED pin 3'e taşınır."))
    p.append(fark("<ul style='margin:2px 0'>"
                  "<li>Teensy'de USB, pin 0 ve 1'i kullanmaz. Bizim buton zaten pin 2'de.</li>"
                  "<li>Teensy çok hızlı: Uno 9600 baud yüzünden kendiliğinden yavaş kalır, Teensy USB'den çok daha hızlı yollar. "
                  "Bu yüzden döngünün sonuna <code>delay(20);</code> koyuyoruz: saniyede 50 satır. Yoksa Max boğulur.</li>"
                  "<li>Bizde basınca LOW okunduğu için, karışmasın diye <code>1</code> ve <code>0</code>'ı biz yazıyoruz.</li></ul>"))
    p.append(adimlar([
        "<code>adim4_buton</code>'u <b>File &gt; Save As</b> ile <code>adim5_seri</code> olarak kaydet, eklemeleri yap, yükle.",
        "Sağ üstteki <b>büyüteç</b> simgesiyle (ya da <b>Tools &gt; Serial Monitor</b>) Serial Monitor'ü aç.",
        "Kabloyu mavi (−) raya değdir, sonra çek.",
        "<b>Serial Monitor'ü kapat.</b> Sonraki adımda portu Max kullanacak; ikisi aynı anda açık olamaz.",
    ]))
    p.append(ino('adim5_seri'))
    p.append(beklenen("Alt alta 0, 0, 0… akar. Kablo raya değince 1, 1, 1…"))

    # ---------------- Adım 6
    p.append(baslik(6, "Max'te okuma: <code style='background:none;color:#fff'>serial</code>", 'Video 2 · 04:49–09:46'))
    p.append(video("Max'te <code>serial</code> nesnesi. <code>print</code> ile port listesi; Arduino'nun portu ve 9600 yazılır. Toggle → "
                   "<code>qmetro</code> → serial. Önce anlamsız sayılar gelir (ASCII). <code>sel 10 13</code>, <code>zl group</code>, "
                   "<code>itoa</code> ve <code>fromsymbol</code> ile sayıya çevrilir."))
    p.append(fark("Teensy'deki kod değişmiyor: Adım 5'teki <code>adim5_seri</code> yüklü kalır, bu adımda sadece Max'te çalışıyoruz. "
                  "Teensy, Max'in port listesinde <b>usbmodem…</b> adıyla görünür. Videoda Arduino 'b' portu; seninki başka harf olabilir."))
    p.append(sekil(sekil_okuma(), 'Adım 6 sonunda patch. Sağdaki <code>48</code> kutusu 6a içindir (ham baytlar).'))
    p.append('<h4>6a – Bağlan ve ham sayıları gör</h4>')
    p.append(adimlar([
        "Yeni patch. <b>N</b> → <code>serial a 9600</code>.",
        "<b>M</b> → <code>print</code> → serial. Kilitle, <code>print</code>'e tıkla. Max Console (Cmd+Shift+M) portları yazar: "
        "<b>usbmodem…</b> olanın harfini bul.",
        "<b>M</b> → <code>port b</code> (b yerine senin harfin) → serial. Tıkla.",
        "<b>T</b> (toggle) → <b>N</b> <code>qmetro 10</code> → serial.",
        "<b>M</b> → boş mesaj kutusu. serial'ın <b>sol</b> çıkışı → mesajın <b>sağ</b> girişi. Toggle'ı aç.",
    ]))
    p.append(beklenen("Mesaj kutusunda anlamsız sayılar: 48, 13, 10… Çünkü Teensy yazı yollar (ASCII): "
                      "'0' = 48, '1' = 49, satır sonu = 13 ve 10."))
    p.append('<h4>6b – Sayıya çevir</h4>')
    p.append(adimlar([
        "<b>N</b> → <code>sel 10 13</code>. serial → sel.",
        "<b>N</b> → <code>zl group 100</code>. sel'in <b>sol</b> çıkışı ve <b>en sağ</b> çıkışı → zl group'un <b>sol</b> girişi.",
        "zl group → <b>N</b> <code>itoa</code> → <b>N</b> <code>fromsymbol</code> → <b>I</b> (sayı kutusu).",
    ], bas=6))
    p.append(kutu('neden', "<code>sel 10</code> satır sonunu (10) yakalar ve zl group'a “topladığını gönder” der. Öteki harfler en sağ "
                  "çıkıştan geçip toplanır; 13 ortadaki çıkıştan çıkar, kullanılmaz. <code>itoa</code> harf kodlarını yazıya, "
                  "<code>fromsymbol</code> yazıyı sayıya çevirir.", 'Neden:'))
    p.append(beklenen("Sayı kutusunda 0; kablo raya değince 1."))
    p.append(kutu('not', "Teensy'ye yeniden kod yüklerken önce toggle'ı kapat. Yükledikten sonra <code>port b</code>'ye bir kez tıkla, "
                  "toggle'ı yeniden aç (V2 18:07).", 'İpucu:'))

    # ---------------- Adım 7
    p.append(baslik(7, 'Butonla ses', 'Video 2 · 09:46–11:48'))
    p.append(video("Buton değeri (0/1) bir <code>*~</code> nesnesine, yani amfiye gider: <code>cycle~</code> sinüsü basınca duyulur, "
                   "bırakınca kesilir. “Bunu perdeye, notalara, preset'lere de bağlayabilirsin.”"))
    p.append(fark("Teensy'deki kod yine <code>adim5_seri</code>. Bu adım da sadece Max'te."))
    p.append('<h4>7a – Videodaki gibi</h4>')
    p.append('<div class="yan"><div>' + adimlar([
        "<b>N</b> → <code>cycle~ 220</code> → <b>N</b> <code>*~ 0.</code> (sol giriş).",
        "Buton sayı kutusu → <code>*~ 0.</code> <b>sağ</b> giriş.",
        "<code>*~ 0.</code> → <b>N</b> <code>*~ 0.2</code> → <code>ezdac~</code>'ın iki girişi.",
    ]) + beklenen("Kablo raya değince 220 Hz sinüs, çekince sessizlik. Kesilirken tık sesi normal.")
        + '</div><div>' + sekil(sekil_ses_video()) + '</div></div>')
    p.append('<h4>7b – Bizim gen~ synth ile</h4>')
    p.append(fark("Videodaki amfinin işini bizim gen~'deki <b>in 2 (gürlük)</b> görüyor. gen~ bunu atak ve bitiş süreleriyle yumuşatır."))
    p.append('<div class="yan"><div>' + adimlar([
        "Test patch'ini (<code>baglama_synth.maxpat</code>) aç, gen~ kutusunu seç, <b>Cmd+C</b>. Bu patch'e <b>Cmd+V</b>.",
        "<b>N</b> → <code>sig~ 220</code> → gen~ <b>sol</b> giriş (frekans).",
        "Buton sayı kutusu → <b>N</b> <code>sig~</code> → gen~ <b>sağ</b> giriş (gürlük).",
        "gen~ → <b>N</b> <code>*~ 0.5</code> → <code>ezdac~</code>.",
    ], bas=4) + beklenen("Ses 20 ms'de açılır; bırakınca 300 ms'de yavaşça kapanır (atak ve bitiş). Aşama 5'te aynı iki girişe "
                         "bağlamanın perdesi ve gürlüğü gelecek.")
        + '</div><div>' + sekil(sekil_ses_gen()) + '</div></div>')

    # ---------------- Adım 8
    p.append(baslik(8, 'Analog değer ve üç sayı', 'Video 2 · 11:48–19:25'))
    p.append(video("Potansiyometrenin orta bacağı A0'a, uçları 5 V ve GND'ye. <code>analogRead</code> 0–1023 verir, <code>map</code> ile "
                   "0–255'e küçültülür. Birden çok değer <code>Serial.print</code> ile, aralarında boşlukla yollanır; sonda "
                   "<code>Serial.println()</code>. Max'te <code>unpack</code> ile ayrılır."))
    p.append(fark("<ul style='margin:2px 0'>"
                  "<li>Potansiyometre listemizde yok. Ama A2'deki giriş devresi (R1 ve R2, iki 10 kΩ) <b>ortada duran bir potansiyometre</b> "
                  "gibi: A2'de 1,65 V var.</li>"
                  "<li>Videodaki <b>5 V</b> yerine Teensy'de <b>3,3 V</b>; <b>A0</b> yerine bizde <b>A2</b>.</li>"
                  "<li>Projede potların işini Nektar'ın 8 potu görecek (Aşama 2). Asıl sensörümüz bağlama: Aşama 3'te piezonun sesi "
                  "aynı A2'ye gelecek.</li></ul>"))
    p.append(adimlar([
        "<code>adim5_seri</code>'yi <code>adim8_uc_deger</code> olarak kaydet, kodu değiştir, yükle.",
        "Serial Monitor'de <code>0 127 254</code> gibi satırlar akmalı. Sonra Serial Monitor'ü kapat.",
    ]))
    p.append(ino('adim8_uc_deger'))
    p.append('<div class="yan"><div>' + adimlar([
        "Max'te fromsymbol'ün altındaki sayı kutusunu sil. <b>N</b> → <code>unpack 0 0 0</code> ve üç sayı kutusu.",
        "unpack'in <b>ilk</b> çıkışını (buton) Adım 7'deki sese bağla.",
    ], bas=3) + '</div><div>' + sekil(sekil_unpack()) + '</div></div>')
    p.append(beklenen("Sayılar: 0, ≈127, ≈254. Kablo değince ilk sayı 1 olur. 1–2 oynaması normal. Sayılar rastgele zıplıyorsa "
                      "A2 pini temas etmiyor (lehimsiz pinler)."))
    p.append(kutu('neden', "1,65 V ÷ 3,3 V × 1023 ≈ 512 → <code>map</code>: 512 × 255 ÷ 1023 ≈ 127.", 'Hesap:'))

    # ---------------- Adım 9
    p.append(baslik(9, 'Bizim projeye bağlamak', 'Video 2 · 19:25–son'))
    p.append(video("Değerleri ses seviyesi, perde gibi “mantıklı” yerlere bağlamakla yetinme: buton rastgele oktav değiştirsin, pot "
                   "döngülerin hızını değiştirsin. LDR, esneme ve bükülme sensörlerini dene."))
    p.append(fark("Teensy'de <code>adim8_uc_deger</code> yüklü kalır. İlk iş olarak butonla demo patch'in modunu değiştiriyoruz (çalgı ↔ klavye). Bu, Aşama 7'deki mod butonunun provası."))
    p.append('<div class="yan"><div>' + adimlar([
        "unpack'in ilk çıkışı → <b>N</b> <code>change</code> → <b>N</b> <code>sel 1</code> → <b>T</b> toggle → <b>N</b> "
        "<code>+ 1</code> → <b>I</b> sayı kutusu → <b>N</b> <code>s mod</code>.",
        "<code>baglama_synth_demo.maxpat</code>'i de aç.",
    ]) + beklenen("Her basışta demo patch'in modu değişir: 2 (klavye) ↔ 1 (çalgı).")
        + kutu('not', "Aşama 4'te Teensy, bağlamanın perdesini (Hz) aynı yolla Max'e yollayabilir. Max'te kaydedip tezdeki perde "
               "doğruluğu grafiğini çizersin. Son üründe ise bilgisayar yok: bu bağlantı sadece geliştirme ve ölçüm için.",
               'Sonra:')
        + '</div><div>' + sekil(sekil_mod()) + '</div></div>')

    # ---------------- sorunlar ve tez
    p.append('<h3>Sık sorunlar</h3>')
    p.append(tablo(['Sorun', 'Ne yap'], [
        ["Max'in port listesinde Teensy yok", "<b>Tools &gt; USB Type: Serial</b> mi? Kodu yükledin mi? USB kablosu veri kablosu mu?"],
        ['Max portu açamıyor', "Arduino IDE'de Serial Monitor açık: kapat. Sonra <code>port b</code>'ye yeniden tıkla."],
        ['Sayılar 48, 49 gibi', '<code>itoa</code> ya da <code>fromsymbol</code> eksik ya da sel kabloları yanlış (sol ve en sağ çıkış).'],
        ['Sayı hiç değişmiyor', 'Toggle açık mı? Doğru harfteki port mu?'],
        ['LED ya da buton tepki vermiyor', "Teensy pinleri lehimsiz: hafifçe bastır. Kablo 4a'da mı (sol taraf, 4. sıra)?"],
        ['Kod yüklenmiyor', "Max'te toggle'ı kapat. Olmazsa Teensy'nin üstündeki küçük düğmeye bir kez bas."],
    ], genislik=['32%', '68%']))
    p.append(kutu('neden', "Teensy 4.1 ile Max arasında USB üzerinden seri haberleşme kuruldu. Teensy her 20 ms'de bir satır metin (ASCII) "
                  "yollar: buton durumu ve A2'deki gerilim. Max'te <code>serial</code>, <code>sel</code>, <code>zl group</code>, "
                  "<code>itoa</code>, <code>fromsymbol</code> ve <code>unpack</code> ile sayılara çevrilir; buton değeri gen~ synth'in "
                  "gürlük girişini ve demo patch'in modunu kontrol eder. Bu bağlantı geliştirme ve ölçüm aracı olarak kullanıldı; "
                  "son üründe bilgisayar yoktur.", 'Tez için özet:'))
    return belge('Max + Arduino → Teensy', '\n'.join(p))


if __name__ == '__main__':
    import sys
    hedef = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    with open(os.path.join(hedef, 'ders_max_teensy.html'), 'w', encoding='utf-8') as f:
        f.write(uret())
    print('ders_max_teensy.html yazıldı')
