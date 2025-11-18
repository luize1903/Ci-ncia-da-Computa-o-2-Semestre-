# stages.py

class model_lead:
    def __init__(self, tecnologia, automacao, desenvolvimento, criatividade, categoria):
        self.tecnologia = tecnologia
        self.automacao = automacao
        self.desenvolvimento = desenvolvimento
        self.criatividade = criatividade
        self.categoria = categoria

    def to_dict(self):
        return {
            "Tecnologia": self.tecnologia,
            "Automação": self.automacao,
            "Desenvolvimento": self.desenvolvimento,
            "Criatividade": self.criatividade,
            "Categoria": self.categoria
        }
