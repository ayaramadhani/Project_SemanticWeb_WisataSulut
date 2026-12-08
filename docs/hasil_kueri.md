# Hasil Kueri: Sebelum dan Sesudah Reasoning
Sumber data: `C:\Users\nurhi\Downloads\Project_SemanticWeb_WisataSulut\data\Ontologi_Pariwisata_Sulawesi_Utara.owl` | dibuat otomatis oleh `run_queries.py`

## D1
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?kecamatan ?namaKecamatan ?kodeWilayah WHERE {
  ?kecamatan a :Kecamatan ; :namaWilayah ?namaKecamatan ; :kodeWilayah ?kodeWilayah .
  FILTER NOT EXISTS { ?destinasi :beradaDiWilayah ?kecamatan . }
} ORDER BY ?kodeWilayah
```

**Sebelum reasoning (tanpa parameter): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (tanpa parameter): 0 baris**

_(tidak ada baris)_

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## D2
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?entitas ?komentar WHERE {
  ?entitas rdfs:comment ?komentar .
  FILTER(CONTAINS(UCASE(STR(?komentar)), "SIMULASI"))
} ORDER BY ?entitas
```

**Sebelum reasoning (tanpa parameter): 16 baris**

| entitas | komentar |
|---|---|
| AreaParkir | DATA SIMULASI untuk demonstrasi. |
| Dermaga | DATA SIMULASI untuk demonstrasi. |
| PengelolaBukitKasihSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaBunakenSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaDanauLinowSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaDanauTondanoSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaGunungMahawuSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaLikupangSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaMonumenYesusMemberkatiSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaPantaiMolasSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaPulauBangkaSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaSelatLembehSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| Penginapan | DATA SIMULASI untuk demonstrasi. |
| PusatInformasi | DATA SIMULASI untuk demonstrasi. |
| Toilet | DATA SIMULASI untuk demonstrasi. |
| WarungMakan | DATA SIMULASI untuk demonstrasi. |

**Sesudah reasoning (tanpa parameter): 16 baris**

| entitas | komentar |
|---|---|
| AreaParkir | DATA SIMULASI untuk demonstrasi. |
| Dermaga | DATA SIMULASI untuk demonstrasi. |
| PengelolaBukitKasihSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaBunakenSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaDanauLinowSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaDanauTondanoSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaGunungMahawuSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaLikupangSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaMonumenYesusMemberkatiSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaPantaiMolasSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaPulauBangkaSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| PengelolaSelatLembehSimulasi | DATA SIMULASI. Bukan nama instansi resmi; ganti setelah ada sumber. |
| Penginapan | DATA SIMULASI untuk demonstrasi. |
| PusatInformasi | DATA SIMULASI untuk demonstrasi. |
| Toilet | DATA SIMULASI untuk demonstrasi. |
| WarungMakan | DATA SIMULASI untuk demonstrasi. |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K1
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?destinasi ?namaDestinasi WHERE {
  ?destinasi a :DestinasiWisata ; :beradaDiWilayah :SulawesiUtara ; :namaDestinasi ?namaDestinasi .
} ORDER BY ?namaDestinasi
```

**Sebelum reasoning (tanpa parameter): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (tanpa parameter): 11 baris**

| destinasi | namaDestinasi |
|---|---|
| BukitKasih | Bukit Kasih |
| Bunaken | Bunaken |
| DanauLinow | Danau Linow |
| DanauTondano | Danau Tondano |
| GunungMahawu | Gunung Mahawu |
| Likupang | Likupang |
| MonumenYesusMemberkati | Monumen Yesus Memberkati |
| PantaiMolas | Pantai Molas |
| PulauBangka | Pulau Bangka |
| SelatLembeh | Selat Lembeh |
| Tangkoko | Tangkoko |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K10
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT DISTINCT ?namaKecamatan ?namaProvinsi WHERE {
  ?kecamatan a :Kecamatan ; :namaWilayah ?namaKecamatan ; (:bagianDari|:bagianDariProvinsi)+ ?provinsi .
  ?provinsi a :Provinsi ; :namaWilayah ?namaProvinsi .
} ORDER BY ?namaKecamatan
```

**Sebelum reasoning (tanpa parameter): 6 baris**

