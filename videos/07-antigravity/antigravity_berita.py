"""
Video #7 Berita: aturan Antigravity 1 Des 2026, gaya berita langsung (bukan gaya A).
Naskah: naskah_berita_v2.md. Tahap ini baru PNG frame kunci (belum animasi/suara).

    STILLS=1 ORIENT=vertical manim -s -ql antigravity_berita.py AntigravityBerita
"""
import sys
from pathlib import Path

_DIR = Path(__file__).resolve().parent
_DS = next(p / "design-system" for p in _DIR.parents if (p / "design-system").is_dir())
sys.path.insert(0, str(_DS))
from theme import *  # noqa: E402,F403

_HERE = _DIR  # mark() menyimpan ke folder video ini


def P(x, y):
    """pos() dengan jarak vertikal diregangkan supaya mengisi area aman 9:16."""
    return pos(x, y * 1.3 + 0.4)


def fit(m, w=None):
    w = w or LEBAR_AMAN
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def badge(label, color):
    """Badge sumber: RESMI / DILAPORKAN / BELUM PASTI."""
    return pil(label, color=color, size="mikro")


def baris(simbol, s, color, w=None):
    """Satu baris daftar: simbol ✓/✗ + teks, di dalam kartu beraksen."""
    sim = teks(simbol, color=color, size="h2", weight=BOLD)
    t = teks(s, color=TINTA, size="body")
    g = VGroup(sim, t).arrange(RIGHT, buff=SP["m"])
    return kartu(g, aksen=color, lebar=w or LEBAR_AMAN, tinggi=1.0 * S)


def judul_atas(s, color=TINTA):
    t = fit(judul(s, color=color, size="h1"))
    t.move_to([0, JUDUL_Y, 0]).align_to([AMAN["kiri"], 0, 0], LEFT)
    return t


