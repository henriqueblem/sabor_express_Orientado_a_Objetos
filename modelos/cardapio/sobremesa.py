from modelos.cardapio.item_cardapio import ItemCardapio

'''Construtor da classe sobremesa (importanto informações da superclass ItemCardapio)'''
class Sobremesa(ItemCardapio):
    def __init__(self, nome, preco, descricao_sobremesa):
        super().__init__(nome, preco)
        self.descricao_sobremesa = descricao_sobremesa

    def __str__(self):
        return f'{super().__str__()} | {self.descricao_sobremesa}'

    def aplicar_desconto(self):
        pass