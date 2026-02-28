class RiskMemory:

    def __init__(self):
        self.history = []

    def store(self, risks):
        self.history.append(risks)

    def get_history(self):
        return self.history