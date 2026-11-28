from abc import ABC, abstractmethod
from datetime import date


class AtivoTI(ABC):
    """Classe abstrata base de todos os equipamentos de TI."""

    STATUS_VALIDOS = ("Em uso", "Em estoque", "Em manutenção", "Descartado")

    def __init__(self, id: int, codigo_patrimonio: str, modelo: str,
                 data_aquisicao: date, status: str):
        self.id = id
        self.codigo_patrimonio = codigo_patrimonio
        self.modelo = modelo
        self.data_aquisicao = data_aquisicao
        self.status = status

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("O id deve ser positivo.")
        self.__id = valor

    @property
    def codigo_patrimonio(self) -> str:
        return self.__codigo_patrimonio

    @codigo_patrimonio.setter
    def codigo_patrimonio(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O código de patrimônio é obrigatório.")
        self.__codigo_patrimonio = valor

    @property
    def modelo(self) -> str:
        return self.__modelo

    @modelo.setter
    def modelo(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O modelo é obrigatório.")
        self.__modelo = valor

    @property
    def data_aquisicao(self) -> date:
        return self.__data_aquisicao

    @data_aquisicao.setter
    def data_aquisicao(self, valor: date) -> None:
        self.__data_aquisicao = valor

    @property
    def status(self) -> str:
        return self.__status

    @status.setter
    def status(self, valor: str) -> None:
        if valor not in AtivoTI.STATUS_VALIDOS:
            raise ValueError(f"Status inválido: {valor}")
        self.__status = valor

    @abstractmethod
    def tipo(self) -> str:
        """Cada subclasse informa o seu tipo."""

    def __str__(self) -> str:
        return (f"[{self.tipo()}] #{self.id} {self.codigo_patrimonio} - "
                f"{self.modelo} ({self.status})")
