from enum import StrEnum


class EbayRegion(StrEnum):
    AU = "AU"
    CA = "CA"
    DE = "DE"
    ES = "ES"
    FR = "FR"
    GB = "GB"
    IT = "IT"
    US = "US"

    def __str__(self) -> str:
        return str(self.value)
