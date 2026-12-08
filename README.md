# Web Semantik Wisata Sulawesi Utara

Aplikasi web semantik untuk domain Wisata Sulawesi Utara pada mata kuliah Semantic Web, S1 Teknik Informatika, Universitas Sam Ratulangi.

## Teknologi dan alur

`OWL (RDF/XML) → RDFLib → OWL-RL reasoning → SPARQL → Flask → HTML/JSON/JSON-LD`

Graf asli dimuat dari `data/Ontologi_Pariwisata_Sulawesi_Utara.owl`. Graf hasil reasoning dibuat satu kali saat aplikasi dimulai dan digunakan kembali oleh route (cache dalam memori selama proses aplikasi berjalan).

## Fitur dan route

| Route | Kegunaan |
|---|---|
| `/` | Beranda; dropdown wilayah dan aktivitas berasal dari graf terinferensi |
| `/hasil/semua` | K1: semua destinasi di Sulawesi Utara |
| `/hasil/destinasi?wilayah=KotaTomohon` | K2: destinasi berdasarkan wilayah |
| `/hasil/aktivitas?aktivitas=Snorkeling` | K5: destinasi berdasarkan aktivitas |
| `/hasil/daya-tarik?wilayah=KotaTomohon` | K9: daya tarik berdasarkan wilayah |
| `/hasil/pengelola` | K4: pengelola destinasi |
| `/hasil/bahari` | K6: destinasi bahari dengan akses kapal/perahu |
| `/hasil/wilayah-utara` | K7: destinasi dengan latitude > 1.5 dan status Beroperasi |
| `/hasil/hierarki` | K8: kecamatan dan provinsi, hasil reasoning |
| `/bandingkan/K1` | Perbandingan hasil tanpa dan dengan reasoning (tersedia K1–K10) |
| `/statistik` | K3: COUNT dan GROUP BY destinasi per kabupaten/kota |
| `/kualitas` | D1 dan D2: pemeriksaan kualitas data |
| `/hasil/rekomendasi?aktivitas=Snorkeling` | K11: rekomendasi dengan nested `FILTER NOT EXISTS` pada graf terinferensi |
| `/detail/Bunaken` | Detail entitas beserta tautan `rdfs:seeAlso` / `owl:sameAs` jika tersedia |
| `/api/K1` | API JSON untuk hasil kueri |

Setiap halaman hasil menampilkan teks SPARQL yang dijalankan. Halaman hasil juga menyertakan JSON-LD `schema.org` bertipe `ItemList` atau `TouristAttraction`.

## Contoh API JSON

Request:

```http
GET /api/K1
```

Request berparameter:

```http
GET /api/K2?wilayah=KotaTomohon
GET /api/K5?aktivitas=Snorkeling
GET /api/K9?wilayah=KotaTomohon
```

Untuk membandingkan hasil graf asli dan graf terinferensi melalui API, gunakan parameter `reasoning`:

```http
GET /api/K2?wilayah=KotaTomohon&reasoning=0
GET /api/K2?wilayah=KotaTomohon&reasoning=1
```

Contoh bentuk respons:

```json
{
  "kueri": "K2",
  "parameter": {"wilayah": "KotaTomohon"},
  "reasoning": true,
  "jumlah": 2,
  "hasil": [
    {"namaWilayah": "Kota Tomohon", "destinasi": "GunungMahawu", "namaDestinasi": "Gunung Mahawu"}
  ]
}
```

Angka dan baris contoh di atas hanya ilustrasi format respons; hasil aktual mengikuti file OWL yang sedang dipakai.

## Fitur tambahan

