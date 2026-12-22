from enum import StrEnum


class JWTConfigurationMetadataVersion(StrEnum):
    V2 = "v2"

    def __str__(self) -> str:
        return str(self.value)
