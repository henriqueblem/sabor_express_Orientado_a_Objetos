from modelos.restaurante import Restaurante
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.sobremesa import Sobremesa


'''Instanciando os restaurantes'''
restaurante_praca = Restaurante('praça', 'Gourmet')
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




#main
def main():
    Restaurante.listar_restaurantes()
    print()
    print(lasanha)
    print(suco_laranja)
    print(mousse_maracuja)


if __name__ == '__main__':
    main()