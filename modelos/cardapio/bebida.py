from modelos.cardapio.item_cardapio import ItemCardapio

'''Construtor da classe bebida (importanto informações da superclass ItemCardapio)'''
class Bebida(ItemCardapio):
    def __init__(self, nome, preco, tamanho_bebida):
        super().__init__(nome, preco)
        self.tamanho_bebida = tamanho_bebida

    def __str__(self):
        return f'{super().__str__()} | {self.tamanho_bebida}'

    def aplicar_desconto(self):
        pass