class Pessoa():

    def __init__(self):
        self.nome = ""
        self.idade = 0
        self.altura = 0.0
        self.peso = 0.0

    def set_nome(self, nome):
        self.nome = nome

    def get_nome(self):
        return self.nome

    def set_idade(self, idade):
        self.idade = idade

    def get_idade(self):
        return self.idade

    def set_altura(self, altura):
        self.altura = altura

    def get_altura(self):
        return self.altura

    def set_peso(self, peso):
        self.peso = peso

    def get_peso(self):
        return self.peso

    def envelhecer(self):
        self.idade = self.idade + 1

    def crescer(self, centimetros):
        if self.idade < 21 and centimetros > 0:
            self.altura = self.altura + centimetros

    def ganhar_peso(self, quilos):
        if quilos > 0:
            self.peso = self.peso + quilos

    def perder_peso(self, quilos):
        if quilos > 0:
            self.peso = self.peso - quilos
            if self.peso < 0:
                self.peso = 0