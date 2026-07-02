from modelos.restaurante import Restaurante

restaurante_praca = Restaurante('praça', 'Gourmet')
restaurante_praca.alternar_estado()
restaurante_tupi = Restaurante('Tupi', 'Indígena')
restaurante_praca.receber_avaliacao('Henrique', 10)
restaurante_praca.receber_avaliacao('Karine', 6)
restaurante_praca.receber_avaliacao('Nilda', 1)
restaurante_praca.receber_avaliacao('Kerman', 10)




#main
def main():
    Restaurante.listar_restaurantes()


if __name__ == '__main__':
    main()