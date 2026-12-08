"""Web Semantik Wisata Sulawesi Utara: RDFLib + OWL-RL + SPARQL + Flask."""
import json
from pathlib import Path

import owlrl
from flask import Flask, abort, jsonify, render_template, request
from rdflib import Graph, Literal, Namespace, OWL, RDF, RDFS, URIRef
from rdflib.plugins.sparql import prepareQuery

app = Flask(__name__)
BASE = "http://www.semanticweb.org/unsrat/tourism-north-sulawesi#"
NS = Namespace(BASE)
ONTOLOGY_PATH = Path(__file__).resolve().parent / "data" / "Ontologi_Pariwisata_Sulawesi_Utara.owl"

# Query K2, K5, K9 dan K11 menerima parameter melalui initBindings.
PARAM_KUERI = {"K2": "wilayah", "K5": "aktivitas", "K9": "wilayah", "K11": "aktivitas"}

HALAMAN = {
    "semua": ("K1", "Semua destinasi wisata di Sulawesi Utara", "Daftar destinasi yang terhubung ke Provinsi Sulawesi Utara pada graf terinferensi."),
    "destinasi": ("K2", "Destinasi berdasarkan wilayah", "Menggunakan relasi wilayah hasil property chain dan TransitiveProperty."),
    "aktivitas": ("K5", "Destinasi berdasarkan aktivitas", "Menggunakan inverseOf: dilakukanDi disimpulkan dari menawarkanAktivitas."),
    "daya-tarik": ("K9", "Daya tarik berdasarkan wilayah", "Menampilkan daya tarik dari destinasi di wilayah pilihan."),
    "pengelola": ("K4", "Pengelola destinasi", "Menggunakan inverseOf: mengelolaDestinasi disimpulkan dari dikelolaOleh."),
    "bahari": ("K6", "Destinasi bahari dengan akses kapal/perahu", "Menggunakan FILTER dan GROUP_CONCAT."),
    "wilayah-utara": ("K7", "Destinasi di wilayah utara", "Menggunakan FILTER numerik latitude > 1.5."),
    "hierarki": ("K8", "Kecamatan dan provinsinya", "Menunjukkan hasil rantai wilayah setelah reasoning."),
    "rekomendasi": ("K11", "Rekomendasi berdasarkan aktivitas", "Menggunakan nested FILTER NOT EXISTS pada graf terinferensi untuk memastikan seluruh aktivitas destinasi memiliki nama yang tercatat."),
}

# Load ontology and materialize the inferred graph once (cache per app process).
G_RAW = Graph()
G_RAW.parse(str(ONTOLOGY_PATH), format="xml")
G_INF = Graph()
for triple in G_RAW:
    G_INF.add(triple)
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(G_INF)

PREFIX = f"""PREFIX : <{BASE}>\nPREFIX rdfs: <{RDFS}>\nPREFIX owl: <{OWL}>\n"""

