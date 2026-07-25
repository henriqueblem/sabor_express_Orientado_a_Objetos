from modelos.cardapio.item_cardapio import ItemCardapio

'''Construtor da classe prato (importanto informações da superclass ItemCardapio)'''
class Prato(ItemCardapio):
    def __init__(self, nome, preco, descricao_prato):
        super().__init__(nome, preco)
        self.descricao_prato = descricao_prato

    def __str__(self):
        return f'{super().__str__()} | {self.descricao_prato}'

    def aplicar_desconto(self):
        pass