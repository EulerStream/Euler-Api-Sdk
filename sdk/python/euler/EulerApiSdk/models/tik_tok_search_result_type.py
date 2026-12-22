from enum import StrEnum


class TikTokSearchResultType(StrEnum):
    USERS = "users"
    VIDEO = "video"

    def __str__(self) -> str:
        return str(self.value)