| namaKecamatan | namaProvinsi |
|---|---|
| Kecamatan Bunaken | Sulawesi Utara |
| Kecamatan Bunaken Kepulauan | Sulawesi Utara |
| Kecamatan Kawangkoan Barat | Sulawesi Utara |
| Kecamatan Ranowulu | Sulawesi Utara |
| Kecamatan Tomohon Selatan | Sulawesi Utara |
| Kecamatan Tomohon Timur | Sulawesi Utara |

**Sesudah reasoning (tanpa parameter): 6 baris**

| namaKecamatan | namaProvinsi |
|---|---|
| Kecamatan Bunaken | Sulawesi Utara |
| Kecamatan Bunaken Kepulauan | Sulawesi Utara |
| Kecamatan Kawangkoan Barat | Sulawesi Utara |
| Kecamatan Ranowulu | Sulawesi Utara |
| Kecamatan Tomohon Selatan | Sulawesi Utara |
| Kecamatan Tomohon Timur | Sulawesi Utara |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K11
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT DISTINCT ?destinasi ?namaDestinasi ?namaAktivitas WHERE {
  ?destinasi a :DestinasiWisata ; :namaDestinasi ?namaDestinasi ; :menawarkanAktivitas ?aktivitasPilihan .
  ?aktivitasPilihan :namaAktivitas ?namaAktivitas .
  FILTER(?aktivitasPilihan = ?aktivitas)
  FILTER NOT EXISTS {
    ?destinasi :menawarkanAktivitas ?aktivitasTanpaNama .
    FILTER NOT EXISTS { ?aktivitasTanpaNama :namaAktivitas ?namaAktivitasLain . }
  }
} ORDER BY ?namaDestinasi
```

**Sebelum reasoning (aktivitas=Snorkeling): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (aktivitas=Snorkeling): 3 baris**

| destinasi | namaDestinasi | namaAktivitas |
|---|---|---|
| Bunaken | Bunaken | Snorkeling |
| Likupang | Likupang | Snorkeling |
| PulauBangka | Pulau Bangka | Snorkeling |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K2
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaWilayah ?destinasi ?namaDestinasi WHERE {
  ?destinasi :beradaDiWilayah ?wilayah ; :namaDestinasi ?namaDestinasi .
  ?wilayah :namaWilayah ?namaWilayah .
} ORDER BY ?namaDestinasi
```

**Sebelum reasoning (wilayah=KotaTomohon): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (wilayah=KotaTomohon): 2 baris**

| namaWilayah | destinasi | namaDestinasi |
|---|---|---|
| Kota Tomohon | DanauLinow | Danau Linow |
| Kota Tomohon | GunungMahawu | Gunung Mahawu |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K3
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaWilayah (COUNT(DISTINCT ?destinasi) AS ?jumlahDestinasi) WHERE {
  ?wilayah a :KabupatenKota ; :namaWilayah ?namaWilayah .
  ?destinasi :beradaDiWilayah ?wilayah .
} GROUP BY ?wilayah ?namaWilayah ORDER BY DESC(?jumlahDestinasi) ?namaWilayah
```

**Sebelum reasoning (tanpa parameter): 4 baris**

| namaWilayah | jumlahDestinasi |
|---|---|
| Kabupaten Minahasa Utara | 2 |
| Kabupaten Minahasa | 1 |
| Kota Bitung | 1 |
| Kota Manado | 1 |

**Sesudah reasoning (tanpa parameter): 5 baris**

| namaWilayah | jumlahDestinasi |
|---|---|
| Kota Manado | 3 |
| Kabupaten Minahasa | 2 |
| Kabupaten Minahasa Utara | 2 |
| Kota Bitung | 2 |
| Kota Tomohon | 2 |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K4
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaDestinasi ?namaPengelola ?jenisPengelola WHERE {
  ?pengelola :mengelolaDestinasi ?destinasi ; :namaPengelola ?namaPengelola ; :jenisPengelola ?jenisPengelola .
  ?destinasi :namaDestinasi ?namaDestinasi .
} ORDER BY ?namaDestinasi
```

**Sebelum reasoning (tanpa parameter): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (tanpa parameter): 11 baris**

