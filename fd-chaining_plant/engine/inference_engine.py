class ForwardChainingEngine:
    def __init__(self, knowledge_base):
        self.knowledge_base = knowledge_base

    def infer(self, facts):
        inferred = True

        while inferred:
            inferred = False
            for rule in self.knowledge_base.get_rules():
                if rule.is_applicable(facts) and rule.conclusion not in facts:
                    rule.apply(facts)
                    inferred = True

        return facts