# K1-K10, D1-D2 follow the final query definitions in the group's 8 Dec 2026 reference document.
DAFTAR_KUERI = {
    "K1": """SELECT ?destinasi ?namaDestinasi WHERE {
  ?destinasi a :DestinasiWisata ; :beradaDiWilayah :SulawesiUtara ; :namaDestinasi ?namaDestinasi .
} ORDER BY ?namaDestinasi""",
    "K2": """SELECT ?namaWilayah ?destinasi ?namaDestinasi WHERE {
  ?destinasi :beradaDiWilayah ?wilayah ; :namaDestinasi ?namaDestinasi .
  ?wilayah :namaWilayah ?namaWilayah .
} ORDER BY ?namaDestinasi""",
    "K3": """SELECT ?namaWilayah (COUNT(DISTINCT ?destinasi) AS ?jumlahDestinasi) WHERE {
  ?wilayah a :KabupatenKota ; :namaWilayah ?namaWilayah .
  ?destinasi :beradaDiWilayah ?wilayah .
} GROUP BY ?wilayah ?namaWilayah ORDER BY DESC(?jumlahDestinasi) ?namaWilayah""",
    "K4": """SELECT ?namaDestinasi ?namaPengelola ?jenisPengelola WHERE {
  ?pengelola :mengelolaDestinasi ?destinasi ; :namaPengelola ?namaPengelola ; :jenisPengelola ?jenisPengelola .
  ?destinasi :namaDestinasi ?namaDestinasi .
} ORDER BY ?namaDestinasi""",
    "K5": """SELECT ?namaAktivitas ?destinasi ?namaDestinasi WHERE {
  ?aktivitas :namaAktivitas ?namaAktivitas ; :dilakukanDi ?destinasi .
  ?destinasi :namaDestinasi ?namaDestinasi .
} ORDER BY ?namaDestinasi""",
    "K6": """SELECT ?namaDestinasi ?namaAkses (GROUP_CONCAT(DISTINCT ?namaAktivitas ; SEPARATOR = ", ") AS ?aktivitas) WHERE {
  ?destinasi :namaDestinasi ?namaDestinasi ; :memilikiKategori ?kategori ; :memilikiAksesTransportasi ?akses ; :menawarkanAktivitas ?akt .
  ?kategori :namaKategori ?namaKategori .
  ?akses :namaAksesTransportasi ?namaAkses .
  ?akt :namaAktivitas ?namaAktivitas .
  FILTER(?namaKategori = "Wisata Bahari")
  FILTER(?akses = :KapalWisata || ?akses = :PerahuWisata)
} GROUP BY ?destinasi ?namaDestinasi ?namaAkses ORDER BY ?namaDestinasi""",
    "K7": """SELECT ?namaDestinasi ?latitude ?longitude ?statusOperasional WHERE {
  ?destinasi :namaDestinasi ?namaDestinasi ; :latitude ?latitude ; :longitude ?longitude ; :statusOperasional ?statusOperasional .
  FILTER(?latitude > 1.5)
  FILTER(?statusOperasional = "Beroperasi")
} ORDER BY DESC(?latitude)""",
    "K8": """SELECT ?namaKecamatan ?namaProvinsi WHERE {
  ?kecamatan a :Kecamatan ; :namaWilayah ?namaKecamatan ; :bagianDari ?provinsi .
  ?provinsi a :Provinsi ; :namaWilayah ?namaProvinsi .
} ORDER BY ?namaKecamatan""",
    "K9": """SELECT ?namaDestinasi ?namaDayaTarik WHERE {
  ?destinasi :beradaDiWilayah ?wilayah ; :namaDestinasi ?namaDestinasi ; :memilikiDayaTarik ?dayaTarik .
  ?dayaTarik :namaDayaTarik ?namaDayaTarik .
} ORDER BY ?namaDestinasi ?namaDayaTarik""",
    "K10": """SELECT DISTINCT ?namaKecamatan ?namaProvinsi WHERE {
  ?kecamatan a :Kecamatan ; :namaWilayah ?namaKecamatan ; (:bagianDari|:bagianDariProvinsi)+ ?provinsi .
  ?provinsi a :Provinsi ; :namaWilayah ?namaProvinsi .
} ORDER BY ?namaKecamatan""",
    "D1": """SELECT ?kecamatan ?namaKecamatan ?kodeWilayah WHERE {
  ?kecamatan a :Kecamatan ; :namaWilayah ?namaKecamatan ; :kodeWilayah ?kodeWilayah .
  FILTER NOT EXISTS { ?destinasi :beradaDiWilayah ?kecamatan . }
} ORDER BY ?kodeWilayah""",
    "D2": """SELECT ?entitas ?komentar WHERE {
  ?entitas rdfs:comment ?komentar .
  FILTER(CONTAINS(UCASE(STR(?komentar)), "SIMULASI"))
} ORDER BY ?entitas""",
    "K11": """SELECT DISTINCT ?destinasi ?namaDestinasi ?namaAktivitas WHERE {
  ?destinasi a :DestinasiWisata ; :namaDestinasi ?namaDestinasi ; :menawarkanAktivitas ?aktivitasPilihan .
  ?aktivitasPilihan :namaAktivitas ?namaAktivitas .
  FILTER(?aktivitasPilihan = ?aktivitas)
  FILTER NOT EXISTS {
    ?destinasi :menawarkanAktivitas ?aktivitasTanpaNama .
    FILTER NOT EXISTS { ?aktivitasTanpaNama :namaAktivitas ?namaAktivitasLain . }
  }
} ORDER BY ?namaDestinasi""",
}

KUERI = {}
for qid, body in DAFTAR_KUERI.items():
    text = PREFIX + body
    KUERI[qid] = {"id": qid, "teks": text.strip(), "pq": prepareQuery(text)}


def clean_value(value):
    text = str(value)
    return text.rsplit("#", 1)[-1] if "#" in text else text


def label_for(node):
    labels = list(G_INF.objects(node, RDFS.label))
    if labels:
        return str(labels[0])
    names = list(G_INF.objects(node, NS.namaDestinasi)) or list(G_INF.objects(node, NS.namaWilayah))
    if names:
        return str(names[0])
    return clean_value(node)


