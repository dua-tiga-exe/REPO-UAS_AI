class Rule:
    def __init__(self, premises, conclusion):
        self.premises = set(premises)
        self.conclusion = conclusion

    def is_applicable(self, facts):
        return self.premises.issubset(facts)

    def apply(self, facts):
        facts.add(self.conclusion)
