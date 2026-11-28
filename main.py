from datetime import date

from techlab.domain import ChamadoSuporte, DispositivoRede, EstacaoTrabalho, Servidor
from techlab.exceptions import EquipamentoNaoEncontradoException


def buscar_ativo(ativos: list, id: int):
    for ativo in ativos:
        if ativo.id == id:
            return ativo
    raise EquipamentoNaoEncontradoException(id)


def main() -> None:
    ativos = [
        Servidor(1, "PAT-001", "Dell PowerEdge R750", date(2023, 3, 10), "Em uso",
                 128, "Ubuntu Server"),
        EstacaoTrabalho(2, "PAT-002", "Lenovo ThinkCentre", date(2024, 1, 22), "Em uso",
                        "Financeiro", "Ana Souza"),
        DispositivoRede(3, "PAT-003", "Cisco Catalyst 9200", date(2022, 8, 5), "Em uso",
                        "10.0.0.2", 48),
    ]

    print("=== Ativos ===")
    for ativo in ativos:
        print(ativo)

    chamado = ChamadoSuporte(1, "Servidor sem resposta", "Parou de responder ao ping.",
                             "Alta", date.today(), buscar_ativo(ativos, 1))
    print("\n=== Chamado ===")
    print(chamado)
    chamado.notificar("Chamado aberto com sucesso.")

    print("\n=== Tratamento de exceções ===")
    try:
        buscar_ativo(ativos, 99)
    except EquipamentoNaoEncontradoException as erro:
        print("Erro:", erro)

    try:
        ativos[0].status = "Quebrado"
    except ValueError as erro:
        print("Erro:", erro)


if __name__ == "__main__":
    main()
