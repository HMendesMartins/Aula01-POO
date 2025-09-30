class User:
    def __init__(self, login, senha):
        self.login = login
        self.senha = senha
    def exibir_login(self):
        print(f"Seu login: {self.login}")
        self.exibir_senha() 
    def exibir_senha(self):
        print(f"Sua senha: {self.senha}")
cavalo = User("Cavalo Sórdio","12345678")
cavalo.exibir_login()