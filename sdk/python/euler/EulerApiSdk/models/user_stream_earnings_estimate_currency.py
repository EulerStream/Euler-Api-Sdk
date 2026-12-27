from enum import StrEnum


class UserStreamEarningsEstimateCurrency(StrEnum):
    USD = "USD"

    def __str__(self) -> str:
        return str(self.value)