class AntigravityBerita(KapurScene):
    def construct(self):
        self.camera.background_color = HITAM
        self.b01(); self.b02(); self.b03(); self.b04(); self.b05()
        self.b06(); self.b07(); self.b08(); self.b09()

    # Panjang tiap beat = durasi kalimat suara Ahmad (take 2 Des) + 0.8 dtk ekor.
    SEG = dict(B_01=8.04, B_02=20.15, B_03=11.91, B_04=12.62, B_05=12.04,
               B_06=7.65, B_07=8.54, B_08=6.70, B_09=9.48)
    EKOR = 0.8
    XF = LAMBAT * 0.6

    def tampil(self, nama, *mobs):
        """Crossfade ke beat berikutnya (tanpa layar hitam), tahan sesuai naskah."""
        g = Group(*mobs)
        t0 = self.renderer.time
        print(f"[beat] {nama} {t0:.3f}", flush=True)
        self.clear_fade(g)
        self.mark(nama)
        self.wait(max(0.1, t0 + self.SEG["B_" + nama[:2]] + self.EKOR - self.renderer.time))

    # 1. hook: tabel kemarin vs hari ini
    def b01(self):
        h = judul_atas("Antigravity: kemarin vs hari ini")
        kol_k = teks("30 NOV", color=ABU, size="caption", weight=BOLD)
        kol_h = teks("1 DES", color=TINTA, size="caption", weight=BOLD)
        kol_k.move_to(P(1.1, 3.3)); kol_h.move_to(P(2.9, 3.3))
        baris_data = [
            ("Antigravity app / CLI", True, True),
            ("agy -p di script sendiri", True, True),
            ("Dipanggil dari Claude Code / Codex", False, True),
            ("Login Antigravity di tool pihak ketiga", False, False),
            ("Patungan / jual satu plan", False, False),
        ]
        mobs = [h, kol_k, kol_h]
        for i, (lab, lalu, kini) in enumerate(baris_data):
            y = 2.2 - i * 1.15
            fokus = i == 2
            t = fit(teks(lab, color=KUNYIT if fokus else TINTA, size="caption"), 4.4 * S)
            t.move_to(P(-2.3, y)).align_to([AMAN["kiri"], 0, 0], LEFT)
            c1 = teks("✓" if lalu else "✗", color=DAUN if lalu else SAGA, size="h2", weight=BOLD).move_to(P(1.1, y))
            c2 = teks("✓" if kini else "✗", color=DAUN if kini else SAGA, size="h2", weight=BOLD).move_to(P(2.9, y))
            garis = Line(P(-3.9, y - 0.5), P(3.6, y - 0.5), color=GARIS, stroke_width=2)
            mobs += [t, c1, c2, garis]
        self.tampil("01_hook", *mobs)

    # 2. yang boleh: mockup terminal Claude Code yang menjalankan agy -p sebagai subagent
    def b02(self):
        h = judul_atas("Claude Code manggil Antigravity")
        sub = teks("Antigravity jadi subagent", color=DAUN, size="body").move_to(P(0, 3.55))
        W = LEBAR_AMAN
        sz = "caption"

        def m(s, c=TINTA, size=sz, w=BOLD if False else NORMAL):
            return mono(s, color=c, size=size, weight=w)

        # jendela terminal
        bar_h = 0.5 * S
        titik = VGroup(*[Circle(radius=0.07 * S, fill_color=c, fill_opacity=1, stroke_width=0)
                         for c in (SAGA, JINGGA, DAUN)]).arrange(RIGHT, buff=0.12 * S)
        judul_win = m("claude  ~/toko-online", ABU, "mikro")
        # baris isi terminal
        sambut = VGroup(m("* Claude Code", TOSKA, w=BOLD), m("  cwd: ~/toko-online", ABU, "mikro")).arrange(DOWN, buff=0.08 * S, aligned_edge=LEFT)
        sambut_box = SurroundingRectangle(sambut, color=redup(TOSKA, 0.9), buff=0.18 * S, corner_radius=0.08 * S, stroke_width=1.5 * S)
        sambut_g = VGroup(sambut_box, sambut)
        u = VGroup(m(">", LANGIT, w=BOLD), m("review src/app.py pakai Gemini", LANGIT)).arrange(RIGHT, buff=0.15 * S)
        c1 = VGroup(m("●", TOSKA), m("Bash(", TINTA), m('agy -p "review src/app.py"', KUNYIT), m(")", TINTA)).arrange(RIGHT, buff=0.06 * S)
        c2 = VGroup(m("└", ABU), m("Running...", ABU)).arrange(RIGHT, buff=0.15 * S)
        r1 = VGroup(m("└", ABU), m("2 bug: baris 14, 31", DAUN)).arrange(RIGHT, buff=0.15 * S)
        a1 = VGroup(m("●", TOSKA), m("Antigravity nemu 2 bug.", TINTA)).arrange(RIGHT, buff=0.15 * S)
        a2 = m("  Mau aku perbaiki?", TINTA)
        isi = VGroup(sambut_g, u, c1, r1, a1, a2).arrange(DOWN, buff=0.32 * S, aligned_edge=LEFT)
        c2.move_to(r1, aligned_edge=LEFT)          # "Running..." lalu diganti hasil
        # kotak input di bawah
        inp = VGroup(m(">", ABU), m("_", ABU)).arrange(RIGHT, buff=0.15 * S)
        hint = m("? for shortcuts", ABU, "mikro")
        lebar_isi = W - 0.7 * S
        fit(isi, lebar_isi)
        c2.scale(r1.height / c2.height if c2.height else 1).move_to(r1, aligned_edge=LEFT)
        inp_box = RoundedRectangle(width=lebar_isi, height=0.55 * S, corner_radius=0.08 * S,
                                   stroke_color=ABU_GELAP, stroke_width=1.5 * S, fill_opacity=0)
        tinggi = bar_h + isi.height + inp_box.height + hint.height + 1.3 * S
        win = RoundedRectangle(width=W, height=tinggi, corner_radius=0.16 * S, fill_color=PERMUKAAN,
                               fill_opacity=1, stroke_color=ABU_GELAP, stroke_width=2 * S).move_to(P(0, 0.35))
        bar = Rectangle(width=W, height=bar_h, fill_color=GARIS, fill_opacity=1, stroke_width=0)
        bar.align_to(win, UP); bar.set_x(win.get_x())
        titik.move_to(bar).align_to(win, LEFT).shift(RIGHT * 0.3 * S)
        judul_win.move_to(bar)
        isi.next_to(bar, DOWN, buff=0.35 * S).align_to(win, LEFT).shift(RIGHT * 0.35 * S)
        inp_box.next_to(isi, DOWN, buff=0.35 * S).align_to(isi, LEFT)
        inp.move_to(inp_box).align_to(inp_box, LEFT).shift(RIGHT * 0.15 * S)
        hint.next_to(inp_box, DOWN, buff=0.1 * S).align_to(inp_box, LEFT)
        bingkai = VGroup(win, bar, titik, judul_win, sambut_g, inp_box, inp, hint)

        fiktif = teks("contoh, hasil fiktif", color=ABU, size="mikro").next_to(win, DOWN, buff=SP["s"]).align_to(win, RIGHT)
        ket = fit(teks("Claude Code jalanin agy -p kayak perintah terminal biasa", color=ABU, size="caption"))
        ket.next_to(fiktif, DOWN, buff=SP["m"]).set_x(0)
        bd = badge("RESMI · FAQ Google", DAUN).next_to(ket, DOWN, buff=SP["m"])

        t0 = self.renderer.time
        print(f"[beat] 02_boleh {t0:.3f}", flush=True)
        self.clear_fade(Group(h, sub, bingkai))
        # waktu relatif awal beat, dicocokkan ke kalimat suara (suara mulai t0+0.3)
        self.sampai(t0 + 3.4); self.play(FadeIn(u, shift=RIGHT * GESER), run_time=CEPAT + 0.3)
        self.sampai(t0 + 7.5); self.play(FadeIn(c1, shift=RIGHT * GESER), FadeIn(c2), run_time=CEPAT + 0.3)
        self.sampai(t0 + 13.7); self.play(FadeOut(c2), FadeIn(r1), run_time=CEPAT)
        self.sampai(t0 + 17.0); self.play(FadeIn(Group(a1, a2), shift=RIGHT * GESER), run_time=CEPAT + 0.3)
        self.sampai(t0 + 18.6); self.play(FadeIn(Group(ket, bd, fiktif)), run_time=CEPAT)
        self.mark("02_boleh")
        self.sampai(t0 + self.SEG["B_02"] + self.EKOR)

    def clear_fade(self, g):
        if self.mobjects:
            self.play(FadeOut(Group(*self.mobjects)), FadeIn(g), run_time=self.XF)
        else:
            self.play(FadeIn(g), run_time=self.XF)

    def sampai(self, t):
        """Tunggu sampai detik t (absolut)."""
        if t > self.renderer.time + 0.02:
            self.wait(t - self.renderer.time)

    # 3. jalur: headless dan ACP
    def b03(self):
        h = judul_atas("Dua jalur yang didukung")
        k1 = VGroup(teks("Headless", color=DAUN, size="h2", weight=BOLD),
                    mono("agy -p", color=KUNYIT, size="body"),
                    teks("jalan tanpa layar,\ndisuruh lewat perintah", color=ABU, size="caption")).arrange(DOWN, buff=SP["s"])
        k1 = kartu(k1, aksen=DAUN, lebar=LEBAR_AMAN, tinggi=3.0 * S).move_to(P(0, 1.9))
        k2 = VGroup(teks("ACP", color=DAUN, size="h2", weight=BOLD),
                    teks("Agent Client Protocol", color=TINTA, size="body"),
                    teks("editor pihak ketiga memakai Antigravity", color=ABU, size="caption")).arrange(DOWN, buff=SP["s"])
        k2 = kartu(fit(k2, LEBAR_AMAN - 0.6), aksen=DAUN, lebar=LEBAR_AMAN, tinggi=3.0 * S).move_to(P(0, -1.7))
        bd = badge("RESMI · FAQ Google", DAUN).move_to(P(0, -3.7))
        self.tampil("03_jalur", h, k1, k2, bd)

    # 4. yang dilarang
    def b04(self):
        h = judul_atas("Yang tetap dilarang", color=SAGA)
        r1 = baris("✗", "Token login dipakai di app lain", SAGA)
        r2 = baris("✗", "Antigravity jadi proxy model", SAGA)
        r3 = baris("✗", "Patungan / jual satu plan", SAGA)
        g = VGroup(r1, r2, r3).arrange(DOWN, buff=SP["m"]).move_to(P(0, 1.6))
        for r in g:
            fit(r)
        ket = teks("login = kunci tanda kamu sudah masuk\n(token OAuth)", color=ABU, size="caption").move_to(P(0, -1.6))
        bd = badge("RESMI · FAQ Google", DAUN).move_to(P(0, -3.0))
        self.tampil("04_dilarang", h, g, ket, bd)

    # 5. 9router dan tools pihak ketiga lain
    def b05(self):
        h = judul_atas("Tools pihak ketiga lainnya")
        isi = VGroup(mono("OpenClaw", color=TINTA, size="body"),
                     mono("OpenCode", color=TINTA, size="body"),
                     mono("9router", color=KUNYIT, size="body"),
                     teks("dst.", color=ABU, size="body")).arrange(DOWN, buff=SP["s"])
        k = kartu(isi, lebar=5.2 * S, tinggi=3.6 * S).move_to(P(-0.5, 2.0))
        kunci = teks("pakai login Antigravity\ndi luar aplikasi resminya", color=SAGA, size="body").move_to(P(0, -1.3))
        a = panah(k.get_bottom(), kunci.get_top(), color=SAGA)
        ket = teks("contoh kategori, bukan daftar resmi Google", color=ABU, size="caption").move_to(P(0, -2.9))
        bd = badge("TAFSIR", JINGGA).move_to(P(0, -3.6))
        self.tampil("05_router", h, k, a, kunci, ket, bd)

    # 6. sanksi: kutipan FAQ (digambar ulang, bukan screenshot halaman)
    def b06(self):
        h = judul_atas("Kalau melanggar")
        q = VGroup(
            teks("Violations may result in suspension of your Antigravity access with an appeal path for re-enablement, and have ", color=TINTA, size="caption"),
        )
        kutip1 = Paragraph("Violations may result in", "suspension of your Antigravity", "access with an appeal path",
                           "for re-enablement, and have", font=FONT_TEKS, font_size=TIPE["body"], color=TINTA, line_spacing=0.9)
        sorot = Paragraph("no impact on your", "broader Google account.", font=FONT_TEKS,
                          font_size=TIPE["body"], color=KUNYIT, line_spacing=0.9, weight=BOLD)
        kolom = VGroup(kutip1, sorot).arrange(DOWN, buff=SP["s"], aligned_edge=LEFT)
        fit(kolom, LEBAR_AMAN - 0.8)
        kt = kartu(kolom, aksen=ABU_GELAP, lebar=LEBAR_AMAN, tinggi=kolom.height + 1.0 * S).move_to(P(0, 1.4))
        sumber = mono("antigravity.google/docs/faq", color=ABU, size="mikro").next_to(kt, DOWN, buff=SP["s"]).align_to(kt, LEFT)
        id_ = VGroup(pil("cuma akses Antigravity", SAGA, size="body"),
                     pil("ada jalur banding", DAUN, size="body"),
                     pil("akun Google aman", DAUN, size="body")).arrange(DOWN, buff=SP["s"]).move_to(P(0, -2.3))
        bd = badge("RESMI · FAQ Google", DAUN).move_to(P(0, -4.0))
        self.tampil("06_sanksi", h, kt, sumber, id_, bd)

    # 7. 2 Des: langkah pertama
    def b07(self):
        h = judul_atas("2 Desember")
        besar = judul("langkah pertama", color=KUNYIT, size="display")
        fit(besar)
        besar.move_to(P(0, 2.2))
        coret = coret_kapur(besar)
        s1 = teks("kata Logan Kilpatrick (Google DeepMind)\nsoal plan Gemini di tool lain", color=ABU, size="caption").move_to(P(0, 0.5))
        s2 = teks("isinya belum diumumkan", color=TINTA, size="h2").move_to(P(0, -1.2))
        bd = badge("BELUM PASTI", JINGGA).move_to(P(0, -2.4))
        wrn = teks("Hermes / OpenClaw disebut media sebagai kandidat,\nini tebakan, bukan pengumuman", color=ABU, size="mikro").move_to(P(0, -3.3))
        self.tampil("07_dua_des", h, besar, coret, s1, s2, bd, wrn)

    # 8. ringkas (layar akhir 1)
    def b08(self):
        h = judul_atas("Singkatnya")
        ya = kartu(VGroup(teks("BOLEH", color=DAUN, size="h2", weight=BOLD),
                          teks("panggil Antigravity asli\nlewat agy -p atau ACP", color=TINTA, size="body")).arrange(DOWN, buff=SP["s"]),
                   aksen=DAUN, lebar=LEBAR_AMAN, tinggi=3.0 * S).move_to(P(0, 1.9))
        tdk = kartu(VGroup(teks("JANGAN", color=SAGA, size="h2", weight=BOLD),
                           teks("pinjam login\natau patungan plan", color=TINTA, size="body")).arrange(DOWN, buff=SP["s"]),
                    aksen=SAGA, lebar=LEBAR_AMAN, tinggi=3.0 * S).move_to(P(0, -1.7))
        self.tampil("08_ringkas", h, ya, tdk)

    # 9. sumber (layar akhir 2)
    def b09(self):
        h = judul_atas("Sumber")
        s1 = teks("FAQ & terms Antigravity", color=TINTA, size="h2").move_to(P(0, 2.2))
        s2 = mono("antigravity.google/docs/faq", color=LANGIT, size="caption").move_to(P(0, 1.2))
        tgl = teks("dicek 2 Des 2026", color=JINGGA, size="h2", weight=BOLD).move_to(P(0, -0.4))
        cat = teks("Aturan bisa berubah lagi.", color=ABU, size="body").move_to(P(0, -1.6))
        self.tampil("09_sumber", h, s1, s2, tgl, cat)
