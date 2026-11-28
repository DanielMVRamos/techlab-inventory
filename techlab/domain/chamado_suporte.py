from datetime import date

from techlab.domain.ativo_ti import AtivoTI
from techlab.interfaces import INotificavel


class ChamadoSuporte(INotificavel):

    PRIORIDADES_VALIDAS = ("Baixa", "Média", "Alta")

    def __init__(self, id: int, titulo: str, descricao: str, prioridade: str,
                 data_abertura: date, ativo_relacionado: AtivoTI):
        self.id = id
        self.titulo = titulo
        self.descricao = descricao
        self.prioridade = prioridade
        self.data_abertura = data_abertura
        self.ativo_relacionado = ativo_relacionado

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("O id deve ser positivo.")
        self.__id = valor

    @property
    def titulo(self) -> str:
        return self.__titulo

    @titulo.setter
    def titulo(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O título é obrigatório.")
        self.__titulo = valor

    @property
    def descricao(self) -> str:
        return self.__descricao

    @descricao.setter
    def descricao(self, valor: str) -> None:
        self.__descricao = valor

    @property
    def prioridade(self) -> str:
        return self.__prioridade

    @prioridade.setter
    def prioridade(self, valor: str) -> None:
        if valor not in ChamadoSuporte.PRIORIDADES_VALIDAS:
            raise ValueError(f"Prioridade inválida: {valor}")
        self.__prioridade = valor

    @property
    def data_abertura(self) -> date:
        return self.__data_abertura

    @data_abertura.setter
    def data_abertura(self, valor: date) -> None:
        self.__data_abertura = valor

    @property
    def ativo_relacionado(self) -> AtivoTI:
        return self.__ativo_relacionado

    @ativo_relacionado.setter
    def ativo_relacionado(self, valor: AtivoTI) -> None:
        self.__ativo_relacionado = valor

    def notificar(self, mensagem: str) -> None:
        print(f"[Notificação - Chamado #{self.id}] {mensagem}")

    def __str__(self) -> str:
        return (f"Chamado #{self.id} [{self.prioridade}] {self.titulo} - "
                f"ativo {self.ativo_relacionado.codigo_patrimonio}")