1. **Rekomendasi nested `FILTER NOT EXISTS`**: K11 berjalan pada graf terinferensi. Pengguna memilih aktivitas; query mengambil destinasi yang menawarkan aktivitas tersebut dan memastikan tidak ada relasi aktivitas lain yang tidak memiliki `namaAktivitas` tercatat. Pola bersarang dipakai untuk menyatakan kondisi universal: tidak ditemukan aktivitas yang datanya belum memiliki nama.
2. **JSON-LD schema.org**: halaman hasil menyematkan `<script type="application/ld+json">`. Halaman daftar memakai `ItemList` berisi `TouristAttraction`; halaman detail memakai `TouristAttraction`. Uji URL halaman di [validator.schema.org](https://validator.schema.org/).
3. **Linked Data**: halaman detail menampilkan objek `rdfs:seeAlso` dan `owl:sameAs` dari graf. Pada ontologi saat ini, sebagian entitas memiliki `rdfs:seeAlso` ke Wikipedia/DBpedia; `owl:sameAs` belum ditambahkan. `rdfs:seeAlso` diperlakukan sebagai tautan informasi terkait, bukan bukti identitas yang sama.
4. **API JSON**: `/api/<ID_KUERI>` mengembalikan parameter, status reasoning, jumlah hasil, dan baris hasil sebagai JSON.

## Query SPARQL

Seluruh query berada di `app.py` pada dictionary `DAFTAR_KUERI`: K1–K10 sesuai dokumen acuan kelompok tanggal 8 Desember 2026, D1–D2 untuk kualitas data, dan K11 untuk fitur rekomendasi. K2, K5, K9, dan K11 memakai variabel parameter yang diikat melalui `prepareQuery` dan `initBindings`; input URL divalidasi menggunakan daftar individu yang ada di ontologi, bukan digabungkan ke teks query.

## Menjalankan aplikasi

1. Pastikan Python 3.10+ tersedia.
2. Buat dan aktifkan virtual environment (disarankan).
3. Instal dependensi:

   ```bash
   pip install -r requirements.txt
   ```

4. Jalankan:

   ```bash
   python app.py
   ```

5. Buka `http://127.0.0.1:5000`.
6. (Opsional) Jalankan pengujian seluruh kueri dan buat ulang tabel hasil: `python run_queries.py`.

Untuk menjalankan dari awal di komputer anggota lain, gunakan file `requirements.txt` dan pastikan file OWL berada di folder `data/`.

## Pemeriksaan JSON-LD

1. Jalankan aplikasi.
2. Buka halaman hasil, misalnya `/hasil/semua`, atau halaman detail `/detail/Bunaken`.
3. Salin URL halaman yang sedang berjalan.
4. Masukkan URL tersebut ke [validator.schema.org](https://validator.schema.org/).
5. Pastikan validator membaca `ItemList` atau `TouristAttraction` tanpa error. Validasi harus dilakukan setelah aplikasi dijalankan pada alamat yang dapat diakses validator; halaman localhost mungkin tidak dapat diakses dari layanan validator eksternal.

## Ontologi dan catatan kualitas data

- Namespace: `http://www.semanticweb.org/unsrat/tourism-north-sulawesi#`.
- File OWL yang digunakan: `data/Ontologi_Pariwisata_Sulawesi_Utara.owl`.
- D1 mendeteksi kecamatan tanpa destinasi; pada versi acuan, masalah Kecamatan Bunaken sudah diperbaiki dengan penambahan Pantai Molas sehingga hasil D1 sesudah perbaikan kosong.
- D2 menampilkan entitas dengan komentar bertanda `SIMULASI`. Ontologi memuat 10 pengelola simulasi dan 6 fasilitas simulasi (16 entitas). Data ini belum diganti karena sumber resmi belum ditemukan; jangan sajikan sebagai fakta terverifikasi.
- Tautan `rdfs:seeAlso` sudah tersedia pada sebagian entitas. Entitas tanpa tautan akan menampilkan keterangan bahwa tautan Linked Data belum tersedia.

## Sumber dan pengakuan

- Starter project dosen: Dirko G. S. Ruindungan, [starter_project_semanticweb_ontology](https://github.com/dirkor/starter_project_semanticweb_ontology).
- Ontologi wisata merupakan ontologi kelompok yang dikelola melalui Protégé.
- Penggunaan alat bantu AI untuk membantu revisi kode perlu dinyatakan pada laporan sesuai kebijakan mata kuliah.
