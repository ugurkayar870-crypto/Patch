# -*- coding: utf-8 -*-
"""Ders 1 – Teensy'den Max'e veri (Video 2'nin bizim projeye uyarlanmış hâli).
Kullanım: python3 ders1_uret.py → ../ders1_teensy_max.maxpat
Teensy tarafı: ders1_max_arduino/adim8_uc_deger/adim8_uc_deger.ino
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
    y.yorum("Teensy her 20 ms'de bir satır gönderir:  buton · sensör (A2) · sensör × 2   (örnek: 0 127 254)",
            20, 38, 720, 12)

    # ---- 1. bağlan
    y.pano(15, 70, 480, 255, TURUNCU)
    y.yorum("1. BAĞLAN", 25, 76, 200, 14, True)
    y.yorum("a) Arduino IDE'de Serial Monitor'ü KAPAT.\nb) 'print'e tıkla: Max Console'da portlar yazılır.\n"
            "c) Teensy'ninkini (usbmodem…) seç: port a/b/c/d.\nd) Okumayı aç (toggle).\n"
            "e) Teensy'ye kod yüklerken toggle'ı kapat; sonra port mesajına yeniden tıkla.", 25, 98, 460, 11)
    yaz = y.msg("print", 30, 180)
    portlar = [y.msg("port " + h, 85 + 65 * i, 180) for i, h in enumerate("abcd")]
    tog = y.kutu("toggle", 30, 215, 1, 1, ["int"], w=24, h=24, parameter_enable=0)
    y.yorum("← okumayı aç / kapat", 60, 218, 160, 11)
    metro = y.obj("qmetro 10", 30, 250, 2, 1, ["bang"])
    y.yorum("her 10 ms'de bir: \"yeni veri var mı?\"", 115, 252, 250, 11)
    ser = y.obj("serial a 9600", 30, 285, 1, 2, ["int", ""])
    y.yorum("Teensy'nin USB portu", 145, 287, 200, 11)
    y.bag(tog, 0, metro, 0)
    y.bag(metro, 0, ser, 0)
    for m in [yaz] + portlar:
        y.bag(m, 0, ser, 0)

    # ---- 2. satırı çöz (tek sütun, yukarıdan aşağı)
    y.pano(15, 335, 480, 225, MAVI)
    y.yorum("2. GELEN SATIRI SAYIYA ÇEVİR", 25, 341, 360, 14, True)
    sel = y.obj("sel 10 13", 30, 370, 2, 3, ["bang", "bang", ""])
    zl = y.obj("zl group 100", 30, 405, 2, 2, ["", ""])
    itoa = y.obj("itoa", 30, 440, 1, 1, [""])
    fs = y.obj("fromsymbol", 30, 475, 1, 1, [""])
    up = y.obj("unpack 0 0 0", 30, 510, 1, 3, ["int", "int", "int"])
    for metin, yy in [("10 = satır sonu → satırı gönder", 372), ("satırın harflerini toplar", 407),
                      ("harf kodlarını yazıya çevirir", 442), ("yazıyı sayılara çevirir", 477),
                      ("üç sayıyı ayırır", 512)]:
        y.yorum(metin, 150, yy, 235, 11)
    y.bag(ser, 0, sel, 0)
    y.bag(sel, 0, zl, 0)   # satır sonu: topladığını gönder
    y.bag(sel, 2, zl, 0)   # diğer harfler: topla
    y.bag(zl, 0, itoa, 0)
    y.bag(itoa, 0, fs, 0)
    y.bag(fs, 0, up, 0)
    # ham baytlar (Video 2, 06:50): Max'e gelen sayılar, çevirmeden önce
    ham = y.msg("", 400, 370)
    y.bag(ser, 0, ham, 1)
    y.kablolar[-1]["patchline"]["midpoints"] = [34.5, 330.0, 425.5, 330.0]
    y.yorum("ham bayt\n48 = '0'\n49 = '1'\n32 = boşluk\n13, 10 = satır sonu", 400, 396, 92, 10)

    # ---- 3. değerler
    y.pano(15, 570, 480, 120, YESIL)
    y.yorum("3. DEĞERLER", 25, 576, 200, 14, True)
    for metin, xx in [("buton", 45), ("sensör (A2)", 175), ("sensör × 2", 305)]:
        y.yorum(metin, xx, 597, 110, 10)
    n_but = y.sayi(30, 614, ondalik=False)
    n_sen = y.sayi(160, 614, ondalik=False)
    n_iki = y.sayi(290, 614, ondalik=False)
    s_but = y.obj("s buton", 30, 648, 1, 0)
    y.yorum("buton: 1 = basılı, 0 = değil\nsensör ≈ 127, sensör × 2 ≈ 254 olmalı", 110, 648, 380, 10)
    y.bag(up, 0, n_but, 0)
    y.bag(up, 1, n_sen, 0)
    y.bag(up, 2, n_iki, 0)
    y.bag(n_but, 0, s_but, 0)

    # ---- 4. butonla ses (Video 2, 09:46)
    y.pano(510, 70, 500, 240, TURUNCU)
    y.yorum("4. BUTONLA SES (Video 2, 09:46)", 520, 76, 480, 14, True)
    y.yorum("Videodaki gibi: butonun 0/1'i amfiyi (*~) açıp kapatır. Basınca 220 Hz sinüs duyulur.",
            520, 98, 480, 11)
    cyc = y.obj("cycle~ 220", 525, 135, 2, 1, ["signal"])
    r_b1 = y.obj("r buton", 620, 135, 0, 1, [""])
    amp = y.obj("*~ 0.", 525, 175, 2, 1, ["signal"])
    vol = y.obj("*~ 0.2", 525, 210, 2, 1, ["signal"])
    y.yorum("ses seviyesi", 585, 212, 120, 11)
    dac = y.kutu("ezdac~", 525, 245, 2, 0, [], w=44, h=44)
    y.bag(cyc, 0, amp, 0)
    y.bag(r_b1, 0, amp, 1)
    y.bag(amp, 0, vol, 0)
    y.bag(vol, 0, dac, 0)
    y.bag(vol, 0, dac, 1)
    y.yorum("Bizim synth'le: buton → sig~ → gen~'in 2. girişi (gürlük).\nO zaman atak ve bitiş süreleri de duyulur "
            "(PDF, Adım 7b).", 585, 250, 415, 11)

    # ---- 5. buton → demo patch'in modu (bizim proje)
    y.pano(510, 320, 500, 275, TURUNCU)
    y.yorum("5. BUTON → DEMO PATCH'İN MODU", 520, 326, 480, 14, True)
    y.yorum("Her basışta demo patch'in modu değişir: 1 = çalgı, 2 = klavye.\n"
            "baglama_synth_demo.maxpat'i de aç.", 520, 348, 480, 11)
    r_b2 = y.obj("r buton", 525, 385, 0, 1, [""])
    deg = y.obj("change", 525, 415, 1, 3, ["", "int", "int"])
    s1 = y.obj("sel 1", 525, 445, 2, 2, ["bang", ""])
    t2 = y.kutu("toggle", 525, 475, 1, 1, ["int"], w=24, h=24, parameter_enable=0)
    arti = y.obj("+ 1", 525, 507, 2, 1, ["int"])
    n_mod = y.sayi(525, 537, ondalik=False)
    smod = y.obj("s mod", 525, 567, 1, 0)
    for metin, yy in [("sadece değişince geçirir", 417), ("1 = basıldı → bang", 447),
                      ("her bang'de 0 ↔ 1", 478), ("0/1 → 1/2 (mod)", 509)]:
        y.yorum(metin, 620, yy, 280, 11)
    y.yorum("→ demo patch'teki 'r mod'a gider", 590, 569, 250, 11)
    for a, b in [(r_b2, deg), (deg, s1), (s1, t2), (t2, arti), (arti, n_mod)]:
        y.bag(a, 0, b, 0)
    y.bag(n_mod, 0, smod, 0)

    # ---- 6. projede nerede işe yarar
    y.pano(510, 603, 500, 87, MOR)
    y.yorum("BİZİM PROJEDE NE İŞE YARAR?", 520, 609, 480, 14, True)
    y.yorum("• Aşama 4: Teensy'nin ölçtüğü perde (Hz) de böyle gelir; kaydedip tezde kullanırsın.\n"
            "• Videodaki pot = bizde Nektar'ın potları. Asıl sensörümüz bağlama (A2).\n"
            "• Son üründe bilgisayar YOK: bu bağlantı geliştirme ve ölçüm içindir.",
            520, 631, 485, 10)
    return {"patcher": y.patcher([60.0, 60.0, 1030.0, 705.0])}


if __name__ == '__main__':
    d = uret()
    json.dump(d, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('yazıldı:', CIKTI, '| kutu:', len(d['patcher']['boxes']), '| kablo:', len(d['patcher']['lines']))