def pilihan_kelas(class_name):
    q = prepareQuery("SELECT DISTINCT ?x WHERE { ?x a ?kelas . } ORDER BY ?x")
    items = []
    for (node,) in G_INF.query(q, initBindings={"kelas": URIRef(BASE + class_name)}):
        if str(node).startswith(BASE):
            items.append((clean_value(node), label_for(node)))
    return items


PILIHAN = {"wilayah": pilihan_kelas("WilayahAdministratif"), "aktivitas": pilihan_kelas("AktivitasWisata")}
VALID = {key: {item[0] for item in values} for key, values in PILIHAN.items()}
ENTITAS_DETAIL = {clean_value(s) for s in G_INF.subjects(RDFS.label, None) if isinstance(s, URIRef) and str(s).startswith(BASE)}


def jalankan(qid, params=None, pakai_reasoning=True):
    if qid not in KUERI:
        abort(404)
    graph = G_INF if pakai_reasoning else G_RAW
    bindings = {name: URIRef(BASE + value) for name, value in (params or {}).items()}
    result = graph.query(KUERI[qid]["pq"], initBindings=bindings)
    columns, rows = [str(v) for v in result.vars], []
    for row in result:
        rows.append([clean_value(v) if isinstance(v, URIRef) else ("" if v is None else str(v)) for v in row])
    return {"kolom": columns, "baris": rows}


def ambil_param(qid):
    name = PARAM_KUERI.get(qid)
    if not name:
        return None, {}
    value = request.args.get(name) or (PILIHAN[name][0][0] if PILIHAN[name] else "")
    if value not in VALID[name]:
        abort(400)
    return name, {name: value}


def konteks_dasar():
    return {"pilihan": PILIHAN, "ontology_path": ONTOLOGY_PATH.name, "entitas_detail": ENTITAS_DETAIL}


def jsonld_itemlist(rows):
    """Build a schema.org ItemList from destination IDs or destination names in query rows."""
    name_to_id = {}
    for node, name in G_INF.subject_objects(NS.namaDestinasi):
        if isinstance(node, URIRef):
            name_to_id[str(name)] = clean_value(node)
    items, seen = [], set()
    for row in rows:
        for value in row:
            local_id = value if value in ENTITAS_DETAIL else name_to_id.get(value)
            if local_id and local_id not in seen:
                seen.add(local_id)
                subject = URIRef(BASE + local_id)
                items.append({"@type": "TouristAttraction", "name": label_for(subject),
                              "url": request.url_root.rstrip("/") + f"/detail/{local_id}"})
    if items:
        return {"@context": "https://schema.org", "@type": "ItemList",
                "itemListElement": [{"@type": "ListItem", "position": i, "item": item}
                                    for i, item in enumerate(items, 1)]}
    # Non-destination result pages (for example aggregate statistics) still expose valid JSON-LD.
    return {"@context": "https://schema.org", "@type": "Dataset",
            "name": "Hasil kueri Semantic Web Wisata Sulawesi Utara",
            "description": "Hasil kueri SPARQL dari graf ontologi wisata Sulawesi Utara."}


@app.route("/")
def index():
    return render_template("index.html", halaman=HALAMAN, jumlah_raw=len(G_RAW), jumlah_inf=len(G_INF), **konteks_dasar())


@app.route("/hasil/<slug>")
def hasil(slug):
    if slug not in HALAMAN:
        abort(404)
    qid, title, note = HALAMAN[slug]
    param_name, params = ambil_param(qid)
    data = jalankan(qid, params, True)
    return render_template("halaman.html", judul=title, catatan=note, qid=qid,
        param_nama=param_name, param_nilai=params.get(param_name) if param_name else None,
        blok=[{"judul": "Hasil (graf terinferensi)", **data}], kueri=KUERI[qid]["teks"],
        jsonld=jsonld_itemlist(data["baris"]), **konteks_dasar())


@app.route("/bandingkan/<qid>")
def bandingkan(qid):
    qid = qid.upper()
    if qid not in KUERI or qid in {"D1", "D2", "K11"}:
        abort(404)
    param_name, params = ambil_param(qid)
    raw, inferred = jalankan(qid, params, False), jalankan(qid, params, True)
    return render_template("halaman.html", judul=f"Perbandingan {qid}: tanpa dan dengan reasoning",
        catatan=f"Tanpa reasoning: {len(raw['baris'])} baris. Dengan reasoning: {len(inferred['baris'])} baris.",
        qid=qid, param_nama=param_name, param_nilai=params.get(param_name) if param_name else None,
        blok=[{"judul": f"Tanpa reasoning ({len(raw['baris'])} baris)", **raw},
              {"judul": f"Dengan reasoning ({len(inferred['baris'])} baris)", **inferred}],
        sisi=True, kueri=KUERI[qid]["teks"], jsonld=None,
        daftar_kueri=[f"K{i}" for i in range(1, 11)], **konteks_dasar())


