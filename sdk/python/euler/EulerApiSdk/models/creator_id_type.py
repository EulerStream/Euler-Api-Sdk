from enum import StrEnum


class CreatorIdType(StrEnum):
    NUMERIC_ID = "numeric_id"
    UNIQUE_ID = "unique_id"

    def __str__(self) -> str:
        return str(self.value)
