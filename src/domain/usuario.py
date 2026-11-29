from hashlib import sha256
from pwinput import pwinput
from re import match

class Usuario:
    def __init__(self, username: str, email: str, senha:str = None, id:int = None):
        self.username = username
        self.email = email
        self.id = id
        self.senha = senha

    @property
    def username(self):
        return self.__username

    @username.setter
    def username(self, novo_username: str):
        if isinstance (novo_username, str):
            self.__username = novo_username
        else:
            raise TypeError

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, novo_email: str):
        # Validação usando regex
        padrao = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if match(padrao, novo_email):
            self.__email = novo_email
        else:
            raise ValueError

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, nova_senha):
        if nova_senha is None:
            nova_senha = self.pede_senha()
            if nova_senha is False:
                raise ValueError ("Senha invalida")
            else:
                self.__senha = sha256(nova_senha.encode('utf-8')).hexdigest()  
        else:
            pass

    def pede_senha(self):
        tentativas = 0
        while tentativas < 3:
            senha = str(pwinput("Senha: ")).strip()
            if self.valida_senha(senha):
                return senha
            print("Senha inválida, tente novamente")
            print(f"Tentativas restantes: {2 - tentativas}")
            tentativas += 1
        return False

    def valida_senha(self, senha):
        """ Uma senha precisa ter:
            8 ou mais dígitos
            1 letra maiúscula
            1 dígito
            1 caractere especial
        """

        if len(senha) >= 8 and any(i.isupper() for i in senha) and any(i.isdigit() for i in senha) and any(i in "!@#$" for i in senha):
            return True
        else:
            return False 

    def retorna_atributos(self):
        return [self.username, self.email, self.senha, self.id]

    @classmethod
    def from_row(cls, linha):
        return cls (
            id=linha["id"],
            username=linha["username"],
            email=linha["email"],
            senha=linha["senha"]
        )