@app.route("/statistik")
def statistik():
    data = jalankan("K3")
    counts = [int(row[1]) for row in data["baris"]] or [1]
    return render_template("halaman.html", judul="Statistik jumlah destinasi per kabupaten/kota",
        catatan="COUNT dan GROUP BY dijalankan pada graf hasil reasoning.", qid="K3",
        blok=[{"judul": "Jumlah destinasi", **data}], bar_maks=max(counts),
        kueri=KUERI["K3"]["teks"], jsonld=None, **konteks_dasar())


@app.route("/kualitas")
def kualitas():
    return render_template("halaman.html", judul="Pemeriksaan kualitas data",
        catatan="D1: kecamatan yang belum memiliki destinasi. D2: entitas bertanda data simulasi.", qid=None,
        blok=[{"judul": "D1: kecamatan tanpa destinasi", **jalankan("D1")},
              {"judul": "D2: entitas data simulasi", **jalankan("D2")}],
        kueri=KUERI["D1"]["teks"] + "\n\n" + KUERI["D2"]["teks"], jsonld=None, **konteks_dasar())


@app.route("/detail/<entity_id>")
def detail_entitas(entity_id):
    if entity_id not in ENTITAS_DETAIL:
        abort(404)
    subject = URIRef(BASE + entity_id)
    props = []
    see_also = sorted(str(x) for x in G_INF.objects(subject, RDFS.seeAlso))
    same_as = sorted(str(x) for x in G_INF.objects(subject, OWL.sameAs))
    linked = ([{"relation": "rdfs:seeAlso", "url": x} for x in see_also] +
              [{"relation": "owl:sameAs", "url": x} for x in same_as])
    for predicate, value in G_INF.predicate_objects(subject):
        if predicate in {RDFS.label, RDFS.comment, RDFS.seeAlso, OWL.sameAs, RDF.type}:
            continue
        props.append({"property": clean_value(predicate), "value": label_for(value) if isinstance(value, URIRef) else str(value)})
    types = [label_for(t) for t in G_INF.objects(subject, RDF.type) if isinstance(t, URIRef) and str(t).startswith(BASE)]
    name = label_for(subject)
    jsonld = {"@context": "https://schema.org", "@type": "TouristAttraction", "@id": request.url,
              "name": name,
              "description": next((str(x) for x in G_INF.objects(subject, RDFS.comment)), ""),
              "mainEntityOfPage": request.url}
    if same_as:
        jsonld["sameAs"] = same_as
    for key, pred in [("latitude", NS.latitude), ("longitude", NS.longitude), ("address", NS.alamatDestinasi), ("url", NS.websiteResmi)]:
        val = next(G_INF.objects(subject, pred), None)
        if val is not None:
            jsonld[key] = float(val) if key in {"latitude", "longitude"} else str(val)
    return render_template("detail.html", nama=name, entity_id=entity_id, tipe=types,
        properti=props, tautan_linked=linked, jsonld=jsonld, **konteks_dasar())


@app.route("/api/<qid>")
def api(qid):
    qid = qid.upper()
    if qid not in KUERI:
        abort(404)
    _, params = ambil_param(qid)
    use_reasoning = request.args.get("reasoning", "1") != "0"
    data = jalankan(qid, params, use_reasoning)
    return jsonify({"kueri": qid, "parameter": params, "reasoning": use_reasoning,
                    "jumlah": len(data["baris"]), "hasil": [dict(zip(data["kolom"], row)) for row in data["baris"]]})


@app.errorhandler(400)
def bad_request(_):
    return render_template("halaman.html", judul="Permintaan tidak valid", catatan="Nilai parameter tidak ditemukan di ontologi.",
        blok=[], kueri="", jsonld=None, **konteks_dasar()), 400


@app.errorhandler(404)
def not_found(_):
    return render_template("halaman.html", judul="Halaman tidak ditemukan", catatan="Periksa kembali alamat yang dibuka.",
        blok=[], kueri="", jsonld=None, **konteks_dasar()), 404


if __name__ == "__main__":
    app.run(debug=True)
