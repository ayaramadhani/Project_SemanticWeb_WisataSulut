import rdflib
import owlrl

def run_inference():
    print("Memuat ontologi...")
    g = rdflib.Graph()
    # Muat file ontologi wisata Sulawesi Utara
    g.parse("data/Ontologi_Pariwisata_Sulawesi_Utara.owl")

    print(f"Jumlah triple sebelum inferensi: {len(g)}")

    # Menjalankan reasoner OWLRL (simulasi inferensi OWL)
    print("\nMenjalankan reasoner OWL-RL...")
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)

    print(f"Jumlah triple setelah inferensi: {len(g)}")

    # Namespace untuk query
    BASE = rdflib.Namespace("http://www.semanticweb.org/unsrat/tourism-north-sulawesi#")

    print("\n=== HASIL INFERENSI ===")

    # 1. Inferensi Transitive Property (bagianDari) dan Property Chain (beradaDiWilayah)
    # KecamatanBunakenKepulauan -> KotaManado -> SulawesiUtara
    # Seharusnya KecamatanBunakenKepulauan juga bagian dari SulawesiUtara,
    # dan Bunaken (yang hanya ditulis berada di kecamatan) juga berada di KotaManado dan SulawesiUtara
    print("\n1. Inferensi Wilayah Transitive (Kecamatan Bunaken Kepulauan bagian dari apa?):")
    for o in g.objects(BASE.KecamatanBunakenKepulauan, BASE.bagianDari):
        print(f" - Bagian dari: {o.split('#')[-1]}")

    print("\n   Bunaken berada di wilayah apa saja (property chain)?")
    for o in g.objects(BASE.Bunaken, BASE.beradaDiWilayah):
        print(f" - Berada di: {o.split('#')[-1]}")

    # 2. Inferensi Inverse Property (dikelolaOleh vs mengelolaDestinasi)
    # Tangkoko dikelolaOleh PengelolaTangkokoBKSDA, maka PengelolaTangkokoBKSDA mengelolaDestinasi Tangkoko
    print("\n2. Inferensi Inverse Property (Destinasi apa yang dikelola PengelolaTangkokoBKSDA?):")
    for o in g.objects(BASE.PengelolaTangkokoBKSDA, BASE.mengelolaDestinasi):
        print(f" - Mengelola Destinasi: {o.split('#')[-1]}")

    # 3. Inferensi SubClass (DestinasiAlam, DestinasiBudaya, DestinasiBuatan -> DestinasiWisata)
    # Bunaken adalah DestinasiAlam, seharusnya Bunaken juga terdeteksi sebagai DestinasiWisata
    print("\n3. Inferensi SubClass (Apa saja yang merupakan DestinasiWisata?):")
    from rdflib.namespace import RDF
    for s in g.subjects(RDF.type, BASE.DestinasiWisata):
        print(f" - Destinasi Wisata: {s.split('#')[-1]}")

if __name__ == "__main__":
    try:
        run_inference()
    except ImportError:
        print("Pastikan Anda sudah menginstall library 'owlrl'")
        print("Jalankan: pip install owlrl")