from enum import StrEnum


class ShopeeRegion(StrEnum):
    BR = "BR"
    CL = "CL"
    CO = "CO"
    ID = "ID"
    MX = "MX"
    MY = "MY"
    PH = "PH"
    SG = "SG"
    TH = "TH"
    TW = "TW"
    VN = "VN"

    def __str__(self) -> str:
        return str(self.value)
