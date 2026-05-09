import grpc

import segmentacao_pb2
import segmentacao_pb2_grpc


IP_WORKER = "192.168.0.15"
PORTA = "50051"


def main():
    endereco = f"{IP_WORKER}:{PORTA}"

    canal = grpc.insecure_channel(endereco)
    stub = segmentacao_pb2_grpc.SegmentacaoServiceStub(canal)

    status = stub.Status(segmentacao_pb2.StatusRequest())
    print("Status do worker:")
    print(status.status)
    print(status.nome_maquina)

    resposta = stub.ProcessarBloco(
        segmentacao_pb2.BlocoRequest(
            id_bloco=1,
            mensagem="Processar bloco 1 da imagem"
        )
    )

    print("Resposta recebida:")
    print(resposta.id_bloco)
    print(resposta.resultado)


if __name__ == "__main__":
    main()