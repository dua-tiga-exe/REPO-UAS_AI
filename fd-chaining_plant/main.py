from engine.knowledge_base import KnowledgeBase
from engine.inference_engine import ForwardChainingEngine
from utils.input_handler import InputHandler


def main():
    print("=== SISTEM DIAGNOSA HAMA & PENYAKIT TANAMAN ===\n")

    facts = InputHandler.get_facts()

    if not facts:
        print("\nTidak ada gejala yang dipilih.")
        return

    kb = KnowledgeBase()
    engine = ForwardChainingEngine(kb)

    final_facts = engine.infer(facts)

    penyakit = []
    solusi = []

    for fact in final_facts:
        if fact.startswith("hama_") or fact.startswith("penyakit_") or fact == "busuk_batang":
            penyakit.append(fact)
        if fact.startswith("pestisida_") or fact.startswith("fungisida_"):
            solusi.append(fact)

    print("\n=== HASIL DIAGNOSA ===")

    if penyakit:
        print("Jenis Penyakit / Hama:")
        for p in penyakit:
            print("-", p.replace("_", " ").title())
    else:
        print("Jenis Penyakit / Hama: Tidak teridentifikasi")

    if solusi:
        print("\nRekomendasi Penanganan:")
        for s in solusi:
            print("-", s.replace("_", " ").title())
    else:
        print("\nRekomendasi Penanganan: Belum tersedia")
if __name__ == "__main__":
    main()
