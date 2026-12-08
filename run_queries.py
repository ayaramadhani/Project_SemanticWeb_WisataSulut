"""
run_queries.py - menjalankan semua kueri yang ada di app.py pada dua graf:
  (1) graf asli (tanpa reasoning) dan (2) graf hasil reasoning OWL 2 RL.
Hasilnya ditulis ke docs/hasil_kueri.md (sebelum dan sesudah reasoning).

Cara pakai (dari folder proyek, tempat app.py berada):
    python run_queries.py
    python run_queries.py --out docs/hasil_kueri.md
File ontologi, namespace, dan kueri diambil dari app.py (tidak perlu diatur lagi di sini).
"""
import argparse
from pathlib import Path

from rdflib import URIRef

from app import BASE, G_INF, G_RAW, KUERI, ONTOLOGY_PATH, jalankan

# Parameter untuk kueri berparameter (diisi lewat initBindings).
# Nilainya adalah ID individu di ontologi (bagian setelah '#').
PARAMS = {
    "K2": [{"wilayah": "KotaTomohon"}],
    "K5": [{"aktivitas": "Snorkeling"}],
    "K9": [{"wilayah": "KotaTomohon"}],
    "K11": [{"aktivitas": "Snorkeling"}],
}

STAT_PREDIKAT = [
    "beradaDiWilayah", "bagianDari", "dikelolaOleh", "mengelolaDestinasi",
    "menawarkanAktivitas", "dilakukanDi", "memilikiDayaTarik",
    "menjadiDayaTarikDestinasi", "memilikiAksesTransportasi", "menujuDestinasi",
]


def tabel_md(kolom, baris):
    if not baris:
        return "_(tidak ada baris)_\n"
    out = "| " + " | ".join(kolom) + " |\n|" + "---|" * len(kolom) + "\n"
    for r in baris:
        out += "| " + " | ".join(c.replace("|", "/") for c in r) + " |\n"
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="docs/hasil_kueri.md")
    a = ap.parse_args()

    print(f"Ontologi: {ONTOLOGY_PATH}")
    print(f"Triple: asli={len(G_RAW)}  hasil reasoning={len(G_INF)}")

    md = ["# Hasil Kueri: Sebelum dan Sesudah Reasoning\n",
          f"Sumber data: `{ONTOLOGY_PATH}` | dibuat otomatis oleh `run_queries.py`\n"]
    ringkas = []
    for kunci in sorted(KUERI):
        qid = KUERI[kunci]["id"]
        md.append(f"\n## {qid}\n")
        md.append("```sparql\n" + KUERI[kunci]["teks"] + "\n```\n")
        for bind in PARAMS.get(qid, [{}]):
            etiket = ", ".join(f"{k}={v}" for k, v in bind.items()) or "tanpa parameter"
            h1 = jalankan(kunci, bind, pakai_reasoning=False)
            h2 = jalankan(kunci, bind, pakai_reasoning=True)
            ringkas.append((qid, etiket, len(h1["baris"]), len(h2["baris"])))
            print(f"{qid:4} [{etiket}]  sebelum={len(h1['baris']):3}  sesudah={len(h2['baris']):3}")
            md.append(f"\n**Sebelum reasoning ({etiket}): {len(h1['baris'])} baris**\n\n{tabel_md(h1['kolom'], h1['baris'])}")
            md.append(f"\n**Sesudah reasoning ({etiket}): {len(h2['baris'])} baris**\n\n{tabel_md(h2['kolom'], h2['baris'])}")
            md.append("\n**Penjelasan:** (isi: aksioma yang menyebabkan perbedaan, atau mengapa tidak ada beda)\n")

    md.append("\n## Ringkasan jumlah baris\n\n| Kueri | Parameter | Sebelum | Sesudah |\n|---|---|---|---|\n")
    for q, e, s1, s2 in ringkas:
        md.append(f"| {q} | {e} | {s1} | {s2} |\n")

    md.append("\n## Statistik inferensi\n\n| Hal yang dihitung | Sebelum | Sesudah |\n|---|---|---|\n")
    for p in STAT_PREDIKAT:
        u = URIRef(BASE + p)
        md.append(f"| fakta :{p} | {len(list(G_RAW.subject_objects(u)))} | {len(list(G_INF.subject_objects(u)))} |\n")

    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text("".join(md), encoding="utf-8")
    print(f"\nHasil lengkap ditulis ke: {a.out}")


if __name__ == "__main__":
    main()
