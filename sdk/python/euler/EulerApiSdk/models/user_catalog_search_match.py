from enum import StrEnum


class UserCatalogSearchMatch(StrEnum):
    NICKNAME = "nickname"
    UNIQUE_ID = "unique_id"

    def __str__(self) -> str:
        return str(self.value)
