import grpc
from concurrent import futures
import socket

import segmentacao_pb2
import segmentacao_pb2_grpc


class SegmentacaoService(segmentacao_pb2_grpc.SegmentacaoServiceServicer):

    def Status(self, request, context):
        return segmentacao_pb2.StatusResponse(
            status="online",
            nome_maquina=socket.gethostname()
        )

    def ProcessarBloco(self, request, context):
        print(f"Recebi o bloco {request.id_bloco}: {request.mensagem}")

        resultado = f"Bloco {request.id_bloco} processado por {socket.gethostname()}"

        return segmentacao_pb2.BlocoResponse(
            id_bloco=request.id_bloco,
            resultado=resultado
        )


def iniciar_servidor():
    servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    segmentacao_pb2_grpc.add_SegmentacaoServiceServicer_to_server(
        SegmentacaoService(),
        servidor
    )

    servidor.add_insecure_port("[::]:50051")
    servidor.start()

    print("Worker gRPC rodando na porta 50051...")
    servidor.wait_for_termination()


if __name__ == "__main__":
    iniciar_servidor()