| namaDestinasi | namaPengelola | jenisPengelola |
|---|---|---|
| Bukit Kasih | Pengelola Bukit Kasih (Simulasi) | Belum diverifikasi (simulasi) |
| Bunaken | Pengelola Bunaken (Simulasi) | Belum diverifikasi (simulasi) |
| Danau Linow | Pengelola Danau Linow (Simulasi) | Belum diverifikasi (simulasi) |
| Danau Tondano | Pengelola Danau Tondano (Simulasi) | Belum diverifikasi (simulasi) |
| Gunung Mahawu | Pengelola Gunung Mahawu (Simulasi) | Belum diverifikasi (simulasi) |
| Likupang | Pengelola Likupang (Simulasi) | Belum diverifikasi (simulasi) |
| Monumen Yesus Memberkati | Pengelola Monumen Yesus Memberkati (Simulasi) | Belum diverifikasi (simulasi) |
| Pantai Molas | Pengelola Pantai Molas (Simulasi) | Belum diverifikasi (simulasi) |
| Pulau Bangka | Pengelola Pulau Bangka (Simulasi) | Belum diverifikasi (simulasi) |
| Selat Lembeh | Pengelola Selat Lembeh (Simulasi) | Belum diverifikasi (simulasi) |
| Tangkoko | Balai Konservasi Sumber Daya Alam (BKSDA) Sulawesi Utara | Unit pelaksana teknis pemerintah pusat |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K5
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaAktivitas ?destinasi ?namaDestinasi WHERE {
  ?aktivitas :namaAktivitas ?namaAktivitas ; :dilakukanDi ?destinasi .
  ?destinasi :namaDestinasi ?namaDestinasi .
} ORDER BY ?namaDestinasi
```

**Sebelum reasoning (aktivitas=Snorkeling): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (aktivitas=Snorkeling): 3 baris**

| namaAktivitas | destinasi | namaDestinasi |
|---|---|---|
| Snorkeling | Bunaken | Bunaken |
| Snorkeling | Likupang | Likupang |
| Snorkeling | PulauBangka | Pulau Bangka |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K6
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaDestinasi ?namaAkses (GROUP_CONCAT(DISTINCT ?namaAktivitas ; SEPARATOR = ", ") AS ?aktivitas) WHERE {
  ?destinasi :namaDestinasi ?namaDestinasi ; :memilikiKategori ?kategori ; :memilikiAksesTransportasi ?akses ; :menawarkanAktivitas ?akt .
  ?kategori :namaKategori ?namaKategori .
  ?akses :namaAksesTransportasi ?namaAkses .
  ?akt :namaAktivitas ?namaAktivitas .
  FILTER(?namaKategori = "Wisata Bahari")
  FILTER(?akses = :KapalWisata || ?akses = :PerahuWisata)
} GROUP BY ?destinasi ?namaDestinasi ?namaAkses ORDER BY ?namaDestinasi
```

**Sebelum reasoning (tanpa parameter): 3 baris**

| namaDestinasi | namaAkses | aktivitas |
|---|---|---|
| Bunaken | Kapal Wisata | Menyelam, Snorkeling |
| Pulau Bangka | Perahu Wisata | Berenang, Snorkeling |
| Selat Lembeh | Perahu Wisata | Fotografi Bawah Laut |

**Sesudah reasoning (tanpa parameter): 3 baris**

