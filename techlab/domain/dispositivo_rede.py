from datetime import date

from techlab.domain.ativo_ti import AtivoTI


class DispositivoRede(AtivoTI):

    def __init__(self, id: int, codigo_patrimonio: str, modelo: str, data_aquisicao: date,
                 status: str, endereco_ip: str, qtd_portas: int):
        super().__init__(id, codigo_patrimonio, modelo, data_aquisicao, status)
        self.endereco_ip = endereco_ip
        self.qtd_portas = qtd_portas

    @property
    def endereco_ip(self) -> str:
        return self.__endereco_ip

    @endereco_ip.setter
    def endereco_ip(self, valor: str) -> None:
        self.__endereco_ip = valor

    @property
    def qtd_portas(self) -> int:
        return self.__qtd_portas

    @qtd_portas.setter
    def qtd_portas(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("A quantidade de portas não pode ser negativa.")
        self.__qtd_portas = valor

    def tipo(self) -> str:
        return "Dispositivo de Rede"
