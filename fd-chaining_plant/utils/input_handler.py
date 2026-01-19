class InputHandler:
    GEJALA_MENU = {
        "1": "batang_cokelat",
        "2": "tanaman_kerdil",
        "3": "daun_bercak_cokelat",
        "4": "ujung_daun_mengering",
        "5": "batang_busuk",
        "6": "bau_menyengat",
    }

    @staticmethod
    def get_facts():
        print("Pilih gejala yang ditemukan (pisahkan dengan koma):\n")
        print("1. Batang berwarna cokelat")
        print("2. Tanaman kerdil")
        print("3. Daun ada bercak cokelat")
        print("4. Ujung daun mengering")
        print("5. Batang busuk")
        print("6. Tercium bau menyengat\n")

        pilihan = input("Masukkan pilihan (contoh: 1,2): ")

        facts = set()
        for p in pilihan.split(","):
            p = p.strip()
            if p in InputHandler.GEJALA_MENU:
                facts.add(InputHandler.GEJALA_MENU[p])

        return facts
