class Produto:
    def __init__(self, nome: str, preco: float, id: int = None):
        self.nome = nome
        self.preco = preco
        self.id = id

    def __str__(self):
        return f"{"-"*30}\nId: {self.id}\nNome: {self.nome}\nPreco: {self.preco}"

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, novo_nome):
        if isinstance(novo_nome, str):
            self.__nome = novo_nome
        else:
            raise TypeError

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, novo_preco):
        if isinstance(novo_preco, float) and novo_preco > 0:
            self.__preco = novo_preco
        elif isinstance(novo_preco, int) and novo_preco > 0:
            novo_preco = float(novo_preco)
            self.__preco = novo_preco
        elif isinstance(novo_preco, int) or isinstance(novo_preco, float) and novo_preco < 0:
            raise ValueError
        else:
            raise TypeError

    
    def retorna_atributos(self):
        return [self.nome, self.preco, self.id]

    @classmethod
    def from_row(cls, linha):
        return cls(
            id=linha["id"],
            nome=linha["nome"],
            preco=linha["preco"]
        )