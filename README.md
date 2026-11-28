# TechLab Inventory & Service Desk

Sistema de gestão de ativos de TI e chamados de suporte técnico, desenvolvido na disciplina **Programação Orientada a Objetos e Persistência**.

## Tecnologias

- Python 3
- Git e GitHub

## Como executar

```bash
python main.py
```

## Arquitetura

```
techlab-inventory/
├── main.py
└── techlab/
    ├── interfaces.py        # IConexaoBD, INotificavel, IPersistencia
    ├── exceptions.py        # EquipamentoNaoEncontradoException, FalhaConexaoBDException
    └── domain/
        ├── ativo_ti.py          # AtivoTI (classe abstrata)
        ├── servidor.py          # Servidor
        ├── estacao_trabalho.py  # EstacaoTrabalho
        ├── dispositivo_rede.py  # DispositivoRede
        └── chamado_suporte.py   # ChamadoSuporte
```

```mermaid
classDiagram
    class AtivoTI {
        <<abstract>>
        -id
        -codigo_patrimonio
        -modelo
        -data_aquisicao
        -status
        +tipo()*
    }
    class Servidor {
        -memoria_ram_gb
        -sistema_operacional
    }
    class EstacaoTrabalho {
        -setor
        -usuario_responsavel
    }
    class DispositivoRede {
        -endereco_ip
        -qtd_portas
    }
    class ChamadoSuporte {
        -id
        -titulo
        -descricao
        -prioridade
        -data_abertura
        -ativo_relacionado
        +notificar()
    }
    class INotificavel {
        <<interface>>
        +notificar()
    }
    AtivoTI <|-- Servidor
    AtivoTI <|-- EstacaoTrabalho
    AtivoTI <|-- DispositivoRede
    INotificavel <|.. ChamadoSuporte
    ChamadoSuporte --> AtivoTI
```
