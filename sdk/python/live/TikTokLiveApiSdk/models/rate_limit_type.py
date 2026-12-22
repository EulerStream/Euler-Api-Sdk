from enum import StrEnum


class RateLimitType(StrEnum):
    ALERTS = "ALERTS"
    CAPTCHAS = "CAPTCHAS"
    CATALOG = "CATALOG"
    RANKINGS = "RANKINGS"
    RATE_LIMITS = "RATE_LIMITS"
    ROOMS = "ROOMS"
    SPIRAL = "SPIRAL"
    WEBCAST = "WEBCAST"

    def __str__(self) -> str:
        return str(self.value)
