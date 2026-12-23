# -*- coding: utf-8 -*-
"""Bağlama Synth – Max prototip (demo) patch'ini üretir.
gen~ kısmı, çalışan test patch'inden (baglama_synth.maxpat) aynen alınır.
Kullanım: python3 demo_uret.py  → ../baglama_synth_demo.maxpat
"""
import json
import os

BURASI = os.path.dirname(os.path.abspath(__file__))
TEST = os.path.join(BURASI, '..', 'baglama_synth.maxpat')
CIKTI = os.path.join(BURASI, '..', 'baglama_synth_demo.maxpat')
APP = {"major": 8, "minor": 6, "revision": 2, "architecture": "x64", "modernui": 1}


class Yama:
    def __init__(self):
        self.kutular, self.kablolar, self.n = [], [], 0

    def _id(self):
        self.n += 1
        return f"obj-{self.n}"

    def obj(self, yazi, x, y, nin, nout, tip=None, w=None, **ek):
        k = self._id()
        b = {"id": k, "maxclass": "newobj", "numinlets": nin, "numoutlets": nout,
             "patching_rect": [x, y, w or max(40, round(7.2 * len(yazi) + 14)), 22.0], "text": yazi}
        if nout:
            b["outlettype"] = tip or [""] * nout
        b.update(ek)
        self.kutular.append({"box": b})
        return k

    def kutu(self, sinif, x, y, nin, nout, tip, w=50, h=22, **ek):
        k = self._id()
        b = {"id": k, "maxclass": sinif, "numinlets": nin, "numoutlets": nout, "outlettype": tip,
             "patching_rect": [x, y, w, h]}
        b.update(ek)
        self.kutular.append({"box": b})
        return k

    def msg(self, yazi, x, y):
        return self.kutu("message", x, y, 2, 1, [""], w=max(30, round(7.2 * len(yazi) + 14)), text=yazi)

    def sayi(self, x, y, ondalik=True, w=60, **ek):
        return self.kutu("flonum" if ondalik else "number", x, y, 1, 2, ["", "bang"], w=w,
                         parameter_enable=0, **ek)

    def yorum(self, yazi, x, y, w=300, boyut=12, kalin=False):
        satir = yazi.count("\n") + 1 + int(len(yazi) * boyut * 0.55 / w)
        k = self._id()
        b = {"id": k, "maxclass": "comment", "numinlets": 1, "numoutlets": 0,
             "patching_rect": [x, y, w, satir * (boyut + 6) + 4], "text": yazi, "fontsize": float(boyut)}
        if kalin:
            b["fontface"] = 1
        self.kutular.append({"box": b})
        return k

    def pano(self, x, y, w, h, renk):
        k = self._id()
        self.kutular.append({"box": {"id": k, "maxclass": "panel", "numinlets": 1, "numoutlets": 0,
                                     "patching_rect": [x, y, w, h], "background": 1, "rounded": 10, "mode": 0,
                                     "bgcolor": renk, "bgfillcolor_type": "color", "bgfillcolor_color": renk}})
        return k

    def bag(self, a, ao, b, bi):
        self.kablolar.append({"patchline": {"source": [a, ao], "destination": [b, bi]}})

    def patcher(self, rect):
        return {"fileversion": 1, "appversion": APP, "classnamespace": "box", "rect": rect,
                "bglocked": 0, "openinpresentation": 0, "default_fontsize": 12.0, "default_fontface": 0,
                "default_fontname": "Arial", "gridonopen": 1, "gridsize": [15.0, 15.0], "gridsnaponopen": 1,
                "objectsnaponopen": 1, "statusbarvisible": 2, "toolbarvisible": 1, "boxanimatetime": 200,
                "enablehscroll": 1, "enablevscroll": 1, "description": "", "digest": "", "tags": "",
                "style": "", "subpatcher_template": "", "assistshowspatchername": 0,
                "boxes": self.kutular, "lines": self.kablolar}


def gen_kutusunu_al():
    d = json.load(open(TEST, encoding='utf-8'))
    for b in d['patcher']['boxes']:
        if 'patcher' in b['box'] and b['box'].get('text', '').startswith('gen~'):
            return b['box']['patcher']
    raise SystemExit('gen~ bulunamadı')


