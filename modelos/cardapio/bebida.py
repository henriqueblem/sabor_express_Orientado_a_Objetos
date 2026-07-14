from modelos.cardapio.item_cardapio import ItemCardapio

'''Construtor da classe bebida (importanto informações da superclass ItemCardapio)'''
class Bebida(ItemCardapio):
    def __init__(self, nome, preco, tamanho):
        super().__init__(nome, preco)
        self._tamanho = tamanho

    def __str__(self):
        return f'{self._nome} | R$ {str(self._preco)} | {self._tamanho}'