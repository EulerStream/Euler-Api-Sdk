from enum import StrEnum


class TikTokAccountRestrictionReason(StrEnum):
    AUDIENCE_CONTROLS = "audience_controls"
    FTC = "ftc"

    def __str__(self) -> str:
        return str(self.value)
