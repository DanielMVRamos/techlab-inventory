from datetime import date

from techlab.domain.ativo_ti import AtivoTI


class EstacaoTrabalho(AtivoTI):

    def __init__(self, id: int, codigo_patrimonio: str, modelo: str, data_aquisicao: date,
                 status: str, setor: str, usuario_responsavel: str):
        super().__init__(id, codigo_patrimonio, modelo, data_aquisicao, status)
        self.setor = setor
        self.usuario_responsavel = usuario_responsavel

    @property
    def setor(self) -> str:
        return self.__setor

    @setor.setter
    def setor(self, valor: str) -> None:
        self.__setor = valor

    @property
    def usuario_responsavel(self) -> str:
        return self.__usuario_responsavel

    @usuario_responsavel.setter
    def usuario_responsavel(self, valor: str) -> None:
        self.__usuario_responsavel = valor

    def tipo(self) -> str:
        return "Estação de Trabalho"
