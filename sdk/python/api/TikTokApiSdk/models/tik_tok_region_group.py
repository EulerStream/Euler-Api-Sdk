from enum import StrEnum


class TikTokRegionGroup(StrEnum):
    EU = "EU"
    ROW = "ROW"
    US = "US"

    def __str__(self) -> str:
        return str(self.value)
