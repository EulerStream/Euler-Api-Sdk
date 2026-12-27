from enum import StrEnum


class KickStreamUrlType(StrEnum):
    FLV = "FLV"
    HLS = "HLS"

    def __str__(self) -> str:
        return str(self.value)
