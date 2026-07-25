from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio

class Restaurante:
    """Classe criada para instanciar os restaurantes cadastrados no aplicativo"""
    
    restaurantes = []

    """Construtor da classe restaurante"""
    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False
        self._avaliacao = []
        self._cardapio = []
        Restaurante.restaurantes.append(self)
    
    def __str__(self):
        return f'{self._nome} | {self._categoria}'
    
    """Metodo personalizado para receber as avaliações que estejam entre 1 e 5"""
    def receber_avaliacao(self, cliente, nota):
        if 0 < nota < 6:
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)

    """Metodo que calcula a média de avaliações"""
    @property
    def media_de_avaliacoes(self):
        if not self._avaliacao:
            return '-'
        soma_de_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        quantidade_de_notas = len(self._avaliacao)
        media = round(soma_de_notas / quantidade_de_notas, 1)
        return media

    '''Metodo da classe para exibição das informações do restaurante'''
    @classmethod
    def listar_restaurantes(cls):
        print(f"{'Nome do restaurante'.ljust(25)} | {'Categoria'.ljust(25)} | {'Avaliação: '.ljust(25)} | {'Status'}")
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(25)} | {restaurante._categoria.ljust(25)} | {str(restaurante.media_de_avaliacoes).ljust(25)} | {restaurante.ativo}')

    '''Metodo de leitura do booleano que define o status do restaurante'''
    @property
    def ativo(self):
        return 'Ativo' if self._ativo else 'Inativo'
    
    '''Metodo para alterar o status do restaurante entre ativo e inativo'''
    def alternar_estado(self):
        self._ativo = not self._ativo

    '''Método para instanciar ítens do cardápio'''
    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self._cardapio.append(item)

    '''Propriedade que exibe as informações contidas na lista cardápio do restaurante personalizadas por tipo de item'''
    @property
    def exibir_cardapio(self):
        print(f'\nExibindo cardápio do Restaurante: {self._nome}')

        for i, item in enumerate(self._cardapio, start=1):
            if hasattr(item, 'descricao_prato'):
                mensagem_prato = f'{i}. Prato: {item._nome} | Preço: {item._preco} | Descrição: {item.descricao_prato}'
                print(mensagem_prato)
            elif hasattr(item, 'tamanho_bebida'):
                mensagem_bebida = f'{i}. Bebida: {item._nome} | Preço: {item._preco} | Tamanho: {item.tamanho_bebida}'
                print(mensagem_bebida)
            elif hasattr(item, 'descricao_sobremesa'):
                mensagem_sobremesa = f'{i}. Sobremesa: {item._nome} | Preço: {item._preco} | Descrição: {item.descricao_sobremesa}'
                print(mensagem_sobremesa)