# Aplikasi Web Semantik Pariwisata Sulawesi Utara

Proyek Akhir **Semantic Web – Kelas A**, Program Studi Teknik Informatika, Jurusan Teknik Elektro, Fakultas Teknik, Universitas Sam Ratulangi, Manado (2026). Dikerjakan oleh **Kelompok 2**.

## Daftar Isi

1. [Domain Aplikasi](#1-domain-aplikasi)
2. [Anggota dan Peran](#2-anggota-dan-peran)
3. [Teknologi dan Alur](#3-teknologi-dan-alur)
4. [Cara Menjalankan Aplikasi](#4-cara-menjalankan-aplikasi)
5. [Daftar Fitur dan Route](#5-daftar-fitur-dan-route)
6. [Ontologi dan Diagram Kelas](#6-ontologi-dan-diagram-kelas)
7. [Pertanyaan Kompetensi dan Bukti Run SPARQL](#7-pertanyaan-kompetensi-dan-bukti-run-sparql)
8. [Screenshot Fitur Aplikasi](#8-screenshot-fitur-aplikasi)
9. [Pemeriksaan Kualitas Data](#9-pemeriksaan-kualitas-data)
10. [Contoh API JSON](#10-contoh-api-json)
11. [Video Demo](#11-video-demo)
12. [Sumber dan Pengakuan](#12-sumber-dan-pengakuan)

---

## 1. Domain Aplikasi

Domain aplikasi adalah **pariwisata Sulawesi Utara**. Ontologi mencatat **11 destinasi** di lima kabupaten/kota (Manado, Bitung, Tomohon, Minahasa, Minahasa Utara), **6 kecamatan**, serta daya tarik, aktivitas, kategori, akses transportasi, fasilitas, dan pengelola tiap destinasi.

Data dicatat pada wilayah terkecil (kecamatan), sedangkan pengguna bertanya per kabupaten/kota atau provinsi. Karena itu aksioma ontologi dirancang agar _reasoner_ menyimpulkan hubungan antarwilayah tanpa menulisnya satu per satu.

- **Namespace:** `http://www.semanticweb.org/unsrat/tourism-north-sulawesi#`
- **Berkas ontologi:** `data/Ontologi_Pariwisata_Sulawesi_Utara.owl`

## 2. Anggota dan Peran

| No  | Anggota                        | NIM          | Peran                               | Luaran                                                            |
| --- | ------------------------------ | ------------ | ----------------------------------- | ----------------------------------------------------------------- |
| 1   | Nurhidayah Ramadhani           | 240211060076 | Ketua/integrator dan pengembang web | Repositori, README, video demo; `app.py`, `templates/`, `static/` |
| 2   | Imanuel Tomi Josua Patandean   | 240211060004 | Ontology engineer                   | File `.owl`, diagram kelas                                        |
| 3   | Glory Juliana Romauli Manurung | 240211060037 | SPARQL dan data                     | Daftar pertanyaan dan kueri, hasil uji, pemeriksaan kualitas data |
| 4   | Gloria Missionary Tumundo      | 240211060068 | Dokumentasi dan QA                  | Laporan, daftar uji, screenshot                                   |

Semua anggota menyelesaikan tugas sesuai perannya, kemudian hasil kerja digabungkan ke GitHub oleh Ketua/Integrator.

## 3. Teknologi dan Alur

```
OWL (RDF/XML) → RDFLib → OWL-RL reasoning → SPARQL → Flask → HTML/JSON/JSON-LD
```

Graf asli dimuat dari `data/Ontologi_Pariwisata_Sulawesi_Utara.owl`. Graf hasil reasoning (`G_INF`) dibuat **satu kali saat aplikasi dimulai** dan digunakan kembali oleh seluruh route (cache dalam memori selama proses aplikasi berjalan).

## 4. Cara Menjalankan Aplikasi

1. Pastikan **Python 3.10+** tersedia.
2. Buat dan aktifkan virtual environment (disarankan).
3. Instal dependensi:

   ```bash
   pip install -r requirements.txt
   ```

4. Pastikan file OWL berada di folder `data/`.
5. Jalankan aplikasi:

   ```bash
   python app.py
   ```

6. Buka `http://127.0.0.1:5000` di browser.
7. _(Opsional)_ Jalankan pengujian seluruh kueri dan buat ulang tabel hasil:

   ```bash
   python run_queries.py
   ```

Seluruh kueri SPARQL berada di `app.py` pada dictionary `DAFTAR_KUERI`: K1–K10 sesuai dokumen acuan kelompok, D1–D2 untuk kualitas data, dan K11 untuk fitur rekomendasi. K2, K5, K9, dan K11 memakai variabel parameter yang diikat melalui `prepareQuery` dan `initBindings`; input URL divalidasi menggunakan daftar individu yang ada di ontologi, bukan digabungkan ke teks kueri.

## 5. Daftar Fitur dan Route

| Route                                     | Kegunaan                                                               | Kueri         | Status                   |
| ----------------------------------------- | ---------------------------------------------------------------------- | ------------- | ------------------------ |
| `/`                                       | Beranda; dropdown wilayah dan aktivitas berasal dari graf terinferensi | –             | Dari starter             |
| `/hasil/semua`                            | Semua destinasi di Sulawesi Utara                                      | K1            | Dari starter             |
| `/hasil/destinasi?wilayah=KotaTomohon`    | Destinasi berdasarkan wilayah                                          | K2            | Dari starter             |
| `/hasil/aktivitas?aktivitas=Snorkeling`   | Destinasi berdasarkan aktivitas                                        | K5            | Dari starter             |
| `/hasil/daya-tarik?wilayah=KotaTomohon`   | Daya tarik berdasarkan wilayah                                         | K9            | Dari starter             |
| `/hasil/pengelola`                        | Pengelola destinasi                                                    | K4            | Dari starter             |
| `/hasil/bahari`                           | Destinasi bahari dengan akses kapal/perahu                             | K6            | Dari starter             |
| `/hasil/wilayah-utara`                    | Destinasi dengan latitude > 1,5 dan status Beroperasi                  | K7            | Dari starter             |
| `/hasil/hierarki`                         | Kecamatan dan provinsi (hasil reasoning)                               | K8            | Dari starter             |
| `/bandingkan/<qid>`                       | Perbandingan hasil **tanpa dan dengan reasoning** (K1–K10)             | K1–K10        | Dari starter             |
| `/statistik`                              | Statistik jumlah destinasi per kabupaten/kota (`COUNT`, `GROUP BY`)    | K3            | **Baru**                 |
| `/kualitas`                               | Pemeriksaan kualitas data (kecamatan kosong dan data simulasi)         | D1, D2        | **Baru**                 |
| `/hasil/rekomendasi?aktivitas=Snorkeling` | Rekomendasi destinasi dengan `FILTER NOT EXISTS` bersarang             | K11           | **Baru** (fitur pilihan) |
| `/detail/<entity_id>`                     | Detail entitas beserta tautan Linked Data dan JSON-LD                  | –             | **Baru** (fitur pilihan) |
| `/api/<qid>`                              | API JSON hasil kueri (mendukung `?reasoning=1/0`)                      | K1–K11, D1–D2 | **Baru** (fitur pilihan) |

Setiap halaman hasil menampilkan teks SPARQL yang dijalankan.

### Pemenuhan syarat aplikasi

| Syarat                                               | Status                                     |
| ---------------------------------------------------- | ------------------------------------------ |
| Dropdown diisi dari graf hasil reasoning             | Ya (`G_INF` via `pilihan_kelas`)           |
| Setiap halaman hasil menampilkan kueri SPARQL        | Ya                                         |
| Halaman perbandingan tanpa dan dengan reasoning      | Ya (`/bandingkan/<qid>`)                   |
| Kueri berparameter (`prepareQuery` + `initBindings`) | Ya (K2, K5, K9, K11)                       |
| Graf hasil reasoning di-cache (opsional)             | Ya (`G_INF` di-expand sekali saat startup) |

### Fitur pengembangan pilihan

1. **Rekomendasi nested `FILTER NOT EXISTS` (K11)** – berjalan pada graf terinferensi. Pengguna memilih aktivitas; kueri mengambil destinasi yang menawarkan aktivitas tersebut dan memastikan tidak ada aktivitas yang datanya belum memiliki `namaAktivitas`.
2. **JSON-LD schema.org** – halaman daftar memakai `ItemList` berisi `TouristAttraction`; halaman detail memakai `TouristAttraction`, disematkan lewat `<script type="application/ld+json">`.
3. **Linked Data** – halaman detail menampilkan `rdfs:seeAlso` ke DBpedia dan Wikipedia (13 entitas). `owl:sameAs` belum ditambahkan; `rdfs:seeAlso` diperlakukan sebagai tautan informasi terkait, bukan bukti identitas yang sama.
4. **API JSON** – `/api/<ID_KUERI>` mengembalikan parameter, status reasoning, jumlah hasil, dan baris hasil.

**Memeriksa JSON-LD:** jalankan aplikasi, salin URL halaman hasil (mis. `/hasil/semua`) atau detail (mis. `/detail/Bunaken`), lalu masukkan ke [validator.schema.org](https://validator.schema.org/). Halaman `localhost` mungkin tidak dapat diakses layanan validator eksternal.

## 6. Ontologi dan Diagram Kelas

| Syarat tugas                                                                    | Capaian                                                                                                                                                         |
| ------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Minimal 8 kelas, hierarki 2 tingkat                                             | 16 kelas, hierarki 3 tingkat (DestinasiWisata, DestinasiAlam, DanauWisata/GunungWisata)                                                                         |
| Minimal 6 object property dan 3 datatype property, semua berdomain dan berrange | 14 object property dan 19 datatype property, semuanya berdomain dan berrange                                                                                    |
| Minimal 3 aksioma penghasil inferensi                                           | `subClassOf`, `TransitiveProperty`, `inverseOf`, ditambah `subPropertyOf` dan `propertyChainAxiom`                                                              |
| Minimal 30 individu bernilai datatype                                           | 76 individu (11 destinasi, 15 daya tarik, 10 aktivitas, 8 kategori, 6 fasilitas, 3 akses transportasi, 11 pengelola, 6 kecamatan, 5 kabupaten/kota, 1 provinsi) |

`DestinasiWisata` menjadi pusat relasi ke enam kelas pendukung, sedangkan `Provinsi`, `KabupatenKota`, dan `Kecamatan` membentuk hierarki wilayah yang dihubungkan oleh `bagianDari`. Properti `beradaDiWilayah` dipakai untuk destinasi dan `berlokasiDi` untuk daya tarik, sengaja dipisah agar daya tarik tidak terbaca sebagai destinasi.

![Diagram kelas ontologi pariwisata Sulawesi Utara](docs/screenshots/diagram-kelas.png)

_Gambar 1. Diagram kelas ontologi pariwisata Sulawesi Utara._

### Aksioma dan inferensinya

| Aksioma                  | Penerapan                                                                                                                                                                                       | Inferensi                                                                                     |
| ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `rdfs:subClassOf`        | DanauWisata dan GunungWisata di bawah DestinasiAlam; DestinasiAlam, DestinasiBudaya, DestinasiBuatan di bawah DestinasiWisata; Provinsi, KabupatenKota, Kecamatan di bawah WilayahAdministratif | Individu subkelas otomatis bertipe kelas induknya                                             |
| `owl:TransitiveProperty` | `bagianDari`                                                                                                                                                                                    | Kecamatan bagian dari kota dan kota bagian dari provinsi, maka kecamatan bagian dari provinsi |
| `rdfs:subPropertyOf`     | `bagianDariProvinsi` di bawah `bagianDari`                                                                                                                                                      | Relasi kota ke provinsi ikut terbaca sebagai `bagianDari` sehingga masuk rantai transitif     |
| `owl:propertyChainAxiom` | `beradaDiWilayah ∘ bagianDari → beradaDiWilayah`                                                                                                                                                | Destinasi di suatu kecamatan otomatis berada di kota/kabupaten dan provinsinya                |
| `owl:inverseOf`          | `dikelolaOleh` ↔ `mengelolaDestinasi`; `menawarkanAktivitas` ↔ `dilakukanDi`; `memilikiAksesTransportasi` ↔ `menujuDestinasi`; `memilikiDayaTarik` ↔ `menjadiDayaTarikDestinasi`                | Data satu arah dapat ditelusuri dua arah. K4 dan K5 hanya terisi setelah reasoning            |
| `owl:disjointWith`       | DestinasiAlam/Budaya/Buatan saling lepas; KabupatenKota/Kecamatan/Provinsi saling lepas                                                                                                         | Tidak menambah fakta; membantu mendeteksi data tidak konsisten                                |

**Contoh inferensi: Danau Linow**

| Fakta eksplisit (ditulis kelompok)                   | Fakta hasil reasoning                                                        |
| ---------------------------------------------------- | ---------------------------------------------------------------------------- |
| `DanauLinow beradaDiWilayah KecamatanTomohonSelatan` | `DanauLinow beradaDiWilayah KotaTomohon` (rantai properti)                   |
| `KecamatanTomohonSelatan bagianDari KotaTomohon`     | `DanauLinow beradaDiWilayah SulawesiUtara` (rantai properti dan subproperti) |
| `KotaTomohon bagianDariProvinsi SulawesiUtara`       | `DanauLinow` bertipe `DestinasiAlam` dan `DestinasiWisata` (subClassOf)      |

Tidak ada destinasi yang ditulis langsung berada di Sulawesi Utara, dan Danau Linow serta Gunung Mahawu hanya ditulis berada di kecamatan. Karena itu K1 dan K2 kosong tanpa reasoning.

## 7. Pertanyaan Kompetensi dan Bukti Run SPARQL

Setiap kueri dijalankan di tab **SPARQL Query (Snap SPARQL Query)** Protégé, pertama **tanpa reasoner** (_No Reasoner set_), lalu **dengan reasoner HermiT 1.4.3.456** (_Reasoner active_).

| Kode | Pertanyaan kompetensi                                                                | Fitur SPARQL         | Tanpa | Dengan | Aksioma penyebab                                    |
| ---- | ------------------------------------------------------------------------------------ | -------------------- | ----- | ------ | --------------------------------------------------- |
| K1   | Destinasi apa saja di Provinsi Sulawesi Utara?                                       | Dasar                | 0     | 11     | subClassOf, rantai properti, transitif, subproperti |
| K2   | Destinasi apa saja di Kota Tomohon?                                                  | Dasar                | 0     | 2      | rantai properti, transitif                          |
| K3   | Berapa destinasi di tiap kabupaten/kota?                                             | COUNT, GROUP BY      | 4     | 5      | rantai properti, transitif                          |
| K4   | Siapa pengelola tiap destinasi dan apa jenisnya?                                     | Dasar                | 0     | 11     | inverseOf                                           |
| K5   | Destinasi mana yang menawarkan snorkeling?                                           | Dasar                | 0     | 3      | inverseOf                                           |
| K6   | Destinasi bahari mana yang dicapai dengan kapal/perahu wisata, dan apa aktivitasnya? | FILTER, GROUP_CONCAT | 3     | 3      | tidak berubah (data eksplisit)                      |
| K7   | Destinasi mana di utara (lintang > 1,5) yang beroperasi?                             | FILTER               | 5     | 5      | tidak berubah (data eksplisit)                      |
| K8   | Kecamatan mana berada di provinsi mana?                                              | Dasar                | 0     | 6      | transitif, subproperti                              |
| K9   | Daya tarik apa saja di destinasi Kota Tomohon?                                       | Dasar                | 0     | 2      | rantai properti, transitif                          |
| K10  | Sama dengan K8, ditulis dengan property path                                         | Property path        | 6\*   | 6\*    | tidak berubah (path menelusuri rantai sendiri)      |

\* Dijalankan di luar Protégé (lihat catatan di bawah).

**Catatan hasil:**

- Tujuh kueri berubah hasilnya setelah reasoning (K1, K2, K3, K4, K5, K8, K9), sehingga syarat minimal dua kueri terpenuhi. Kueri dengan agregasi, FILTER, atau property path: K3, K6, K7, K10.
- K8 kosong tanpa reasoning karena data hanya mencatat kecamatan ke kota dan kota ke provinsi. K10 menelusuri rantai itu sendiri sehingga hasilnya 6 baris baik tanpa maupun dengan reasoning.
- Pada tab Snap SPARQL, **K10 (property path)** dan **D1 (`FILTER NOT EXISTS`)** menampilkan _Syntax error_, sehingga keduanya dijalankan di luar Protégé dengan skrip Python (RDFLib) di VS Code.

### 7.1 Bukti screenshot di Protégé – sebelum reasoning (_No Reasoner set_)

| K1                                                     | K2                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K1 sebelum](docs/screenshots/protege-sebelum/K1.png) | ![K2 sebelum](docs/screenshots/protege-sebelum/K2.png) |

| K3                                                     | K4                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K3 sebelum](docs/screenshots/protege-sebelum/K3.png) | ![K4 sebelum](docs/screenshots/protege-sebelum/K4.png) |

| K5                                                     | K6                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K5 sebelum](docs/screenshots/protege-sebelum/K5.png) | ![K6 sebelum](docs/screenshots/protege-sebelum/K6.png) |

| K7                                                     | K8                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K7 sebelum](docs/screenshots/protege-sebelum/K7.png) | ![K8 sebelum](docs/screenshots/protege-sebelum/K8.png) |

| K9                                                     | K10 (error di Protégé)                                   |
| ------------------------------------------------------ | -------------------------------------------------------- |
| ![K9 sebelum](docs/screenshots/protege-sebelum/K9.png) | ![K10 sebelum](docs/screenshots/protege-sebelum/K10.png) |

| D1                                                     | D2                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![D1 sebelum](docs/screenshots/protege-sebelum/D1.png) | ![D2 sebelum](docs/screenshots/protege-sebelum/D2.png) |

### 7.2 Bukti screenshot di Protégé – setelah reasoning (_Reasoner active_, HermiT)

| K1                                                     | K2                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K1 sesudah](docs/screenshots/protege-sesudah/K1.png) | ![K2 sesudah](docs/screenshots/protege-sesudah/K2.png) |

| K3                                                     | K4                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K3 sesudah](docs/screenshots/protege-sesudah/K3.png) | ![K4 sesudah](docs/screenshots/protege-sesudah/K4.png) |

| K5                                                     | K6                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K5 sesudah](docs/screenshots/protege-sesudah/K5.png) | ![K6 sesudah](docs/screenshots/protege-sesudah/K6.png) |

| K7                                                     | K8                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![K7 sesudah](docs/screenshots/protege-sesudah/K7.png) | ![K8 sesudah](docs/screenshots/protege-sesudah/K8.png) |

| K9                                                     | K10                                                      |
| ------------------------------------------------------ | -------------------------------------------------------- |
| ![K9 sesudah](docs/screenshots/protege-sesudah/K9.png) | ![K10 sesudah](docs/screenshots/protege-sesudah/K10.png) |

| D1                                                     | D2                                                     |
| ------------------------------------------------------ | ------------------------------------------------------ |
| ![D1 sesudah](docs/screenshots/protege-sesudah/D1.png) | ![D2 sesudah](docs/screenshots/protege-sesudah/D2.png) |

### 7.3 Perbandingan K3 tanpa dan dengan reasoning

| Tanpa reasoning (4 baris, Manado 1)                                    | Dengan reasoning (5 baris, Manado 3)                                     |
| ---------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| ![K3 tanpa reasoning](docs/screenshots/protege-K3-tanpa-reasoning.png) | ![K3 dengan reasoning](docs/screenshots/protege-K3-dengan-reasoning.png) |

### 7.4 K10 dan D1 di Protégé dan di luar Protégé (RDFLib)

Tab Snap SPARQL menolak K10 (property path) dan D1 (`FILTER NOT EXISTS`):

| K10 (property path)                                  | D1 (FILTER NOT EXISTS)                             |
| ---------------------------------------------------- | -------------------------------------------------- |
| ![K10 error](docs/screenshots/protege-K10-error.png) | ![D1 error](docs/screenshots/protege-D1-error.png) |

Bukti hasil K10 dan D1 yang dijalankan di luar Protégé:

**Sebelum perbaikan data D1**

| K10                                                                     | D1                                                                    |
| ----------------------------------------------------------------------- | --------------------------------------------------------------------- |
| ![K10 sebelum perbaikan](docs/screenshots/perbaikan-d1/K10-sebelum.png) | ![D1 sebelum perbaikan](docs/screenshots/perbaikan-d1/D1-sebelum.png) |

**Sesudah perbaikan data D1**

| K10                                                                     | D1                                                                    |
| ----------------------------------------------------------------------- | --------------------------------------------------------------------- |
| ![K10 sesudah perbaikan](docs/screenshots/perbaikan-d1/K10-sesudah.png) | ![D1 sesudah perbaikan](docs/screenshots/perbaikan-d1/D1-sesudah.png) |

## 8. Screenshot Fitur Aplikasi

**Halaman utama (`/`)** – dropdown diisi dari graf hasil reasoning.

![Halaman utama](docs/screenshots/aplikasi/01-beranda.png)

**Perbandingan tanpa dan dengan reasoning (`/bandingkan/K1`)** – K1: 0 baris tanpa reasoning, 11 baris dengan reasoning.

![Perbandingan tanpa dan dengan reasoning](docs/screenshots/aplikasi/02-bandingkan-K1.png)

**Statistik (`/statistik`)** – `COUNT` dan `GROUP BY` pada graf hasil reasoning.

![Statistik](docs/screenshots/aplikasi/03-statistik.png)

**Pemeriksaan kualitas data (`/kualitas`)** – D1 dan D2.

![Kualitas data](docs/screenshots/aplikasi/04-kualitas.png)

**Rekomendasi destinasi (`/hasil/rekomendasi`)** – K11 dengan `FILTER NOT EXISTS` bersarang.

![Rekomendasi](docs/screenshots/aplikasi/05-rekomendasi.png)

**Detail entitas dengan tautan Linked Data (`/detail/Bunaken`)**

![Detail entitas](docs/screenshots/aplikasi/06-detail-bunaken.png)

## 9. Pemeriksaan Kualitas Data

### D1 – Kecamatan tanpa destinasi

Kueri D1 mencari kecamatan yang tidak dirujuk destinasi mana pun lewat `beradaDiWilayah`. Sebelum perbaikan, D1 menghasilkan 1 baris: **Kecamatan Bunaken (71.71.01)**. Penyebabnya, Pulau Bunaken berada di Kecamatan Bunaken Kepulauan (71.71.10), sedangkan Kecamatan Bunaken adalah kecamatan daratan dengan pusat di Kelurahan Molas.

**Perbaikan:** kelompok menambahkan **Pantai Molas** (DestinasiAlam) di Kecamatan Bunaken, lengkap dengan dua daya tarik, pengelola, kategori, aktivitas, dan akses transportasi. Setelah perbaikan, D1 menghasilkan 0 baris. Hasil D1 sama sebelum dan sesudah reasoning karena kueri hanya memeriksa fakta eksplisit. Penambahan ini juga mengubah K3 (Kota Manado menjadi 3 destinasi) dan K7.

| D1 sebelum perbaikan                                                | D1 sesudah perbaikan                                                |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| ![D1 sebelum](docs/screenshots/perbaikan-d1/D1-laporan-sebelum.png) | ![D1 sesudah](docs/screenshots/perbaikan-d1/D1-laporan-sesudah.png) |

### D2 – Data simulasi

D2 menemukan **16 entitas** yang komentarnya bertanda `SIMULASI`: 10 pengelola (semua kecuali BKSDA Sulawesi Utara untuk Tangkoko) dan 6 fasilitas. Akibatnya 10 dari 11 baris hasil K4 berjenis "Belum diverifikasi (simulasi)". Selain itu, 9 dari 11 koordinat destinasi masih perkiraan.

> **Catatan:** data simulasi belum diganti dengan data resmi karena sumber resmi belum ditemukan, dan menjadi pekerjaan lanjutan. Jangan sajikan data ini sebagai fakta terverifikasi.

## 10. Contoh API JSON

```http
GET /api/K1
GET /api/K2?wilayah=KotaTomohon
GET /api/K5?aktivitas=Snorkeling
GET /api/K9?wilayah=KotaTomohon
```

Untuk membandingkan graf asli dan graf terinferensi, gunakan parameter `reasoning`:

```http
GET /api/K2?wilayah=KotaTomohon&reasoning=0
GET /api/K2?wilayah=KotaTomohon&reasoning=1
```

Contoh bentuk respons (angka dan baris hanya ilustrasi format; hasil aktual mengikuti file OWL yang dipakai):

```json
{
  "kueri": "K2",
  "parameter": { "wilayah": "KotaTomohon" },
  "reasoning": true,
  "jumlah": 2,
  "hasil": [
    {
      "namaWilayah": "Kota Tomohon",
      "destinasi": "GunungMahawu",
      "namaDestinasi": "Gunung Mahawu"
    }
  ]
}
```

## 11. Video Demo

> **Tautan video demo (maksimal 5 menit):** [ISI TAUTAN VIDEO DEMO DI SINI](https://drive.google.com/drive/folders/1nBj_1Ja4EST1WLHiAzp49wfj3asCtfBE?usp=sharing)

## 12. Sumber dan Pengakuan

- Starter project dosen: Dirko G. S. Ruindungan, [starter_project_semanticweb_ontology](https://github.com/dirkor/starter_project_semanticweb_ontology) (Flask, RDFLib, owlrl).
- Ontologi wisata merupakan ontologi kelompok yang dikelola melalui Protégé.
- Data ontologi: Wikipedia/BPS (kode wilayah), Kepmendagri 100.1.1-6117 Tahun 2022, Permendagri 58/2015, Perda Kota Manado No. 2 Tahun 2012, Mongabay (BKSDA Tangkoko), situs pemda masing-masing (`websiteResmi`), serta DBpedia dan Wikipedia (`rdfs:seeAlso`).
- Referensi: W3C OWL 2 Web Ontology Language Profiles (OWL 2 RL); RDFLib, _Querying with SPARQL_ (`prepareQuery`, `initBindings`); dokumentasi OWL-RL.
- **Penggunaan alat bantu AI:** kelompok menggunakan alat bantu AI secara terbatas sebagai pendukung, yaitu Claude (Anthropic), sementara seluruh ontologi, kueri, dan implementasi aplikasi tetap disusun serta diverifikasi oleh kelompok.
