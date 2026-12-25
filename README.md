# Etika Digital — Blog Statis Artikel Jurnal

Blog satu halaman (single page) yang menampilkan artikel jurnal **"Tanggung Jawab Etis Profesional TI dan Platform Digital dalam Menekan Konten Ilegal: Sintesis Kajian Pornografi, Kesusilaan, dan Promosi Judi Online"** karya Rizal Syarifudin. Dibangun sebagai prototipe **static site** dengan **Svelte 5 + Vite**, tanpa backend, tanpa router, dan tanpa permintaan ke CDN.

## Fitur

- **Satu artikel, satu halaman** — seluruh isi artikel dari sampul, abstrak, isi lengkap, tabel, sampai daftar pustaka.
- **Hero editorial** dengan ilustrasi sistem moderasi konten yang dibuat murni dari HTML/CSS/SVG (tanpa file gambar eksternal).
- **Angka kunci** (3,2 juta warga, ~80%, Rp100.000,00/hari, 5.000 rekening) sebagai kartu ringkasan.
- **Abstrak dua bahasa** (Indonesia/Inggris) dengan tab yang dapat diakses lewat papan ketik (`←`/`→`, `Home`/`End`).
- **Daftar isi interaktif** — sidebar lengket di desktop (≥1120px) dan panel geser (*bottom sheet*) di layar kecil; bagian aktif disorot otomatis mengikuti posisi baca, lengkap dengan persentase progres.
- **Progres baca** berupa bilah di tepi atas dan persentase di daftar isi, serta tombol kembali ke atas.
- **Tabel responsif** — dapat digeser horizontal di layar sempit dengan petunjuk dan dukungan papan ketik.
- **Daftar pustaka interaktif** — tautan DOI/URL otomatis, tombol "Salin semua", dan kartu sitasi dengan tombol "Salin sitasi".
- **Tema terang & gelap** — mengikuti preferensi sistem saat pertama dibuka, dapat diganti manual, tersimpan di `localStorage`, tanpa kedipan saat dimuat.
- **Salin tautan & bagikan** — memakai Clipboard API dengan fallback untuk konteks non-HTTPS; berbagi memakai Web Share API bila tersedia.
- **Aksesibilitas** — skip link, landmark semantik, fokus terlihat, `aria-*` pada tab/panel/dialog, target sentuh ≥44px di layar sentuh, dan dukungan `prefers-reduced-motion`.
- **Font self-hosted** — Newsreader (judul & isi) dan Plus Jakarta Sans (antarmuka) disalin dari paket Fontsource; tidak ada permintaan ke Google Fonts.
- **Responsif** dari 360px hingga layar lebar; `base: './'` sehingga hasil build dapat diletakkan di root domain maupun subfolder.

## Menjalankan

Butuh **Node.js 20.19+** (disarankan 22 atau 24) dan npm.

```bash
npm install        # pasang dependensi
npm run dev        # server pengembangan (http://localhost:5173)
npm run build      # build produksi ke folder dist/
npm run preview    # pratinjau hasil build (http://localhost:4173)
```

> Hasil `dist/index.html` tidak bisa dibuka langsung dengan klik ganda (`file://`) karena browser memblokir modul ES dari protokol file. Gunakan `npm run preview` atau server statis lain.

## Memperbarui konten dari dokumen Word

`src/lib/content.json` dihasilkan otomatis dari artikel `.docx` oleh `scripts/extract_content.py`. Skrip memetakan gaya (style) Word ke komponen web: `Judul Artikel`, `Judul Inggris`, `Penulis Artikel`, `Afiliasi`, `Email Artikel`, `Judul Abstrak`, `Isi Abstrak`, `Kata Kunci`, `Heading 1–3`, `Isi Artikel`, `Item Daftar`, `Judul Tabel`, dan `Referensi`.

```bash
pip install python-docx
python scripts/extract_content.py "..\Artikel Jurnal - Tanggung Jawab Etis Profesional TI dan Platform Digital dalam Menekan Konten Ilegal.docx"
```

Jika argumen path tidak diberikan, skrip mencari `Artikel Jurnal*.docx` di folder induk proyek. Yang dihasilkan: paragraf (dengan markup `<em>`/`<strong>`), daftar bernomor, tabel, daftar isi, referensi, abstrak dua bahasa, metadata (judul, penulis, afiliasi, email, kata kunci, estimasi waktu baca 200 kata/menit), kartu angka kunci, dan teks sitasi.

Hal yang tidak terbaca otomatis dari dokumen (tanggal, tahun, nama blog, tiga kartu angka kunci, teks sitasi) berada sebagai konstanta di bagian atas `scripts/extract_content.py` — sesuaikan di sana bila artikel berubah. Setelah menjalankan skrip, jalankan ulang `npm run build`.

Beberapa teks identitas juga tertulis langsung di `index.html` (judul tab, meta deskripsi, Open Graph, `article:published_time`, `theme-color`). Perbarui bersamaan bila penulis/tanggal berubah.

## Struktur proyek