| namaDestinasi | namaAkses | aktivitas |
|---|---|---|
| Bunaken | Kapal Wisata | Snorkeling, Menyelam |
| Pulau Bangka | Perahu Wisata | Snorkeling, Berenang |
| Selat Lembeh | Perahu Wisata | Fotografi Bawah Laut |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K7
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaDestinasi ?latitude ?longitude ?statusOperasional WHERE {
  ?destinasi :namaDestinasi ?namaDestinasi ; :latitude ?latitude ; :longitude ?longitude ; :statusOperasional ?statusOperasional .
  FILTER(?latitude > 1.5)
  FILTER(?statusOperasional = "Beroperasi")
} ORDER BY DESC(?latitude)
```

**Sebelum reasoning (tanpa parameter): 5 baris**

| namaDestinasi | latitude | longitude | statusOperasional |
|---|---|---|---|
| Pulau Bangka | 1.760 | 125.140 | Beroperasi |
| Likupang | 1.683 | 125.050 | Beroperasi |
| Bunaken | 1.617 | 124.765 | Beroperasi |
| Pantai Molas | 1.535 | 124.828 | Beroperasi |
| Tangkoko | 1.517 | 125.183 | Beroperasi |

**Sesudah reasoning (tanpa parameter): 5 baris**

| namaDestinasi | latitude | longitude | statusOperasional |
|---|---|---|---|
| Pulau Bangka | 1.760 | 125.140 | Beroperasi |
| Likupang | 1.683 | 125.050 | Beroperasi |
| Bunaken | 1.617 | 124.765 | Beroperasi |
| Pantai Molas | 1.535 | 124.828 | Beroperasi |
| Tangkoko | 1.517 | 125.183 | Beroperasi |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K8
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaKecamatan ?namaProvinsi WHERE {
  ?kecamatan a :Kecamatan ; :namaWilayah ?namaKecamatan ; :bagianDari ?provinsi .
  ?provinsi a :Provinsi ; :namaWilayah ?namaProvinsi .
} ORDER BY ?namaKecamatan
```

**Sebelum reasoning (tanpa parameter): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (tanpa parameter): 6 baris**

| namaKecamatan | namaProvinsi |
|---|---|
| Kecamatan Bunaken | Sulawesi Utara |
| Kecamatan Bunaken Kepulauan | Sulawesi Utara |
| Kecamatan Kawangkoan Barat | Sulawesi Utara |
| Kecamatan Ranowulu | Sulawesi Utara |
| Kecamatan Tomohon Selatan | Sulawesi Utara |
| Kecamatan Tomohon Timur | Sulawesi Utara |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## K9
```sparql
PREFIX : <http://www.semanticweb.org/unsrat/tourism-north-sulawesi#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT ?namaDestinasi ?namaDayaTarik WHERE {
  ?destinasi :beradaDiWilayah ?wilayah ; :namaDestinasi ?namaDestinasi ; :memilikiDayaTarik ?dayaTarik .
  ?dayaTarik :namaDayaTarik ?namaDayaTarik .
} ORDER BY ?namaDestinasi ?namaDayaTarik
```

**Sebelum reasoning (wilayah=KotaTomohon): 0 baris**

_(tidak ada baris)_

**Sesudah reasoning (wilayah=KotaTomohon): 2 baris**

| namaDestinasi | namaDayaTarik |
|---|---|
| Danau Linow | Warna air danau yang berubah |
| Gunung Mahawu | Kawah Gunung Mahawu |

**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)

## Ringkasan jumlah baris

| Kueri | Parameter | Sebelum | Sesudah |
|---|---|---|---|
| D1 | tanpa parameter | 0 | 0 |
| D2 | tanpa parameter | 16 | 16 |
| K1 | tanpa parameter | 0 | 11 |
| K10 | tanpa parameter | 6 | 6 |
| K11 | aktivitas=Snorkeling | 0 | 3 |
| K2 | wilayah=KotaTomohon | 0 | 2 |
| K3 | tanpa parameter | 4 | 5 |
| K4 | tanpa parameter | 0 | 11 |
| K5 | aktivitas=Snorkeling | 0 | 3 |
| K6 | tanpa parameter | 3 | 3 |
| K7 | tanpa parameter | 5 | 5 |
| K8 | tanpa parameter | 0 | 6 |
| K9 | wilayah=KotaTomohon | 0 | 2 |

## Statistik inferensi

| Hal yang dihitung | Sebelum | Sesudah |
|---|---|---|
| fakta :beradaDiWilayah | 11 | 28 |
| fakta :bagianDari | 6 | 17 |
| fakta :dikelolaOleh | 11 | 11 |
| fakta :mengelolaDestinasi | 0 | 11 |
| fakta :menawarkanAktivitas | 17 | 17 |
| fakta :dilakukanDi | 0 | 17 |
| fakta :memilikiDayaTarik | 15 | 15 |
| fakta :menjadiDayaTarikDestinasi | 9 | 15 |
| fakta :memilikiAksesTransportasi | 11 | 11 |
| fakta :menujuDestinasi | 9 | 11 |
