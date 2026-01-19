from fuzzy.membership import MembershipFunction
from fuzzy.rule import FuzzyRule

class DryerFuzzySystem:

    def fuzzify_moisture(self, x):
        return {
            "kering": MembershipFunction.trapezoid(x, 0, 0, 12, 14),
            "lembap": MembershipFunction.triangle(x, 12, 16, 20),
            "basah": MembershipFunction.trapezoid(x, 18, 20, 30, 30),
        }

    def fuzzify_temperature(self, x):
        return {
            "rendah": MembershipFunction.trapezoid(x, 20, 20, 35, 40),
            "optimal": MembershipFunction.triangle(x, 35, 45, 55),
            "tinggi": MembershipFunction.trapezoid(x, 50, 55, 70, 70),
        }

    def get_rules(self):
        return [
            # KERING
            FuzzyRule("kering", "rendah", "lambat"),
            FuzzyRule("kering", "optimal", "lambat"),
            FuzzyRule("kering", "tinggi", "lambat"),

            # LEMBAP
            FuzzyRule("lembap", "rendah", "sedang"),
            FuzzyRule("lembap", "optimal", "sedang"),
            FuzzyRule("lembap", "tinggi", "lambat"),

            # BASAH
            FuzzyRule("basah", "rendah", "cepat"),
            FuzzyRule("basah", "optimal", "cepat"),
            FuzzyRule("basah", "tinggi", "sedang"),
        ]

    def infer(self, moisture, temperature):
        output = {"lambat": 0.0, "sedang": 0.0, "cepat": 0.0}

        for rule in self.get_rules():
            strength = rule.evaluate(
                moisture[rule.moisture_set],
                temperature[rule.temperature_set]
            )
            output[rule.output_set] = max(output[rule.output_set], strength)

        return output

    def defuzzify(self, output):
        centers = {
            "lambat": 200,
            "sedang": 425,
            "cepat": 750
        }

        numerator = sum(output[k] * centers[k] for k in output)
        denominator = sum(output.values())

        return numerator / denominator