```
blog-etika-digital/
├─ index.html                  # kerangka HTML, meta SEO/OG, skrip anti-FOUC tema
├─ vite.config.js              # base './', output dist/
├─ public/favicon.svg          # favicon perisai + centang
├─ scripts/extract_content.py  # generator src/lib/content.json dari docx
└─ src/
   ├─ main.js                  # mount App
   ├─ app.css                  # token warna (terang/gelap), @font-face, reset, sistem tombol .btn, tipografi artikel
   ├─ App.svelte               # rakitan halaman: state tema, progres baca, bagian aktif, sheet daftar isi
   ├─ assets/fonts/            # 3 berkas woff2 (Newsreader normal/italic, Plus Jakarta Sans)
   └─ lib/
      ├─ content.json          # SELURUH konten artikel (hasil ekstraksi docx)
      ├─ site.js               # identitas blog & menu navigasi
      ├─ clipboard.js          # salin tautan, bagikan
      ├─ toast.svelte.js       # state notifikasi toast
      └─ components/
         ├─ Header.svelte      # header tetap, navigasi, toggle tema, menu seluler
         ├─ Hero.svelte        # judul, byline, aksi, ilustrasi CSS/SVG
         ├─ KeyStats.svelte    # tiga kartu angka kunci
         ├─ AbstractPanel.svelte # tab abstrak ID/EN + kata kunci
         ├─ TocPanel.svelte / TocList.svelte # daftar isi & progres (sidebar + sheet)
         ├─ ArticleBody.svelte # render blok artikel (judul, paragraf, daftar, tabel)
         ├─ References.svelte  # daftar pustaka + linkify + salin semua
         ├─ CitationCard.svelte# sitasi + hubungi penulis
         ├─ Footer.svelte      # footer gelap
         └─ Icon.svelte        # ikon SVG inline
```

## Kustomisasi tampilan

Semua warna dan ukuran utama adalah variabel CSS di `src/app.css`:

| Token | Terang | Gelap | Kegunaan |
| --- | --- | --- | --- |
| `--bg` / `--surface` | `#f7f3ec` / `#fffdf9` | `#0c1513` / `#13201c` | latar halaman & kartu |
| `--ink` / `--ink-2` / `--ink-3` | `#13221d` / `#33443e` / `#5f6f69` | `#eef4f0` / `#c6d2cc` / `#93a49d` | teks utama, isi, sekunder |
| `--brand` / `--brand-deep` | `#0d5b4a` / `#083f33` | `#7bd4b9` / `#a5ead4` | warna merek, tautan, aksen judul |
| `--accent` / `--accent-soft` | `#c2771c` / `#f6e5c9` | `#e4a34c` / `#3a2a14` | aksen hangat, sorotan |
| `--btn-bg` / `--btn-bg-hover` / `--btn-fg` | `#0d5b4a` / `#094537` / `#ffffff` | `#74d1b5` / `#93dfc8` / `#052019` | tombol utama & elemen terpilih |
| `--line` / `--line-2` | `#e2d9ca` / `#cfc4b1` | `#24352f` / `#33483f` | garis pemisah & tepi |
| `--radius-*`, `--shadow-*`, `--focus` | — | — | sudut, bayangan, cincin fokus |

Tema terang didefinisikan di `:root`, tema gelap di `[data-theme='dark']`; atribut `data-theme` pada `<html>` diatur oleh skrip kecil di `index.html` lalu diperbarui dari `App.svelte`.

**Sistem tombol** memakai satu kelas dasar `.btn` dengan varian `.btn--primary`, `.btn--outline`, `.btn--soft`, `.btn--ghost`; ukuran `.btn--sm`, `.btn--lg`, `.btn--icon` (dan `.btn--icon.btn--sm`). Semua tombol di halaman (header, hero, salin/bagikan, abstrak, daftar pustaka, sitasi, sheet, footer) memakai kelas yang sama sehingga warna, radius pill, dan cincin fokus selalu konsisten.

Komponen memakai CSS terlingkup (*scoped*) masing-masing; warna di dalamnya merujuk token di atas, kecuali ilustrasi hero dan footer yang sengaja memakai palet gelap tetap agar tampil sama di kedua tema.

## Deployment sebagai situs statis

`npm run build` menghasilkan folder `dist/` yang berisi `index.html`, `favicon.svg`, dan `assets/` (JS, CSS, font). Karena `base: './'`, folder tersebut dapat diunggah apa adanya ke hosting statis mana pun, baik di root domain maupun subfolder (misalnya `username.github.io/blog-etika-digital/`):

- **Netlify / Cloudflare Pages** — build command `npm run build`, publish directory `dist`.
- **Vercel** — framework preset "Vite", output `dist`.
- **GitHub Pages** — unggah isi `dist/` ke branch `gh-pages` atau folder dokumentasi; tidak perlu konfigurasi base tambahan.
- **Server lain** — unggah isi `dist/` ke folder web (Nginx, Apache, hosting kampus, dsb.).

Tidak memerlukan aturan *rewrite* SPA karena hanya ada satu halaman dan navigasi memakai *hash* (`#bagian-3-1`, dan seterusnya).

## Catatan

- Seluruh isi artikel, angka, abstrak, tabel, dan 17 entri daftar pustaka berasal dari artikel final; tidak ada konten yang dikarang untuk blog.
- Waktu baca dihitung otomatis dari jumlah kata isi (tanpa abstrak dan daftar pustaka) dengan asumsi 200 kata/menit.
- Fitur berbagi memakai `navigator.share` bila tersedia (mis. browser seluler); jika tidak, tautan disalin ke papan klip. Pada koneksi non-HTTPS (mis. `http://192.168.x.x`), penyalinan memakai fallback `execCommand('copy')`.
- Font: [Newsreader](https://fonts.google.com/specimen/Newsreader) dan [Plus Jakarta Sans](https://fonts.google.com/specimen/Plus+Jakarta+Sans), keduanya berlisensi SIL Open Font License, disertakan lewat paket `@fontsource-variable`.
#   b l o g - e t i k a - p r o f e s i  
 