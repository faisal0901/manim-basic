# Naskah berita v2: Antigravity, untuk pengguna agent coding

Status: DRAF, belum dirender. Gaya berita langsung (bukan gaya A). Audiens: pengguna Claude Code, Codex, OpenCode, Hermes dan sejenisnya. Fakta per 2 Des 2026, label sumber ada di RISET_fakta.md.

Target ±70 dtk, ±170 kata. Tanpa teaser "part berikutnya". Layar akhir dipecah dua.

| # | Detik | Narasi | Visual | Teks layar | Warna | mark |
|---|---|---|---|---|---|---|
| 1 | 0-6 | Pakai Claude Code atau Codex? Kabar baik dari Google. Mulai 1 Desember, Antigravity boleh dipanggil dari agent lain. | Tabel dua kolom: "30 NOV" ✗ → "1 DES" ✓, baris "dipanggil dari Claude Code / Codex". | 30 NOV ✗ · 1 DES ✓ | SAGA / DAUN | 01_hook |
| 2 | 6-22 | Caranya: kamu tetap buka Claude Code seperti biasa. Minta, misalnya, review file ini pakai Gemini. Claude Code lalu menjalankan perintah agy -p di terminal, sama seperti menjalankan perintah lain. Antigravity yang mengerjakan, hasilnya balik ke Claude Code. Jadi Antigravity bekerja sebagai subagent. | Mockup terminal Claude Code: baris kamu, lalu Claude Code menjalankan `agy -p "review src/app.py"`, lalu hasil kembali. Label "contoh perintah". | Antigravity jadi subagent | LANGIT / TOSKA / KUNYIT / DAUN | 02_boleh |
| 3 | 16-26 | Bisa lewat mode headless, jalan tanpa layar, disuruh lewat perintah. Atau lewat ACP, jadi Zed dan JetBrains juga aman. | Dua jalur: "headless" dan "ACP" dengan ikon editor. | headless · ACP | DAUN | 03_jalur |
| 4 | 26-38 | Tapi hati-hati, ada yang tetap dilarang. Pakai token login Antigravity langsung di aplikasi lain, seperti plugin login di OpenClaw atau OpenCode. Jadiin Antigravity proxy model buat agent luar. Dan patungan atau jual satu plan. | Tiga baris ✗ merah. | DILARANG | SAGA | 04_dilarang |
| 5 | 38-48 | Sama juga buat tools pihak ketiga lainnya, seperti 9router. Kalau dia pakai login Antigravity di luar aplikasi resminya, masuknya ke larangan yang sama. | Kartu teks "9router" + "tools pihak ketiga lain", gembok di login. Caption kecil: "contoh kategori, bukan daftar resmi Google". | contoh, bukan daftar resmi | KUNYIT 1x | 05_router |
| 6 | 48-58 | Kalau melanggar, yang disuspend cuma akses Antigravity. Ada jalur banding. Akun Google kamu nggak ikut kena. | Screenshot FAQ, kalimat "no impact on your broader Google account" disorot. | RESMI · FAQ Google | DAUN | 06_sanksi |
| 7 | 58-64 | Satu lagi: Google bilang 2 Desember adalah langkah pertama biar plan Gemini bisa dipakai di tool lain. Isinya belum diumumkan. | Kartu "2 DES" + badge "BELUM PASTI". | belum diumumkan | JINGGA | 07_dua_des |
| 8a | 64-68 | Singkatnya: panggil Antigravity asli, boleh. Pinjam login atau patungan, jangan. | Dua kartu boleh/jangan, besar. | boleh · jangan | DAUN / SAGA | 08_ringkas |
| 8b | 68-72 | Sumber: FAQ dan terms Antigravity, dicek 2 Des 2026. Aturan bisa berubah lagi. | Layar kedua, badge sumber + tanggal cek. | dicek 2 Des 2026 | ABU | 09_sumber |

Kata ±170. Suara Ahmad biasanya molor ±15%.

## Catatan akurasi
- Beat 3: ACP, Zed, JetBrains: FAQ menyebut ACP sebagai contoh antarmuka yang didukung. Nama Zed/JetBrains datang dari infografik dan berita, bukan dari FAQ.
- Beat 5: 9router disebut sebagai contoh tools pihak ketiga (arahan Faisal 2 Des), bukan "dibanned by name". Google tidak menyebut namanya; dasarnya larangan "kredensial dipakai di software pihak ketiga". Jaga kata "seperti" dan "kalau dia pakai login Antigravity".
- Hapus kalimat "kemarin disuspend" kalau mau 100% aman: dasarnya FAQ lama dan laporan pengguna, bukan angka resmi.
