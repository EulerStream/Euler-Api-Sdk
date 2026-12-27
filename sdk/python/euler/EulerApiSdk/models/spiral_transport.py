from enum import StrEnum


class SpiralTransport(StrEnum):
    GRPC = "grpc"
    SSE = "sse"
    WEBSOCKET = "websocket"

    def __str__(self) -> str:
        return str(self.value)