def uret():
    y = Yama()
    MAVI, YESIL, MOR, TURUNCU = [0.20, 0.45, 0.80, 0.22], [0.20, 0.65, 0.35, 0.22], [0.55, 0.35, 0.75, 0.22], [0.90, 0.55, 0.20, 0.22]
    # ---------------- başlık
    y.yorum("BAĞLAMA SYNTH – Max prototipi", 20, 8, 600, 20, True)
    y.yorum("Çalgı modu: bağlamanın perdesi ölçülür, gen~ synth aynı perdede çalar (komalar korunur).  "
            "Klavye modu: Nektar ile çalınır.  Son hâli Teensy 4.1'de bilgisayarsız çalışacak.", 20, 38, 1230, 12)
    y.yorum("Hazırlık: UMC22'yi USB ile bilgisayara bağla, piezo 2. girişte (INST).  Options > Audio Status: "
            "giriş ve çıkış aygıtı = UMC22.  Sonra aşağıdaki hoparlör düğmesine (ezdac~) tıkla.", 20, 58, 1230, 12)

    # ---------------- 1. mod
    y.pano(15, 90, 245, 130, TURUNCU)
    y.yorum("1. MOD", 25, 96, 200, 14, True)
    m1 = y.msg("1", 30, 125)
    y.yorum("← Çalgı (bağlama)", 65, 125, 180)
    m2 = y.msg("2", 30, 155)
    y.yorum("← Klavye (Nektar)", 65, 155, 180)
    s_mod = y.obj("s mod", 30, 190, 1, 0)
    y.bag(m1, 0, s_mod, 0)
    y.bag(m2, 0, s_mod, 0)

    # ---------------- 2. çalgı modu
    y.pano(275, 90, 580, 485, MAVI)
    y.yorum("2. ÇALGI MODU – perde ve gürlük takibi", 285, 96, 420, 14, True)
    adc = y.obj("adc~ 1 2", 290, 125, 1, 2, ["signal", "signal"])
    topla = y.obj("+~", 290, 160, 2, 1, ["signal"])
    kazanc = y.obj("*~ 1.", 290, 195, 2, 1, ["signal"])
    f_kaz = y.sayi(360, 160)
    y.yorum("giriş kazancı", 425, 160, 100)
    fz = y.obj("fzero~", 290, 235, 1, 3, ["float", "float", "bang"])
    y.yorum("← perde ölçer (sol çıkış: Hz)", 345, 235, 200)
    ayir = y.obj("split 50. 2000.", 290, 270, 3, 2, ["float", "float"])
    y.yorum("50–2000 Hz dışını at", 400, 270, 140)
    tff = y.obj("t f f", 290, 305, 1, 2, ["float", "float"])
    hz_goster = y.sayi(380, 305, w=70)
    y.yorum("Hz", 452, 305, 30)
    sw = y.obj("switch 2", 290, 420, 3, 1, [""])
    s_sig = y.obj("sig~", 290, 455, 1, 1, ["signal"])
    s_sld = y.obj("slide~ 400 400", 290, 490, 3, 1, ["signal"])
    y.yorum("frekans → 4", 400, 492, 90, 10)
    for a, ao, b, bi in ((adc, 0, topla, 0), (adc, 1, topla, 1), (topla, 0, kazanc, 0), (f_kaz, 0, kazanc, 1),
                         (kazanc, 0, fz, 0), (fz, 0, ayir, 0), (ayir, 0, tff, 0), (ayir, 0, hz_goster, 0),
                         (tff, 0, sw, 1), (sw, 0, s_sig, 0), (s_sig, 0, s_sld, 0)):
        y.bag(a, ao, b, bi)
    # 12 tona yuvarlama düğmesi
    tog = y.kutu("toggle", 450, 125, 1, 1, ["int"], w=24, h=24, parameter_enable=0)
    y.yorum("12 tona yuvarla\nKAPALI: komalar korunur (tez)\nAÇIK: piyano gibi 12 ton", 480, 122, 200, 11)
    s_yuv = y.obj("s yuvarla", 450, 185, 1, 0)
    y.bag(tog, 0, s_yuv, 0)
    r_yuv = y.obj("r yuvarla", 360, 350, 0, 1, [""])
    arti1 = y.obj("+ 1", 360, 385, 2, 1, ["int"])
    y.bag(r_yuv, 0, arti1, 0)
    y.bag(arti1, 0, sw, 0)
    r_hz12 = y.obj("r hz12", 415, 385, 0, 1, [""])
    y.bag(r_hz12, 0, sw, 2)
    # perde analizi: en yakın nota ve cent sapması
    midi = y.obj("expr 69. + 12. * log($f1 / 440.) / log(2.)", 500, 375, 1, 1, [""], w=280)
    y.bag(tff, 1, midi, 0)
    t2 = y.obj("t f f", 500, 410, 1, 2, ["float", "float"])
    y.bag(midi, 0, t2, 0)
    yuv = y.obj("expr int($f1 + 0.5)", 570, 410, 1, 1, ["int"], w=130)
    y.bag(t2, 1, yuv, 0)
    mtof = y.obj("mtof", 715, 410, 1, 1, [""])
    y.bag(yuv, 0, mtof, 0)
    s_hz12 = y.obj("s hz12", 770, 410, 1, 0)
    y.bag(mtof, 0, s_hz12, 0)
    cent = y.obj("expr ($f1 - int($f1 + 0.5)) * 100.", 500, 445, 1, 1, [""], w=230)
    y.bag(t2, 0, cent, 0)
    mod12 = y.obj("% 12", 745, 445, 2, 1, ["int"])
    y.bag(yuv, 0, mod12, 0)
    cent_goster = y.sayi(500, 480, w=60)
    y.yorum("cent sapma (koma!)", 565, 482, 150)
    y.bag(cent, 0, cent_goster, 0)
    isim = y.obj("zl lookup Do Do# Re Re# Mi Fa Fa# Sol Sol# La La# Si", 500, 515, 2, 2, ["", ""], w=345)
    y.bag(mod12, 0, isim, 0)
    nota = y.msg("La", 500, 548)
    y.bag(isim, 0, nota, 1)
    y.yorum("← en yakın nota", 540, 550, 150, 10)
    # gürlük ve gürültü kapısı
    pk = y.obj("peakamp~ 20", 620, 195, 2, 1, ["float"])
    y.bag(kazanc, 0, pk, 0)
    carp = y.obj("* 3.", 620, 230, 2, 1, ["float"])
    f_has = y.sayi(680, 230)
    y.yorum("hassasiyet", 745, 230, 100)
    y.bag(pk, 0, carp, 0)
    y.bag(f_has, 0, carp, 1)
    kirp = y.obj("clip 0. 1.", 620, 265, 3, 1, ["float"])
    y.bag(carp, 0, kirp, 0)
    y.yorum("kapı eşiği", 715, 267, 70, 10)
    f_esik = y.sayi(790, 265)
    kapi = y.obj("if $f1 < $f2 then 0. else $f1", 620, 300, 2, 1, [""], w=200)
    y.bag(kirp, 0, kapi, 0)
    y.bag(f_esik, 0, kapi, 1)
    g_sig = y.obj("sig~", 620, 335, 1, 1, ["signal"])
    y.bag(kapi, 0, g_sig, 0)
    y.yorum("gürlük → 4", 665, 337, 90, 10)

    # ---------------- 3. klavye modu
    y.pano(15, 235, 245, 250, YESIL)
    y.yorum("3. KLAVYE MODU – Nektar", 25, 241, 230, 14, True)
    nin = y.obj("notein", 30, 275, 1, 3, ["int", "int", "int"])
    k_mtof = y.obj("mtof", 30, 315, 1, 1, [""])
    k_bol = y.obj("/ 127.", 120, 315, 2, 1, ["float"])
    k_sig1 = y.obj("sig~", 30, 355, 1, 1, ["signal"])
    k_sig2 = y.obj("sig~", 120, 355, 1, 1, ["signal"])
    y.yorum("nota → Hz        hız → gürlük", 30, 385, 220, 10)
    y.yorum("Tek tuşla çal (tek ses).", 30, 405, 220, 10)
    y.bag(nin, 0, k_mtof, 0)
    y.bag(nin, 1, k_bol, 0)
    y.bag(k_mtof, 0, k_sig1, 0)
    y.bag(k_bol, 0, k_sig2, 0)

    # ---------------- 4. ses motoru (gen~)
    y.pano(15, 570, 840, 255, MOR)
    y.yorum("4. SES MOTORU – gen~ (Max'te tasarlandı, Teensy'ye C++ olarak taşınacak)", 25, 576, 700, 14, True)
    r_mod = y.obj("r mod", 30, 610, 0, 1, [""])
    sel_f = y.obj("selector~ 2 1", 30, 645, 3, 1, ["signal"])
    sel_g = y.obj("selector~ 2 1", 330, 645, 3, 1, ["signal"])
    y.bag(r_mod, 0, sel_f, 0)
    y.bag(r_mod, 0, sel_g, 0)
    y.bag(s_sld, 0, sel_f, 1)
    y.bag(k_sig1, 0, sel_f, 2)
    y.bag(g_sig, 0, sel_g, 1)
    y.bag(k_sig2, 0, sel_g, 2)
    y.yorum("frekans (Hz)", 135, 645, 100, 10)
    y.yorum("gürlük (0–1)", 435, 645, 100, 10)
    gen = y.kutu("newobj", 30, 695, 2, 1, ["signal"], w=320, text="gen~ @exportname baglama_synth",
                 patcher=gen_kutusunu_al())
    y.bag(sel_f, 0, gen, 0)
    y.bag(sel_g, 0, gen, 1)
    r_ayar = y.obj("r ayar", 370, 680, 0, 1, [""])
    y.bag(r_ayar, 0, gen, 0)
    expc = y.msg("exportcode", 450, 680)
    y.bag(expc, 0, gen, 0)
    y.yorum("← Teensy için C++'a çevirir", 540, 680, 200, 10)
    ana = y.obj("*~ 0.5", 30, 735, 2, 1, ["signal"])
    f_ana = y.sayi(100, 735)
    y.yorum("ana ses", 165, 735, 70)
    y.bag(gen, 0, ana, 0)
    y.bag(f_ana, 0, ana, 1)
    dac = y.kutu("ezdac~", 30, 770, 2, 0, [], w=45, h=45)
    y.bag(ana, 0, dac, 0)
    y.bag(ana, 0, dac, 1)
    sc = y.kutu("scope~", 250, 720, 2, 0, [], w=160, h=95)
    y.bag(gen, 0, sc, 0)
    ham = y.obj("*~ 0.", 470, 735, 2, 1, ["signal"])
    f_ham = y.sayi(540, 735)
    y.yorum("ham bağlama sesi\n(0 = kapalı)", 605, 730, 130, 10)
    y.bag(topla, 0, ham, 0)
    y.bag(f_ham, 0, ham, 1)
    y.bag(ham, 0, dac, 0)
    y.bag(ham, 0, dac, 1)

    # ---------------- 5. ayarlar (test patch'iyle aynı)
    y.pano(870, 90, 385, 395, TURUNCU)
    y.yorum("5. AYARLAR (gen~ param'ları)", 880, 96, 360, 14, True)
    ayarlar = [("dalga", False, "1–4"), ("kesim", True, "Hz"), ("atak", True, "ms"),
               ("bitis", True, "ms"), ("seviye", True, "0–1")]
    kutular = []
    for i, (ad, ondalik, not_) in enumerate(ayarlar):
        yy = 135 + i * 62
        y.yorum(f"{ad} ({not_})", 880, yy, 110, 11)
        n = y.sayi(995, yy, ondalik=ondalik)
        p = y.obj(f"prepend {ad}", 1065, yy, 1, 1, [""])
        s = y.obj("s ayar", 1180, yy, 1, 0)
        y.bag(n, 0, p, 0)
        y.bag(p, 0, s, 0)
        kutular.append(n)
    y.yorum("dalga: 1 testere · 2 üçgen · 3 kare · 4 sinüs", 880, 445, 370, 10)

    # ---------------- açılış değerleri
    lb = y.obj("loadbang", 1080, 500, 1, 1, ["bang"])
    ilk1 = y.msg("1 3000. 20. 300. 0.8", 1080, 535)
    up1 = y.obj("unpack 0 0. 0. 0. 0.", 1080, 570, 1, 5, ["int", "float", "float", "float", "float"], w=170)
    y.bag(lb, 0, ilk1, 0)
    y.bag(ilk1, 0, up1, 0)
    for i, n in enumerate(kutular):
        y.bag(up1, i, n, 0)
    ilk2 = y.msg("1. 3. 0.03 0.5 0.", 880, 535)
    up2 = y.obj("unpack 0. 0. 0. 0. 0.", 880, 570, 1, 5, ["float"] * 5, w=180)
    y.bag(lb, 0, ilk2, 0)
    y.bag(ilk2, 0, up2, 0)
    for i, n in enumerate((f_kaz, f_has, f_esik, f_ana, f_ham)):
        y.bag(up2, i, n, 0)
    ilk_mod = y.msg("1", 880, 610)
    y.bag(lb, 0, ilk_mod, 0)
    y.bag(ilk_mod, 0, s_mod, 0)
    ilk_tog = y.msg("0", 915, 610)
    y.bag(lb, 0, ilk_tog, 0)
    y.bag(ilk_tog, 0, tog, 0)
    y.yorum("açılışta: çalgı modu, komalar korunur, başlangıç değerleri", 950, 610, 300, 10)

    y.yorum("Tez noktası: çalgı modunda ölçülen frekans notaya yuvarlanmaz; bağlamanın komalı perdeleri synth'te de "
            "aynen duyulur. '12 tona yuvarla' kutusunu açıp kapatarak farkı dinle.", 880, 650, 370, 11)

    # 4. bölümü (ses motoru) biraz aşağı kaydır: 2. bölüm uzadı
    for k in y.kutular:
        r = k["box"]["patching_rect"]
        if r[1] >= 570 and r[0] < 860:
            r[1] += 20
    return {"patcher": y.patcher([40.0, 60.0, 1270.0, 860.0])}


if __name__ == '__main__':
    d = uret()
    json.dump(d, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('yazıldı:', CIKTI, '| kutu:', len(d['patcher']['boxes']), '| kablo:', len(d['patcher']['lines']))
