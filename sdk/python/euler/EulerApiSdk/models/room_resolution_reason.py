from enum import StrEnum


class RoomResolutionReason(StrEnum):
    NO_LIVE_PROFILE = "no_live_profile"

    def __str__(self) -> str:
        return str(self.value)
