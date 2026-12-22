from enum import StrEnum


class ShopeeStreamUrlType(StrEnum):
    FLV = "FLV"
    HLS = "HLS"

    def __str__(self) -> str:
        return str(self.value)
