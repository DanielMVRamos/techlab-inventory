from datetime import date

from techlab.domain.ativo_ti import AtivoTI


class Servidor(AtivoTI):

    def __init__(self, id: int, codigo_patrimonio: str, modelo: str, data_aquisicao: date,
                 status: str, memoria_ram_gb: int, sistema_operacional: str):
        super().__init__(id, codigo_patrimonio, modelo, data_aquisicao, status)
        self.memoria_ram_gb = memoria_ram_gb
        self.sistema_operacional = sistema_operacional

    @property
    def memoria_ram_gb(self) -> int:
        return self.__memoria_ram_gb

    @memoria_ram_gb.setter
    def memoria_ram_gb(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("A memória RAM deve ser positiva.")
        self.__memoria_ram_gb = valor

    @property
    def sistema_operacional(self) -> str:
        return self.__sistema_operacional

    @sistema_operacional.setter
    def sistema_operacional(self, valor: str) -> None:
        self.__sistema_operacional = valor

    def tipo(self) -> str:
        return "Servidor"
