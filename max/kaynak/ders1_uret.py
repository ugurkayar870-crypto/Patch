# -*- coding: utf-8 -*-
"""Ders 1 – Teensy'den Max'e veri: [serial] ile okuma patch'ini üretir.
Kullanım: python3 ders1_uret.py → ../ders1_teensy_max.maxpat
Teensy tarafı: ders1_max_arduino/ders1_max_arduino.ino
"""
import json
import os
from demo_uret import Yama

CIKTI = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ders1_teensy_max.maxpat')


def uret():
    y = Yama()
    MAVI, YESIL, TURUNCU, MOR = ([0.20, 0.45, 0.80, 0.22], [0.20, 0.65, 0.35, 0.22],
                                 [0.90, 0.55, 0.20, 0.22], [0.55, 0.35, 0.75, 0.22])
    y.yorum("DERS 1 – Teensy'den Max'e veri", 20, 8, 500, 20, True)
    y.yorum("Teensy her 50 ms'de bir satır gönderir:  A2 değeri · volt · buton   (örnek: 512 1.65 1)",
            20, 38, 700, 12)

    # ---- 1. bağlan
    y.pano(15, 70, 480, 245, TURUNCU)
    y.yorum("1. BAĞLAN", 25, 76, 200, 14, True)
    y.yorum("a) Arduino IDE'de Serial Monitor'ü KAPAT.\nb) 'print'e tıkla: Max Console'da portlar yazılır.\n"
            "c) Teensy'ninkini (usbmodem…) seç: port a/b/c/d.\nd) Okumayı aç (toggle).", 25, 98, 460, 11)
    yaz = y.msg("print", 30, 175)
    portlar = [y.msg("port " + h, 85 + 65 * i, 175) for i, h in enumerate("abcd")]
    tog = y.kutu("toggle", 30, 210, 1, 1, ["int"], w=24, h=24, parameter_enable=0)
    y.yorum("← okumayı aç / kapat", 60, 213, 160, 11)
    metro = y.obj("metro 10", 30, 245, 2, 1, ["bang"])
    y.yorum("her 10 ms'de bir: \"yeni veri var mı?\"", 110, 247, 250, 11)
    ser = y.obj("serial a 9600", 30, 280, 1, 2, ["int", ""])
    y.yorum("Teensy'nin USB portu", 140, 282, 200, 11)
    y.bag(tog, 0, metro, 0)
    y.bag(metro, 0, ser, 0)
    for m in [yaz] + portlar:
        y.bag(m, 0, ser, 0)

    # ---- 2. satırı çöz (tek sütun, yukarıdan aşağı)
    y.pano(15, 325, 480, 215, MAVI)
    y.yorum("2. GELEN SATIRI SAYIYA ÇEVİR", 25, 331, 400, 14, True)
    sel = y.obj("sel 10 13", 30, 360, 2, 3, ["bang", "bang", ""])
    zl = y.obj("zl group 100", 30, 395, 2, 2, ["", ""])
    itoa = y.obj("itoa", 30, 430, 1, 1, [""])
    fs = y.obj("fromsymbol", 30, 465, 1, 1, [""])
    up = y.obj("unpack 0 0. 0", 30, 500, 1, 3, ["int", "float", "int"])
    for metin, yy in [("10 = satır sonu → satırı gönder;  diğer harfler sağdan geçer", 362),
                      ("satırın harflerini toplar", 397),
                      ("harf kodlarını yazıya çevirir", 432),
                      ("yazıyı sayılara çevirir:  512 1.65 1", 467),
                      ("üç sayıyı ayırır", 502)]:
        y.yorum(metin, 175, yy, 315, 11)
    y.bag(ser, 0, sel, 0)
    y.bag(sel, 0, zl, 0)   # satır sonu: topladığını gönder
    y.bag(sel, 2, zl, 0)   # diğer harfler: topla
    y.bag(zl, 0, itoa, 0)
    y.bag(itoa, 0, fs, 0)
    y.bag(fs, 0, up, 0)

    # ---- 3. değerler
    y.pano(15, 550, 480, 110, YESIL)
    y.yorum("3. DEĞERLER", 25, 556, 200, 14, True)
    n_ham = y.sayi(30, 585, ondalik=False)
    n_volt = y.sayi(160, 585)
    n_but = y.sayi(290, 585, ondalik=False)
    y.yorum("A2 (0–1023)\n≈ 512 olmalı", 30, 612, 120, 10)
    y.yorum("volt\n≈ 1,65 olmalı", 160, 612, 120, 10)
    y.yorum("buton: 1 = basılı değil\n         0 = basılı", 355, 587, 135, 10)
    s_but = y.obj("s buton", 290, 625, 1, 0)
    y.bag(up, 0, n_ham, 0)
    y.bag(up, 1, n_volt, 0)
    y.bag(up, 2, n_but, 0)
    y.bag(n_but, 0, s_but, 0)

    # ---- 4. buton → demo patch'in modu
    y.pano(510, 70, 500, 380, TURUNCU)
    y.yorum("4. BUTON → DEMO PATCH'İN MODU", 520, 76, 480, 14, True)
    y.yorum("Butona her basışta demo patch'in modu değişir:\n1 = çalgı, 2 = klavye.  "
            "baglama_synth_demo.maxpat'i de aç.", 520, 98, 480, 11)
    r_but = y.obj("r buton", 525, 150, 0, 1, [""])
    deg = y.obj("change", 525, 185, 1, 3, ["", "int", "int"])
    s0 = y.obj("sel 0", 525, 220, 2, 2, ["bang", ""])
    t2 = y.kutu("toggle", 525, 255, 1, 1, ["int"], w=24, h=24, parameter_enable=0)
    arti = y.obj("+ 1", 525, 290, 2, 1, ["int"])
    n_mod = y.sayi(525, 325, ondalik=False)
    smod = y.obj("s mod", 525, 360, 1, 0)
    for metin, yy in [("sadece değişince geçirir", 187), ("0 = basıldı → bang", 222),
                      ("her bang'de 0 ↔ 1", 258), ("0/1 → 1/2", 292), ("mod: 1 ya da 2", 327),
                      ("demo patch'teki 'r mod'a gider", 362)]:
        y.yorum(metin, 620, yy, 280, 11)
    for a, b in [(r_but, deg), (deg, s0), (s0, t2), (t2, arti), (arti, n_mod), (n_mod, smod)]:
        y.bag(a, 0, b, 0)
    y.yorum("Aşama 7'deki mod butonunun provası.", 520, 410, 480, 11)

    # ---- 5. projede nerede işe yarar
    y.pano(510, 460, 500, 200, MOR)
    y.yorum("BİZİM PROJEDE NE İŞE YARAR?", 520, 466, 480, 14, True)
    y.yorum("• Aşama 4: Teensy'nin ölçtüğü perde (Hz) de böyle Max'e gelir;\n"
            "  grafiğini çizip kaydedebilirsin (tezdeki perde doğruluğu ölçümü).\n"
            "• Aşama 7: mod butonu (çalgı / klavye) burada denendi.\n"
            "• Son üründe bilgisayar YOK: bu bağlantı sadece geliştirme ve ölçüm içindir.\n"
            "• Teensy'ye kod yüklerken bu patch'i kapat (port meşgul kalmasın).",
            520, 492, 485, 11)
    return {"patcher": y.patcher([60.0, 80.0, 1030.0, 680.0])}


if __name__ == '__main__':
    d = uret()
    json.dump(d, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('yazıldı:', CIKTI, '| kutu:', len(d['patcher']['boxes']), '| kablo:', len(d['patcher']['lines']))
