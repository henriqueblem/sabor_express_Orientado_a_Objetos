from modelos.restaurante import Restaurante
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.sobremesa import Sobremesa


'''Instanciando os restaurantes'''
restaurante_praca = Restaurante('praça', 'Comida Caseira')
restaurante_praca.alternar_estado()
restaurante_tupi = Restaurante('Tupi', 'Indígena')
restaurante_praca.receber_avaliacao('Henrique', 5)
restaurante_praca.receber_avaliacao('Karine', 4)
restaurante_praca.receber_avaliacao('Nilda', 5)
restaurante_praca.receber_avaliacao('Kerman', 5)

'''Instanciando os ítens do cardápio'''
lasanha = Prato('Lasanha', 25.00, 'Lasanha de presunto e queijo')
suco_laranja = Bebida('Suco de Laranja', 7.00, 'Médio')
mousse_maracuja = Sobremesa('Mousse de maracujá', 5.00, 'Calmamente saboroso')
tapioca = Prato('Tapioca', 15.00, 'Prato tradicional da culinária Tupí')

'''Adicionando os pratos ao seus respectivos restaurantes'''
restaurante_praca.adicionar_no_cardapio(lasanha)
restaurante_praca.adicionar_no_cardapio(suco_laranja)
restaurante_praca.adicionar_no_cardapio(mousse_maracuja)
restaurante_tupi.adicionar_no_cardapio(tapioca)




#main
def main():
    print('\nRestaurantes disponíveis:')
    Restaurante.listar_restaurantes()
    print()
    restaurante_praca.exibir_cardapio
    restaurante_tupi.exibir_cardapio
    print()


if __name__ == '__main__':
    main()