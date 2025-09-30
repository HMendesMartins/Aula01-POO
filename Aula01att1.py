class Carro:
    def __init__(self, marca, ano):
        self.marca = marca
        self.ano = ano
    def coletar_marca(self):
        print(f"A marca do carro: {self.marca}")
        self.coletar_ano()
    def coletar_ano(self):
        print(f"Ano do carro: {self. ano}")
meu_carro = Carro("Toyota", "1017")
meu_carro.coletar_marca()