from enum import StrEnum


class LeaderboardEarningsPeriodEarningsEstimateCurrency(StrEnum):
    USD = "USD"

    def __str__(self) -> str:
        return str(self.value)
