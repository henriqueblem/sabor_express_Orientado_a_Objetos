'''Superclass (classe mãe)'''

class ItemCardapio:
    def __init__(self, nome, preco):
        self._nome = nome
        self._preco = preco

    def __str__(self):
        return f'{self._nome} | R$ {str(self._preco)}'