from engine.rule import Rule


class KnowledgeBase:
    def __init__(self):
        self.rules = [
            Rule(
                ["batang_cokelat", "tanaman_kerdil"],
                "hama_wereng"
            ),
            Rule(
                ["daun_bercak_cokelat", "ujung_daun_mengering"],
                "penyakit_blast"
            ),
            Rule(
                ["hama_wereng"],
                "pestisida_jenis_A"
            ),
            Rule(
                ["penyakit_blast"],
                "fungisida_jenis_B"
            ),
            Rule(
                ["batang_busuk", "bau_menyengat"],
                "busuk_batang"
            ),
        ]

    def get_rules(self):
        return self.rules
