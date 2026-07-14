from modelos.cardapio.item_cardapio import ItemCardapio

'''Construtor da classe sobremesa (importanto informações da superclass ItemCardapio)'''
class Sobremesa(ItemCardapio):
    def __init__(self, nome, preco, descricao):
        super().__init__(nome, preco)
        self._descricao = descricao

    def __str__(self):
        return f'{self._nome} | R$ {str(self._preco)} | {self._descricao}'