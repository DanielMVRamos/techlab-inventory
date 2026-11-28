class EquipamentoNaoEncontradoException(Exception):

    def __init__(self, id: int):
        super().__init__(f"Equipamento com id {id} não encontrado.")
        self.id = id


class FalhaConexaoBDException(Exception):

    def __init__(self, mensagem: str = "Falha ao conectar ao banco de dados."):
        super().__init__(mensagem)
