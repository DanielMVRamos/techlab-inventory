"""Interfaces (contratos). Em Python são classes abstratas só com métodos abstratos."""

from abc import ABC, abstractmethod


class IConexaoBD(ABC):

    @abstractmethod
    def conectar(self) -> None: ...

    @abstractmethod
    def desconectar(self) -> None: ...


class INotificavel(ABC):

    @abstractmethod
    def notificar(self, mensagem: str) -> None: ...


class IPersistencia(ABC):

    @abstractmethod
    def salvar(self, objeto) -> None: ...

    @abstractmethod
    def buscar_por_id(self, id: int): ...

    @abstractmethod
    def listar(self) -> list: ...

    @abstractmethod
    def remover(self, id: int) -> None: ...
