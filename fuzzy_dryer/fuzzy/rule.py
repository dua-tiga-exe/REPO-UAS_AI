class FuzzyRule:
    def __init__(self, moisture_set, temperature_set, output_set):
        self.moisture_set = moisture_set
        self.temperature_set = temperature_set
        self.output_set = output_set

    def evaluate(self, moisture_value, temperature_value):
        return min(moisture_value, temperature_value)